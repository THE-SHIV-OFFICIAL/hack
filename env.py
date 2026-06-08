import os
from dotenv import load_dotenv

load_dotenv()

API_ID = os.getenv("API_ID", "39299985")
API_HASH = os.getenv("API_HASH", "48c730ca04d123dc99ec20ccd5494892")
BOT_TOKEN = os.getenv("BOT_TOKEN", "8829021949:AAEXddufi2nPS9luQoTpNAG9VaEfQQIwjE0")
SUDOERS = list(map(int, os.getenv("SUDOERS", "8418584090").split()))
MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://shivbots:shivashish@cluster0.kdzu3eg.mongodb.net/?appName=Cluster0")
LOG_GROUP_ID = os.getenv("LOG_GROUP_ID", "-1003255930328")
MUST_JOIN = os.environ.get("MUST_JOIN", "betabot_hub betabot_support").split()
DISABLED = os.getenv("DISABLED", "").split()

# ✅ START IMAGES - Randomly picked
START_IMG_URL = [
    "https://files.catbox.moe/4hl7n8.jpg",
    "https://files.catbox.moe/10zwqs.jpg",
]

if not API_ID:
    raise SystemExit("No API_ID found. Exiting...")
elif not API_HASH:
    raise SystemExit("No API_HASH found. Exiting...")
elif not BOT_TOKEN:
    raise SystemExit("No BOT_TOKEN found. Exiting...")

if not MONGO_URL:
    print("MONGO_URL environment variable Is Empty Bot")

# Convert the LOG_GROUP_ID variable to an integer if it is not None
if LOG_GROUP_ID:
    LOG_GROUP_ID = int(LOG_GROUP_ID)
