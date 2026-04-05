from flask import Flask, jsonify
import random, os
from datetime import datetime

app = Flask(__name__)

# 🎯 Base components to generate 500+ combinations
weapons = [
    "AWM", "M1887", "MP40", "SCAR", "Groza", "Desert Eagle",
    "UMP", "AK47", "M1014", "FAMAS"
]

actions = [
    "from airdrop", "with headshot", "in last zone",
    "during rush", "while clutching", "in close combat",
    "with perfect aim", "in squad fight", "solo vs squad"
]

results = [
    "🔥 wiped the enemy squad!",
    "💀 got instant knock!",
    "🎯 insane headshot!",
    "⚡ perfect clutch!",
    "🏆 secured BOOYAH!",
    "💣 destroyed enemies!",
    "👑 dominated the match!",
    "🚀 became unstoppable!"
]

extras = [
    "with 1 HP left",
    "without taking damage",
    "in under 5 seconds",
    "like a pro player",
    "with legendary skills",
    "like a hacker 😈",
    "with god aim",
    "in extreme zone pressure"
]

# 🎲 Rarity weights
rarity_weights = [
    ("Common", 50),
    ("Rare", 30),
    ("Epic", 15),
    ("Legendary", 5)
]

def get_rarity():
    roll = random.randint(1, 100)
    total = 0
    for rarity, weight in rarity_weights:
        total += weight
        if roll <= total:
            return rarity
    return "Common"

# 🎯 Generate dynamic luck (500+ combos)
def generate_luck(rarity):
    weapon = random.choice(weapons)
    action = random.choice(actions)
    result = random.choice(results)
    extra = random.choice(extras)

    if rarity == "Common":
        return f"🔫 Found {weapon} {action}"
    elif rarity == "Rare":
        return f"🎯 {weapon} {action} {result}"
    elif rarity == "Epic":
        return f"🔥 {weapon} {action} {result} {extra}"
    else:
        return f"👑 LEGENDARY! {weapon} {action} {result} {extra}"

# 🎲 API endpoint
@app.route("/luck", methods=["GET"])
def luck():
    rarity = get_rarity()
    event = generate_luck(rarity)

    return jsonify({
        "status": True,
        "rarity": rarity,
        "luck": event,
        "time": datetime.utcnow().isoformat()
    })

# 🏠 Root
@app.route("/")
def home():
    return "🔥 500+ Free Fire Luck API Running!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))