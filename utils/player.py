from pyrogram import Client
from pytgcalls import PyTgCalls
from pytgcalls.types import MediaStream, GroupCallConfig

class MusicPlayer:
    def __init__(self, assistant_client: Client):
        self.assistant = assistant_client
        self.calls = PyTgCalls(self.assistant)
    
    async def start(self):
        await self.calls.start()
    
    async def join_and_play(self, chat_id, file_path):
        # auto_start=True se agar VC active nahi hai toh khud start karega
        stream = MediaStream(file_path, video_flags=0)
        await self.calls.play(chat_id, stream, config=GroupCallConfig(auto_start=True))
    
    async def leave(self, chat_id):
        await self.calls.leave_call(chat_id)

    async def pause(self, chat_id):
        await self.calls.pause_stream(chat_id)

    async def resume(self, chat_id):
        await self.calls.resume_stream(chat_id)

    async def seek(self, chat_id, seconds):
        await self.calls.seek_stream(chat_id, seconds)
