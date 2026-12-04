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
    
    # 3. Thumbnail
    thumb_path = await generate_thumbnail(song['title'], f"{song['duration']//60}:{song['duration']%60:02d}", message.from_user.first_name, song['id'])
    
    # 4. Player message
    caption = f"{STREAM_STARTED}\n\n{TITLE.format(song['title'])}\n{DURATION.format(f'{song['duration']//60}:{song['duration']%60:02d}')}\n{REQUESTED_BY.format(message.from_user.mention)}"
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("« 10", callback_data=f"seek|-10|{chat_id}"), InlineKeyboardButton("« 30", callback_data=f"seek|-30|{chat_id}"), InlineKeyboardButton("10 »", callback_data=f"seek|10|{chat_id}"), InlineKeyboardButton("30 »", callback_data=f"seek|30|{chat_id}")],
        [InlineKeyboardButton("▶️", callback_data=f"resume|0|{chat_id}"), InlineKeyboardButton("⏸", callback_data=f"pause|0|{chat_id}"), InlineKeyboardButton("⏭", callback_data=f"skip|0|{chat_id}"), InlineKeyboardButton("⏹", callback_data=f"stop|0|{chat_id}")],
        [InlineKeyboardButton("Close", callback_data="close")]
    ])
    
    # 5. VC join & Play
    if chat_id not in active_players:
        player = MusicPlayer(client.assistant) # client.assistant main.py se aayega
        await player.start()
        active_players[chat_id] = player
    else:
        player = active_players[chat_id]
    
    await player.join_and_play(chat_id, song['file_path'])
    
    # 6. Delete processing & send result
    await msg.delete()
    await client.send_photo(
        chat_id,
        photo=thumb_path,
        caption=caption,
        reply_markup=keyboard
    )
