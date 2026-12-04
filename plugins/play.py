import os
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from config import Config
from strings import *
from utils.downloader import download_audio
from utils.thumbnails import generate_thumbnail
from utils.player import MusicPlayer

# Globals (Queue system ke liye simple)
active_players = {}
queues = {}  # chat_id -> list of songs

@Client.on_message(filters.command("play") & filters.group)
async def play_cmd(client, message: Message):
    chat_id = message.chat.id
    query = " ".join(message.command[1:])
    if not query:
        return await message.reply("❓ Gaana ka naam toh batao bhai!")
    
    # 1. Processing message
    msg = await message.reply(PROCESSING)
    
    # 2. Download
    try:
        song = await download_audio(query, None)
    except Exception as e:
        return await msg.edit(f"❌ Error: {str(e)}")
    
    # 3. Duration ko format karo (f-string error fix)
    duration_seconds = song['duration']
    duration_str = f"{duration_seconds // 60}:{duration_seconds % 60:02d}"
    
    # 4. Thumbnail generate karo
    thumb_path = await generate_thumbnail(
        song['title'], 
        duration_str, 
        message.from_user.first_name, 
        song['id']
    )
    
    # 5. Player message ka caption banayo
    caption = (
        f"{STREAM_STARTED}\n\n"
        f"{TITLE.format(song['title'])}\n"
        f"{DURATION.format(duration_str)}\n"
        f"{REQUESTED_BY.format(message.from_user.mention)}"
    )
    
    # 6. Inline Keyboard
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("« 10", callback_data=f"seek|-10|{chat_id}"), 
            InlineKeyboardButton("« 30", callback_data=f"seek|-30|{chat_id}"), 
            InlineKeyboardButton("10 »", callback_data=f"seek|10|{chat_id}"), 
            InlineKeyboardButton("30 »", callback_data=f"seek|30|{chat_id}")
        ],
        [
            InlineKeyboardButton("▶️", callback_data=f"resume|0|{chat_id}"), 
            InlineKeyboardButton("⏸", callback_data=f"pause|0|{chat_id}"), 
            InlineKeyboardButton("⏭", callback_data=f"skip|0|{chat_id}"), 
            InlineKeyboardButton("⏹", callback_data=f"stop|0|{chat_id}")
        ],
        [
            InlineKeyboardButton("Close", callback_data="close")
        ]
    ])
    
    # 7. VC join & Play
    if chat_id not in active_players:
        # client.assistant main.py se aayega
        player = MusicPlayer(client.assistant) 
        await player.start()
        active_players[chat_id] = player
    else:
        player = active_players[chat_id]
    
    # 8. Gaana play karo
    try:
        await player.join_and_play(chat_id, song['file_path'])
    except Exception as e:
        await msg.edit(f"❌ VC Play Error: {str(e)}")
        return
    
    # 9. Processing message delete karo aur photo bhejo
    await msg.delete()
    await client.send_photo(
        chat_id,
        photo=thumb_path,
        caption=caption,
        reply_markup=keyboard
    )
