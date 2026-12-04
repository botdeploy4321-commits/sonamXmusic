from pyrogram import Client, filters
from pyrogram.types import CallbackQuery
from strings import *
from plugins.play import active_players

@Client.on_callback_query()
async def controls(client, callback: CallbackQuery):
    data = callback.data.split("|")
    action = data[0]
    value = int(data[1])
    chat_id = int(data[2])
    
    player = active_players.get(chat_id)
    if not player:
        return await callback.answer("❌ Koi stream nahi chal raha!", show_alert=True)

    if action == "pause":
        await player.pause(chat_id)
        await callback.answer(PAUSED.format(callback.from_user.first_name))
    elif action == "resume":
        await player.resume(chat_id)
        await callback.answer(RESUMED.format(callback.from_user.first_name))
    elif action == "seek":
        await player.seek(chat_id, value)
        await callback.answer(f"⏩ Seeked {value} seconds!")
    elif action == "skip":
        await callback.answer("⏭ Skipping to next...")
        # Logic for next song (needs queue system)
    elif action == "stop":
        await player.leave(chat_id)
        del active_players[chat_id]
        await callback.answer("⏹ Stream stopped!")
        await callback.message.delete()
    elif action == "close":
        await callback.message.delete()
