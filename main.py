import asyncio
from pyrogram import Client
from config import Config
from utils.player import MusicPlayer

async def main():
    # 1. Main Bot
    app = Client("main_bot", api_id=Config.API_ID, api_hash=Config.API_HASH, bot_token=Config.BOT_TOKEN)
    
    # 2. Assistant
    assistant = Client("assistant", api_id=Config.API_ID, api_hash=Config.API_HASH, session_string=Config.STRING_SESSION)
    
    # 3. Assign assistant to main bot
    app.assistant = assistant
    
    # 4. Start both
    await app.start()
    await assistant.start()
    print("✅ Bot & Assistant Online!")
    
    # 5. Load plugins
    app.load_plugins("plugins")
    
    # 6. Run
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
