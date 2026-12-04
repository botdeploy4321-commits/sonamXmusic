import asyncio
from pyrogram import Client, idle
from pyrogram.errors import FloodWait
from config import Config

# Plugins ka root folder set karo
plugins = dict(root="plugins")

async def main():
    # 1. Main Bot setup (plugins ke saath)
    app = Client(
        "main_bot",
        api_id=Config.API_ID,
        api_hash=Config.API_HASH,
        bot_token=Config.BOT_TOKEN,
        plugins=plugins
    )
    
    # 2. Assistant setup
    assistant = Client(
        "assistant",
        api_id=Config.API_ID,
        api_hash=Config.API_HASH,
        session_string=Config.STRING_SESSION
    )
    
    # 3. Assistant ko main bot ke sath attach karo
    app.assistant = assistant
    
    # 4. Dono clients ko start karo (FloodWait Handle karte hue)
    try:
        print("Starting Main Bot...")
        await app.start()
        print("✅ Main Bot Started!")
    except FloodWait as e:
        print(f"⚠️ Main Bot FloodWait: {e.value} seconds rukna hai.")
        await asyncio.sleep(e.value)
        await app.start()
        print("✅ Main Bot Started after wait!")

    try:
        print("Starting Assistant...")
        await assistant.start()
        print("✅ Assistant Started!")
    except FloodWait as e:
        print(f"⚠️ Assistant FloodWait: {e.value} seconds rukna hai.")
        await asyncio.sleep(e.value)
        await assistant.start()
        print("✅ Assistant Started after wait!")
    
    print("✅ Bot & Assistant Online! Bot is now listening for commands.")
    
    # 5. Bot ko idle rakho (continuously chalta rahe)
    await idle()
    
    # 6. Graceful shutdown
    await app.stop()
    await assistant.stop()
    print("🛑 Bot Stopped.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped by user.")
