import discord
from discord.ext import commands
import secrets, json, os, time
from flask import Flask, request, jsonify
import threading

# --- PARTIE BOT DISCORD ---
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

KEYS_FILE = "keys.json"
def load_keys():
    if not os.path.exists(KEYS_FILE): return {}
    try:
        with open(KEYS_FILE) as f: return json.load(f)
    except: return {}
def save_keys(keys):
    with open(KEYS_FILE, "w") as f: json.dump(keys, f)

@bot.event
async def on_ready():
    print(f"Connecté : {bot.user}")

@bot.command()
async def key(ctx):
    keys = load_keys()
    uid = str(ctx.author.id)
    for k, d in keys.items():
        if d["user"] == uid and d["valid"]:
            try:
    if key not in keys or not keys[key].get("valid"): return jsonify({"valid": False}), 401
    if time.time() - keys[key].get("created_at", 0) > 86400: return jsonify({"valid": False, "reason": "Expiré"}), 403
    return jsonify({"valid": True})

# --- LANCEMENT DES DEUX EN MEME TEMPS ---
def run_api():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

if __name__ == "__main__":
    threading.Thread(target=run_api).start()
    TOKEN = os.environ.get("DISCORD_TOKEN")
    bot.run(TOKEN)
