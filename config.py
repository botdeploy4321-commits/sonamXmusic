import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_ID = int(os.getenv("API_ID", 0))
    API_HASH = os.getenv("API_HASH", "")
    BOT_TOKEN = os.getenv("BOT_TOKEN", "")
    STRING_SESSION = os.getenv("STRING_SESSION", "")
    OWNER_ID = int(os.getenv("OWNER_ID", "7790607144"))
    LOG_CHANNEL = int(os.getenv("LOG_CHANNEL", "-1003401639448"))
    MONGO_DB_URI = os.getenv("MONGO_DB_URI", "") # Naya add kiya
    THUMB_URL = "https://files.catbox.moe/wcscth.jpg"

if not all([Config.API_ID, Config.API_HASH, Config.BOT_TOKEN, Config.STRING_SESSION, Config.OWNER_ID]):
    print("⚠️ .env variables missing! Railway variables check karo.")
