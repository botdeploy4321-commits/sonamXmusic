import asyncio
from pyrogram import Client, idle
from config import Config

plugins = dict(root="plugins")

async def main():
    app = Client(
        "main_bot",
        api_id=Config.API_ID,
        api_hash=Config.API_HASH,
        bot_token=Config.BOT_TOKEN,
        plugins=plugins
    )
    
    assistant = Client(
        "assistant",
        api_id=Config.API_ID,
        api_hash=Config.API_HASH,
        session_string=Config.STRING_SESSION
    )
    
    app.assistant = assistant
    
    print("Starting Main Bot...")
    await app.start()
    print("Starting Assistant...")
    await assistant.start()
    
    print("✅ Bot & Assistant Online!")
    await idle()
    
    await app.stop()
    await assistant.stop()

if __name__ == "__main__":
    asyncio.run(main())
