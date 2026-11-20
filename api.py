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
    
    if key not in keys or not keys[key]["valid"]:
        return jsonify({"valid": False, "reason": "Clé invalide"}), 401
        
    # VÉRIFICATION DES 24 HEURES ICI
    created_at = keys[key].get("created_at", 0)
    if time.time() - created_at > 86400: # 86400 secondes = 24 heures
        return jsonify({"valid": False, "reason": "Clé expirée (plus de 24h). Retourne sur Discord pour en avoir une nouvelle."}), 403
        
    return jsonify({"valid": True})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
