from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

@Client.on_message(filters.command("start") & filters.private)
async def start_cmd(client, message: Message):
    await message.reply_text(
        "👋 **Welcome to Sonam B Music!**\n\n"
        "Main ek music bot hoon. Mujhe group mein add karo, VC start karo, aur `/play [song]` likho!\n\n"
        "Commands dekhne ke liye `/help` likho."
    )

@Client.on_message(filters.command("help"))
async def help_cmd(client, message: Message):
    await message.reply_text(
        "🎵 **Play Commands**\n"
        "`/play [song]` - Play in VC\n"
        "`/pause` - Pause stream\n"
        "`/resume` - Resume stream\n"
        "`/skip` - Skip current song\n"
        "`/stop` - Stop & leave VC\n\n"
        "🛠 **Admin Commands**\n"
        "`/reboot` - Restart bot\n"
        "`/broadcast` - Send message to all groups"
    )
