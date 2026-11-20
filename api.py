from flask import Flask, request, jsonify
import json, os, time

app = Flask(__name__)
KEYS_FILE = "keys.json"

def load_keys():
    if not os.path.exists(KEYS_FILE): return {}
    with open(KEYS_FILE) as f: return json.load(f)

@app.route("/verify", methods=["POST"])
def verify():
    data = request.json or {}
    key = data.get("key", "").strip().upper()
    keys = load_keys()
    
    # Si la clé n'est pas dans le fichier
    if key not in keys:
        return jsonify({"valid": False, "reason": "Cette clé n'existe pas sur le serveur (Redis/Railway a redémarré ?)"}), 401
        
    # Si la clé est désactivée
    if not keys[key]["valid"]:
        return jsonify({"valid": False, "reason": "Cette clé a été désactivée."}), 401
        
    # Vérification des 24 heures
    created_at = keys[key].get("created_at", 0)
    if time.time() - created_at > 86400:
        return jsonify({"valid": False, "reason": "Clé expirée (plus de 24h). Retape !key sur Discord."}), 403
        
    return jsonify({"valid": True})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
