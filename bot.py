import discord
from discord.ext import commands
import secrets, json, os, time

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

KEYS_FILE = "keys.json"

def load_keys():
    if not os.path.exists(KEYS_FILE): return {}
    with open(KEYS_FILE) as f: return json.load(f)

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
                await ctx.author.send(f"🔑 Ta clé Moun Hub :\n`{k}`\n\nNe la partage pas !")
                await ctx.send("✅ Clé envoyée en DM.")
                return
            except:
                await ctx.send("❌ Active tes DMs !")
                return
    new_key = secrets.token_hex(8).upper()
    keys[new_key] = {"user": uid, "valid": True, "created_at": time.time()}
    save_keys(keys)
    try:
        await ctx.author.send(f"🔑 Ta clé Moun Hub :\n`{new_key}`")
        await ctx.send("✅ Clé envoyée en DM.")
    except:
        await ctx.send("❌ Active tes DMs !")

TOKEN = os.environ.get("DISCORD_TOKEN")
bot.run(TOKEN)
        await ctx.author.send(f"🔑 Ta clé Moun Hub :\n`{new_key}`")
        await ctx.send("✅ Clé envoyée en DM.")
    except:
        await ctx.send("❌ Active tes DMs !")

TOKEN = os.environ.get("DISCORD_TOKEN")
bot.run(TOKEN)
