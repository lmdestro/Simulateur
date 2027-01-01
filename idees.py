"""Les idées. Chacune décrit une habitude du marché, pourquoi elle devrait se répéter, et ce qui prouverait qu'elle est fausse.
Les réglages sont fixés AVANT le test et ne bougent plus. Une idée enterrée ne revient pas sous un autre nom."""
import numpy as np
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def decale(x, k):
    """Valeur d'il y a k heures (k > 0)."""
    r = np.full(x.shape, np.nan)
    r[..., k:] = x[..., :-k]
    return r


def moyenne(x, k):
    s = np.cumsum(np.nan_to_num(np.insert(x, 0, 0, axis=-1)), axis=-1)
    r = np.full(x.shape, np.nan)
    r[..., k - 1:] = (s[..., k:] - s[..., :-k]) / k
    v = np.cumsum(np.insert(np.isnan(x), 0, 0, axis=-1), axis=-1)
    r[..., k - 1:][v[..., k:] > v[..., :-k]] = np.nan                     # crypto pas encore cotée : pas de moyenne
    return r


def extreme(x, k, f):
    """Plus haut ou plus bas des k dernières heures, heure en cours comprise."""
    r = np.full(x.shape, np.nan)
    r[..., k - 1:] = f(np.lib.stride_tricks.sliding_window_view(x, k, axis=-1), axis=-1)
    return r


class Prix:
    """X : [crypto, (ouverture, haut, bas, clôture, volume), heure]. t : début de chaque heure, en secondes."""
    def __init__(s, X, t, coins):
        s.X, s.t, s.coins = X, t, coins
        s.O, s.H, s.L, s.C, s.V = X.transpose(1, 0, 2)
        av = decale(s.C, 1)
        s.atr = moyenne(np.fmax(s.H, av) - np.fmin(s.L, av), 24) / s.C        # amplitude habituelle d'une heure, en part du prix
        s.r1 = s.C / av - 1
        s.vol = s.V / moyenne(s.V, 168)
        s.fin = t + 3600                                                     # heure de clôture de la bougie : le moment où l'on décide
        s.h = (s.fin // 3600) % 24
        s.jour = (s.fin // 86400 + 4) % 7                                    # 0 = dimanche
        s.ny = np.array([(d := datetime.fromtimestamp(x, timezone.utc).astimezone(NY)).hour + 100 * (d.weekday() < 5) for x in s.fin]) if len(t) else np.array([])
        s.ldn = np.array([(d := datetime.fromtimestamp(x, timezone.utc).astimezone(LDN)).hour + 100 * (d.weekday() < 5) for x in s.fin]) if len(t) else np.array([])

    def var(s, k):
        return s.C / decale(s.C, k) - 1


NY, LDN = ZoneInfo("America/New_York"), ZoneInfo("Europe/London")
IDEES = {}


def idee(nom, famille, quoi, pourquoi, faux, duree, stop, jumeau=24):
    def deco(f):
        IDEES[nom] = {"nom": nom, "famille": famille, "quoi": quoi, "pourquoi": pourquoi, "faux": faux, "duree": duree, "stop": stop, "jumeau": jumeau, "signal": f}
        return f
    return deco


def signe(haut, bas, force):
    """+1 achat, -1 vente, 0 rien ; et la force, pour choisir quand plusieurs cryptos donnent le signal à la même heure."""
    return np.where(haut, 1, np.where(bas, -1, 0)).astype(np.int8), np.nan_to_num(np.abs(force))


NON = lambda D: np.zeros(D.C.shape, bool)


@idee("liq-rebond", "liquidations", "Chute brutale en 1 h avec un volume énorme : acheter le rebond pendant 4 h.",
      "Les positions à levier sont vendues de force, à n'importe quel prix. Une fois finies, le prix revient.", "Le prix continue de baisser autant qu'après une heure ordinaire.", 4, 3)
def _(D):
    x = D.r1 / decale(D.atr, 1)
    return signe((x < -3) & (D.vol > 3), NON(D), x)


@idee("liq-short", "liquidations", "Hausse brutale en 1 h avec un volume énorme : vendre l'excès pendant 4 h.",
      "Les vendeurs à découvert sont rachetés de force. Une fois finis, il n'y a plus d'acheteur pressé.", "La hausse continue.", 4, 3)
def _(D):
    x = D.r1 / decale(D.atr, 1)
    return signe(NON(D), (x > 3) & (D.vol > 3), x)


@idee("liq-calme", "liquidations", "Chute de 8 % en 24 h, puis première heure verte après un gros volume : acheter 12 h.",
      "On attend que les ventes forcées ralentissent avant d'acheter.", "Le rebond n'est pas plus fort qu'un autre jour.", 12, 4)
def _(D):
    x = D.var(24)
    return signe((x < -.08) & (D.r1 > 0) & (decale(D.r1, 1) < 0) & (extreme(D.vol, 6, np.max) > 3), NON(D), x)


@idee("panique-3j", "liquidations", "Chute de 15 % en 3 jours : acheter 3 jours.",
      "La peur fait vendre les petits porteurs en même temps. Les gros acheteurs reviennent ensuite.", "La baisse continue les 3 jours suivants.", 72, 8, 96)
def _(D):
    x = D.var(72)
    return signe((x < -.15) & (D.h % 8 == 0), NON(D), x)


@idee("financement-avant", "financement", "Après +4 % en 24 h, vendre 2 h avant le paiement du financement, pendant 2 h.",
      "Après une hausse, les acheteurs à levier paient le financement : certains sortent juste avant.", "Même résultat aux heures sans paiement.", 2, 2, 4)
def _(D):
    x = D.var(24)
    return signe(NON(D), (x > .04) & (D.h % 8 == 6), x)


@idee("financement-apres", "financement", "Après +4 % en 24 h, acheter juste après le paiement du financement, pendant 4 h.",
      "Ceux qui étaient sortis pour ne pas payer reprennent leur position.", "Même résultat aux heures sans paiement.", 4, 3, 4)
def _(D):
    x = D.var(24)
    return signe((x > .04) & (D.h % 8 == 0), NON(D), x)


@idee("newyork-suite", "ouvertures", "Gros mouvement pendant la première heure de Wall Street : le suivre 4 h.",
      "Les fonds américains étalent leurs gros ordres sur la journée, dans le même sens.", "Même résultat si l'on entre 5 h plus tôt ou plus tard.", 4, 3, 5)
def _(D):
    x = D.C / decale(D.C, 2) - 1
    f = x / decale(D.atr, 2)
    o = D.ny == 111                                                         # bougies de 9 h et 10 h, heure de New York
    return signe(o & (f > 1.5), o & (f < -1.5), f)


@idee("londres-piege", "ouvertures", "À l'ouverture de Londres, le prix sort de la fourchette de la nuit puis y rentre : jouer le retour 6 h.",
      "Les stops placés aux bords de la nuit asiatique sont ramassés, puis le mouvement n'a plus de carburant.", "Même résultat si l'on entre 5 h plus tôt ou plus tard.", 6, 3, 5)
def _(D):
    o = np.isin(D.ldn, (109, 110))
    h, b = decale(extreme(D.H, 8, np.max), 2), decale(extreme(D.L, 8, np.min), 2)
    H, B = extreme(D.H, 2, np.max), extreme(D.L, 2, np.min)
    return signe(o & (B < b) & (D.C > b) & (H <= h), o & (H > h) & (D.C < h) & (B >= b), (H - B) / D.C / D.atr)


@idee("weekend-retour", "week-end", "Mouvement de plus de 3 % pendant le week-end : jouer le retour 24 h à partir du dimanche soir.",
      "Peu d'échanges le week-end : le prix est exagéré, puis les professionnels reviennent.", "Même résultat en milieu de semaine.", 24, 5, 72)
def _(D):
    x = D.var(48)
    o = (D.jour == 0) & (D.h == 22)
    return signe(o & (x < -.03), o & (x > .03), x)


@idee("cme-trou", "week-end", "Le prix du dimanche soir est à plus de 1 % de la clôture de Chicago du vendredi : jouer le retour 24 h.",
      "Le contrat de Chicago rouvre avec un trou que les arbitragistes cherchent à combler.", "Même résultat en milieu de semaine.", 24, 5, 72)
def _(D):
    x = D.var(49)
    o = (D.jour == 0) & (D.h == 23) & np.isin(D.coins, ("BTC", "ETH"))[:, None]
    return signe(o & (x < -.01), o & (x > .01), x)


@idee("rond-piege", "nombres ronds", "Le prix dépasse un nombre rond puis clôture de l'autre côté : jouer le retour 8 h.",
      "Les stops sont groupés juste derrière les nombres ronds. Une fois ramassés, le prix revient.", "Un niveau quelconque donne le même résultat.", 8, 3)
def _(D):
    pas = 10 ** np.floor(np.log10(D.C)) * .5
    n = np.round(D.C / pas) * pas
    av = decale(D.C, 1)
    return signe((D.L < n * .999) & (D.C > n) & (av > n) & (D.vol > 1.5), (D.H > n * 1.001) & (D.C < n) & (av < n) & (D.vol > 1.5), D.vol)


@idee("rond-cassure", "nombres ronds", "Le prix casse franchement un nombre rond avec du volume : suivre 12 h.",
      "Les ordres stop derrière le niveau poussent le prix plus loin, et l'événement attire l'attention.", "Un niveau quelconque donne le même résultat.", 12, 3)
def _(D):
    pas = 10 ** np.floor(np.log10(D.C)) * .5
    n, av = np.round(D.C / pas) * pas, decale(D.C, 1)
    return signe((av < n) & (D.C > n * 1.003) & (D.vol > 1.5), (av > n) & (D.C < n * .997) & (D.vol > 1.5), D.vol)


@idee("tendance-20j", "tendance", "Nouveau plus haut de 20 jours en fin de journée : suivre 5 jours.",
      "Les investisseurs réagissent lentement et achètent ce qui monte déjà. Effet connu sur tous les marchés.", "Entrer 5 jours plus tôt ou plus tard donne autant.", 120, 10, 120)
def _(D):
    x = D.C / decale(extreme(D.H, 480, np.max), 1) - 1
    return signe((D.h == 0) & (D.C >= decale(extreme(D.C, 480, np.max), 1)), NON(D), D.var(480))


@idee("tendance-baisse", "tendance", "Nouveau plus bas de 20 jours en fin de journée : vendre 5 jours.",
      "Les pertes finissent par faire vendre ceux qui attendaient un retour.", "Entrer 5 jours plus tôt ou plus tard donne autant.", 120, 10, 120)
def _(D):
    return signe(NON(D), (D.h == 0) & (D.C <= decale(extreme(D.C, 480, np.min), 1)), D.var(480))


@idee("force-relative", "tendance", "Chaque lundi, acheter la crypto la plus forte du mois si elle monte, pendant 7 jours.",
      "L'argent suit les gagnants du moment, surtout chez les particuliers.", "La plus forte ne fait pas mieux une autre semaine.", 168, 10, 168)
def _(D):
    x = D.var(672)
    return signe((D.jour == 1) & (D.h == 0) & (x > 0) & (x == np.nanmax(np.where(np.isnan(x), -9, x), axis=0)), NON(D), x)


@idee("tendance-btc", "tendance", "Le bitcoin casse son plus haut de 7 jours avec du volume : l'acheter 48 h.",
      "La cassure déclenche les stops des vendeurs et attire les suiveurs.", "Entrer un autre jour donne autant.", 48, 6, 72)
def _(D):
    o = np.array([c == "BTC" for c in D.coins])[:, None]
    return signe(o & (D.C > decale(extreme(D.H, 168, np.max), 1)) & (D.vol > 1.5), NON(D), D.vol)


@idee("retard-btc", "suiveurs", "Le bitcoin bouge fort en 1 h et une autre crypto n'a pas encore suivi : la jouer 3 h.",
      "Les petites cryptos réagissent après le bitcoin, le temps que l'argent circule.", "Elle ne rattrape pas plus qu'à une heure ordinaire.", 3, 3)
def _(D):
    b = D.coins.index("BTC")
    f = D.r1[b] / decale(D.atr, 1)[b]
    m = D.r1 / decale(D.atr, 1)
    o = (np.arange(len(D.coins)) != b)[:, None]
    return signe(o & (f > 2.5) & (m < .5 * f), o & (f < -2.5) & (m > .5 * f), f - m)


@idee("calme-cassure", "calme", "Après 24 h très calmes, le prix sort de sa fourchette avec du volume : suivre 12 h.",
      "Le calme accumule des ordres stop des deux côtés. La sortie les déclenche.", "Une cassure sans calme donne autant.", 12, 4)
def _(D):
    h, b = decale(extreme(D.H, 24, np.max), 1), decale(extreme(D.L, 24, np.min), 1)
    a = (h - b) / D.C
    calme = a < .5 * moyenne(a, 720)
    return signe(calme & (D.C > h) & (D.vol > 1.5), calme & (D.C < b) & (D.vol > 1.5), D.vol)


@idee("soir-btc", "horaires", "Acheter le bitcoin à 21 h UTC pendant 2 h.",
      "Après la fermeture de Wall Street, des études ont trouvé un petit gain régulier entre 21 h et 23 h UTC.", "Les autres heures donnent autant.", 2, 3, 6)
def _(D):
    return signe(np.array([c == "BTC" for c in D.coins])[:, None] & (D.h == 21), NON(D), D.vol)


@idee("rebond-tendance", "repli", "Crypto en hausse sur 30 jours qui perd 5 % en 24 h : acheter le repli 48 h.",
      "Ceux qui ont raté la hausse attendent un prix plus bas pour entrer.", "Acheter un autre jour de la même tendance donne autant.", 48, 6, 72)
def _(D):
    x = D.var(24)
    return signe((D.var(720) > .10) & (x < -.05) & (D.h % 4 == 0), NON(D), x)


@idee("rotation", "rotation", "Une crypto a perdu 12 % de plus que le bitcoin en 7 jours : l'acheter 3 jours.",
      "L'argent tourne : les gérants vendent ce qui a monté pour racheter ce qui est resté en arrière.", "Elle continue de traîner derrière.", 72, 8, 96)
def _(D):
    x = D.var(168) - D.var(168)[D.coins.index("BTC")]
    return signe((x < -.12) & (D.h == 0), NON(D), x)


@idee("emballement", "emballement", "Une crypto prend 15 % en 24 h : la vendre 24 h.",
      "L'effet de mode attire les derniers acheteurs. Ensuite les premiers encaissent leurs gains.", "La hausse continue le lendemain.", 24, 6, 48)
def _(D):
    x = D.var(24)
    return signe(NON(D), (x > .15) & (D.h % 4 == 0), x)


@idee("annonces-us", "annonces", "Fort mouvement à l'heure des chiffres économiques américains (8 h 30 à New York) : le suivre 6 h.",
      "Les gros fonds mettent plusieurs heures à ajuster leurs positions après un chiffre.", "Même résultat si l'on entre 4 h plus tard.", 6, 3, 4)
def _(D):
    f = D.r1 / decale(D.atr, 1)
    o = (D.ny == 109) & (D.vol > 1.5)
    return signe(o & (f > 1.5), o & (f < -1.5), f)


@idee("options-vendredi", "options", "Le vendredi après l'expiration des options (8 h UTC), suivre le premier mouvement de 4 h pendant 24 h.",
      "Avant l'expiration, les vendeurs d'options retiennent le prix. Après, il est libéré.", "Même résultat un autre jour.", 24, 5, 48)
def _(D):
    x = D.var(4)
    o = (D.jour == 5) & (D.h == 12) & np.isin(D.coins, ("BTC", "ETH"))[:, None]
    return signe(o & (x > 0), o & (x < 0), x / D.atr)


@idee("asie-suite", "ouvertures", "Journée américaine à plus de 3 % : suivre le même sens pendant la séance asiatique, 8 h.",
      "Les traders asiatiques découvrent le mouvement au réveil et le prolongent.", "Même résultat si l'on entre 8 h plus tard.", 8, 4, 8)
def _(D):
    x = D.var(10)
    o = D.h == 0
    return signe(o & (x > .03), o & (x < -.03), x)


def fiche(i):
    return {k: v for k, v in i.items() if k != "signal"}
