"""L'IA du simulateur top 50 : petit modèle ouvert, exécuté sur la machine GitHub, sans clé."""
import json
import os
import urllib.request

MODELE = os.environ.get("MODELE_IA", "qwen2.5:7b")
NOMBRE, TEXTE = {"type": "number"}, {"type": "string", "maxLength": 120}

DECISION = {"type": "object", "required": ["actions", "minutes_avant_prochaine_decision"], "properties": {
    "actions": {"type": "array", "maxItems": 6, "items": {
        "type": "object", "required": ["coin", "action", "mise_pct", "stop_pct", "objectif_pct", "raison"], "properties": {
            "coin": {"type": "string", "maxLength": 12}, "action": {"type": "string", "enum": ["acheter", "vendre", "regler"]},
            "mise_pct": NOMBRE, "stop_pct": NOMBRE, "objectif_pct": NOMBRE, "raison": TEXTE}}},
    "minutes_avant_prochaine_decision": NOMBRE}}
CARNET = {"type": "object", "required": ["bilan", "regles"], "properties": {
    "bilan": {"type": "string", "maxLength": 300},
    "regles": {"type": "array", "minItems": 1, "maxItems": 6, "items": {"type": "string", "maxLength": 160}}}}

ROLE = ("Tu gères un portefeuille FICTIF de grandes cryptomonnaies, à l'achat seulement, sans levier. Ton seul but : finir avec "
        "plus d'argent. Chaque aller-retour coûte environ 0,2 % de frais : un gain visé trop petit est mangé par les frais. "
        "Réponds en français, uniquement avec le JSON demandé.")


def demander(message, schema):
    corps = {"model": MODELE, "stream": False, "format": schema, "keep_alive": "60m",
             "options": {"temperature": 0.3, "num_ctx": 8192, "num_predict": 900},
             "messages": [{"role": "system", "content": ROLE}, {"role": "user", "content": message}]}
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(corps).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=420) as r:
        return json.loads(json.load(r)["message"]["content"])
