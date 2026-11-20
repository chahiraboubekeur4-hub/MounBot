import discord
from discord.ext import commands
import secrets, json, os, time, requests, base64

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# ⚠️ REMPLACE LA LIGNE CI-DESSOUS PAR TON TOKEN GITHUB (ghp_...)
GITHUB_TOKEN = "TON_TOKEN_GITHUB_ICI"
GITHUB_REPO = "chahiraboubekeur4-hub/MounBot"
FILE_PATH = "keys.json"

def get_github_keys():
    url = f"https://api.github.com/repos/{GITHUB_REPO}/contents/{FILE_PATH}"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    res = requests.get(url, headers=headers)
    if res.status_code == 200:
        content = base64.b64decode(res.json()["content"]).decode("utf-8")
        return json.loads(content), res.json()["sha"]
    return {}, None

def save_github_keys(keys, sha):
    url = f"https://api.github.com/repos/{GITHUB_REPO}/contents/{FILE_PATH}"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    content = base64.b64encode(json.dumps(keys).encode("utf-8")).decode("utf-8")
    data = {"message": "Nouvelle clé", "content": content, "sha": sha}
    requests.put(url, headers=headers, json=data)

@bot.event
async def on_ready():
    print(f"Connecté : {bot.user}")

@bot.command()
async def key(ctx):
    keys, sha = get_github_keys()
    uid = str(ctx.author.id)
    
    for k, d in keys.items():
        if d["user"] == uid and d["valid"]:
            try:
                await ctx.author.send(f"🔑 Ta clé Moun Hub :\n`{k}`\n\nNe la partage pas !")
                await ctx.send("✅ Clé envoyée en DM.")
                return
            except:
                await ctx.send("❌ Active tes DMs !")
                return

    new_key = secrets.token_hex(8).upper()
    keys[new_key] = {"user": uid, "valid": True, "created_at": time.time()}
    
    if sha:
        save_github_keys(keys, sha)
    
    try:
        await ctx.author.send(f"🔑 Ta clé Moun Hub :\n`{new_key}`")
        await ctx.send("✅ Clé envoyée en DM.")
    except:
        await ctx.send("❌ Active tes DMs !")

TOKEN = os.environ.get("DISCORD_TOKEN")
bot.run(TOKEN)
