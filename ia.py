"""L'IA du simulateur top 50 : petit modèle ouvert, exécuté sur la machine GitHub, sans clé."""
import json
import os
import urllib.request

MODELE = os.environ.get("MODELE_IA", "qwen2.5:7b")
NOMBRE, TEXTE = {"type": "number"}, {"type": "string", "maxLength": 120}

DECISION = {"type": "object", "required": ["actions", "minutes_avant_prochaine_decision"], "properties": {
    "actions": {"type": "array", "maxItems": 6, "items": {
        "type": "object", "required": ["coin", "action", "gain_estime_pct", "levier", "stop_pct", "objectif_pct", "raison"], "properties": {
            "coin": {"type": "string", "maxLength": 12}, "action": {"type": "string", "enum": ["long", "short", "fermer", "regler"]}, "gain_estime_pct": NOMBRE, "levier": NOMBRE,
            "stop_pct": NOMBRE, "objectif_pct": NOMBRE, "raison": TEXTE}}},
    "minutes_avant_prochaine_decision": NOMBRE}}
APPROCHES = {
    "suivi d'élan": "entrer dans le sens de 1h et 4h quand le volume dépasse la normale",
    "retour à la moyenne": "jouer contre un excès : RSI au-dessus de 75 ou sous 25, ou place24 extrême",
    "force relative": "long sur les coins qui montent quand les autres baissent, short sur les plus faibles",
    "réveil après calme": "entrer quand un coin peu agité voit son volume exploser, dans le sens du mouvement",
    "épuisement": "contre un coin qui a beaucoup bougé en 24h mais dont le volume s'éteint",
    "repli dans la tendance": "4h et 24h montent mais 15min et 1h baissent : long ; l'inverse : short",
}
CARNET = {"type": "object", "required": ["causes_des_pertes", "ce_qui_marche", "bilan", "corriger", "approche", "levier", "regles"], "properties": {
    "causes_des_pertes": {"type": "array", "maxItems": 4, "items": {"type": "string", "maxLength": 160}},
    "ce_qui_marche": {"type": "string", "maxLength": 200}, "corriger": {"type": "boolean"}, "approche": {"type": "string", "enum": list(APPROCHES)}, "levier": NOMBRE,
    "bilan": {"type": "string", "maxLength": 300},
    "regles": {"type": "array", "minItems": 1, "maxItems": 6, "items": {"type": "string", "maxLength": 160}}}}

ROLE = ("Tu es un trader professionnel AGRESSIF : tu cherches activement les occasions, à la hausse comme à la baisse, tu fais travailler ton capital, "
        "tu coupes vite ce qui ne marche pas et tu laisses courir ce qui gagne. Tu gères un portefeuille FICTIF de contrats sur de grandes cryptos, avec un levier de 3 à 10. "
        "long gagne quand le prix monte, short gagne quand il baisse. Le levier multiplie aussi les pertes et les frais : un aller-retour "
        "coûte environ 0,12 % du prix, multiplié par le levier. Ton seul but : finir avec plus d'argent. "
        "Réponds en français, uniquement avec le JSON demandé.")


def demander(message, schema):
    corps = {"model": MODELE, "stream": False, "format": schema, "keep_alive": "60m",
             "options": {"temperature": 0.3, "num_ctx": 8192, "num_predict": 900},
             "messages": [{"role": "system", "content": ROLE}, {"role": "user", "content": message}]}
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(corps).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=420) as r:
        return json.loads(json.load(r)["message"]["content"])
