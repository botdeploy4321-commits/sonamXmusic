import os, sys
from pyrogram import Client, filters
from config import Config

@Client.on_message(filters.command("reboot") & filters.user(Config.OWNER_ID))
async def reboot(client, message):
    await message.reply("🔄 ʀᴇʙᴏᴏᴛɪɴɢ ʙᴏᴛ...")
    os.execl(sys.executable, sys.executable, *sys.argv)

@Client.on_message(filters.command("reload") & filters.user(Config.OWNER_ID))
async def reload_plugins(client, message):
    # Railway par restart command
    await message.reply("♻️ ʀᴇʟᴏᴀᴅɪɴɢ ᴘʟᴜɢɪɴꜱ...")
    os.execl(sys.executable, sys.executable, *sys.argv)
