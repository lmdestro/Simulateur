"""La mémoire du bot : pourquoi il perd, ce qui lui réussit, les règles qu'il en tire, et à quel point il se trompe sur lui-même."""
import math

MINI, PREUVES = 6, 6          # trades semblables avant d'écrire une règle ; trades évités suivis avant de la remettre en cause


def situations(x):
    """Les façons de décrire un trade : si l'une revient souvent dans les pertes, elle devient une règle."""
    f, sens = x["technique"], "long" if x["sens"] > 0 else "short"
    return [f"{f} sur {x['coin']}", f"{f} {x['tendance_nom']}", f"{f} en marché {x['agitation']}", f"{f} avec volume {x['volume']}",
            f"{sens} {x['tendance_nom']}", f"{x['coin']} {sens}", f"marché {x['agitation']} {x['tendance_nom']}", f"volume {x['volume']} {x['tendance_nom']}", f"{f} entre {x['tranche']}"]


class Conscience:
    def __init__(self, etat=None):
        e = etat or {}
        self.vecu, self.regles, self.lecons = e.get("vecu", {}), e.get("regles", {}), e.get("lecons", [])
        self.histoire, self.vus = e.get("histoire", []), e.get("vus", 0)
        self.previsions, self.entrainement = e.get("previsions", []), e.get("entrainement", False)

    def etat(self):
        return {"vecu": self.vecu, "regles": self.regles, "lecons": self.lecons[-300:], "histoire": self.histoire[-150:], "vus": self.vus, "previsions": self.previsions[-200:], "entrainement": self.entrainement}

    def lucidite(self):
        """Part de ses promesses qu'il tient vraiment, sur ses 40 dernières prévisions. Il démarre à 60 % : on se croit toujours trop bon."""
        P = self.previsions[-40:]
        if not P:
            return 0.6
        prevu, obtenu = sum(p for p, _, _ in P), sum(o for _, o, _ in P)
        moyen = prevu / len(P)
        return min(1.0, max(0.0, (obtenu + 10 * 0.6 * moyen) / (prevu + 10 * moyen)))

    def constater(self, prevu, obtenu, reel, quand):
        """Il compare sa prévision au résultat, puis décide s'il mérite encore de jouer avec de l'argent."""
        if prevu <= 0.01:
            return None
        self.previsions.append([prevu, obtenu, reel])
        c, m = self.lucidite(), None
        if not self.entrainement and c < 0.15:
            self.entrainement, m = True, f"Je me trompe trop : mes promesses ne tiennent plus ({c * 100:.0f} %). Je continue sans argent jusqu'à redevenir fiable."
        elif self.entrainement and c > 0.35:
            self.entrainement, m = False, f"Mes prévisions sont redevenues fiables ({c * 100:.0f} %). Je rejoue avec de l'argent."
        if m:
            self.histoire.append(f"{quand} : {m}")
        return m

    def interdit(self, contexte):
        """La première règle qui déconseille ce trade, ou rien."""
        return next((s for s in situations(contexte) if s in self.regles), None)

    @staticmethod
    def pourquoi(x):
        """Explication d'une perte à partir des faits mesurés pendant le trade."""
        P = []
        if x["mieux"] < x["cout"]:
            P.append("le prix est parti du mauvais côté dès l'entrée")
        elif x["mieux"] > 2 * x["cout"]:
            P.append(f"il était en gain ({x['mieux'] * 100:+.2f} % du prix) et l'a rendu")
        else:
            P.append("le prix a à peine bougé en sa faveur")
        if x["var"] > 0:
            P.append("le mouvement était bon mais trop petit pour payer les frais")
        if x["tendance_nom"] == "contre la tendance":
            P.append("il jouait contre la tendance des 10 dernières minutes")
        if x["agitation"] == "agité" and x["raison"] == "stop":
            P.append("le marché était agité et a touché le stop")
        if x["agitation"] == "calme" and x["raison"] == "durée":
            P.append("le marché était trop calme")
        if x["volume"] == "faible":
            P.append("peu de volume derrière le mouvement")
        if x["raison"] == "retournement":
            P.append("il est sorti parce que le marché se retournait")
        return " ; ".join(P)

    def vivre(self, x, quand, reel=True):
        """Chaque trade nourrit la mémoire. Renvoie les nouvelles règles."""
        self.vus += 1
        r, neuves, pistes = (x["var"] - x["cout"]) * 100, [], []
        for s in ["tout"] + situations(x):
            n, t, c, fois, der = self.vecu.get(s, (0, 0.0, 0.0, 0, 0))
            if x["t"] - der > 600:                          # plusieurs trades au même moment = une seule expérience
                fois, der = fois + 1, x["t"]
            self.vecu[s] = [n + 1, t + r, c + r * r, fois, der]
        N, T = self.vecu["tout"][:2]
        for s in situations(x):
            n, t, c, fois, _ = self.vecu[s]
            if s in self.regles or fois < MINI or N - n < MINI:
                continue
            moy, reste = t / n, (T - t) / (N - n)
            ecart = math.sqrt(max(c / n - moy * moy, 0) + 0.03 ** 2)
            solide = moy / ecart * math.sqrt(fois)
            if solide <= -1.7 and moy < reste - 0.02:       # nettement perdant, et pire que ses autres trades
                pistes.append((solide, s, n, moy))
        if pistes:                                          # une leçon à la fois : la plus nette
            _, s, n, moy = min(pistes)
            self.regles[s] = {"depuis": quand, "n": n, "moyenne": moy, "evites": 0, "evite_total": 0.0}
            neuves.append(f"Nouvelle règle : éviter « {s} ». {n} trades, {moy:+.3f} % en moyenne, frais déduits.")
        if x["gain"] <= 0:
            self.lecons.append({"quand": quand, "t": x["t"], "trade": f"{x['coin']} {'Long' if x['sens'] > 0 else 'Short'}{'' if reel else ' (sans argent)'}", "gain": x["gain"], "pourquoi": self.pourquoi(x), "suite": ""})
        self.histoire += [f"{quand} : {y}" for y in neuves]
        return neuves

    def completer(self, t, suite):
        for y in self.lecons[-40:]:
            if y["t"] == t:
                y["suite"] = suite

    def verifier(self, regle, r, quand):
        """Un trade évité a été suivi sans argent : la règle avait-elle raison ?"""
        g = self.regles.get(regle)
        if not g:
            return None
        g["evites"], g["evite_total"] = g["evites"] + 1, g["evite_total"] + r * 100
        if g["evites"] >= PREUVES and g["evite_total"] > 0:
            del self.regles[regle]
            self.vecu.pop(regle, None)                  # il repart de zéro sur ce sujet
            m = f"Règle abandonnée : « {regle} ». Les {g['evites']} trades évités auraient gagné {g['evite_total'] / g['evites']:+.3f} % en moyenne. Je m'étais trompé."
            self.histoire.append(f"{quand} : {m}")
            return m

    def page(self):
        O = ["# Conscience du bot", "", f"{self.vus} trades vécus, {len(self.lecons)} échecs expliqués, {len(self.regles)} règles en vigueur.", "",
             "C'est sa mémoire : il note pourquoi il perd, en tire des règles, puis vérifie qu'elles étaient justes.", "", "## Ses règles", ""]
        P = self.previsions[-40:]
        O[4:4] = ["", "## Se connaît-il bien ?", ""] + ([f"Sur ses {len(P)} dernières prévisions, il promettait **{sum(p for p, _, _ in P) / len(P):+.3f} %** par trade et a obtenu **{sum(o for _, o, _ in P) / len(P):+.3f} %**."] if P else ["Pas encore de prévision vérifiée."]) + [
            f"Confiance qu'il s'accorde : **{self.lucidite() * 100:.0f} %**. Il réduit toutes ses prévisions d'autant.", "", "Mode actuel : **" + ("entraînement sans argent, le temps de redevenir fiable" if self.entrainement else "il joue avec de l'argent") + "**.", ""]
        O += [f"- Éviter **{s}** : {g['moyenne']:+.3f} % en moyenne sur {g['n']} trades. Depuis : {g['evites']} trades évités, qui auraient fait {g['evite_total']:+.3f} % au total." for s, g in self.regles.items()] or [f"Aucune pour l'instant. Il faut au moins {MINI} expériences semblables, nettement perdantes."]
        O += ["", "## Pourquoi il a perdu", "", "| Quand | Trade | Résultat | Pourquoi | Après la sortie |", "|---|---|---|---|---|"]
        O += [f"| {y['quand']} | {y['trade']} | {y['gain']:+.2f} $ | {y['pourquoi']} | {y['suite']} |" for y in self.lecons[-100:][::-1]]
        O += ["", "## Ce qui a changé dans sa tête", ""] + ["- " + x for x in self.histoire[-60:][::-1]]
        douteux = sorted(((v[1] / v[0], v[0], s) for s, v in self.vecu.items() if v[0] >= 3 and s not in self.regles and s != "tout"))
        O += ["", "## Ce qui lui réussit", "", "| Situation | Trades | Moyenne |", "|---|---|---|"] + [f"| {s} | {n} | {m:+.3f} % |" for m, n, s in douteux[::-1][:8] if m > 0]
        O += ["", "## Ce qu'il surveille", "", "| Situation | Trades | Moyenne |", "|---|---|---|"] + [f"| {s} | {n} | {m:+.3f} % |" for m, n, s in douteux[:8] if m <= 0]
        return "\n".join(O) + "\n"
