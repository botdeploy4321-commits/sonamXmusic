from pyrogram import Client, filters
from config import Config

@Client.on_message(filters.command("broadcast") & filters.user(Config.OWNER_ID))
async def broadcast(client, message):
    if not message.reply_to_message:
        return await message.reply("❌ Reply to a message to broadcast!")
    
    # Simple send to owner (bade scale ke liye DB chahiye)
    await message.reply_to_message.forward(Config.OWNER_ID)
    await message.reply("✅ Broadcast sent to Owner (Simple version).")
