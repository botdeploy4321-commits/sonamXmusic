from motor.motor_asyncio import AsyncIOMotorClient
from config import Config

class Database:
    def __init__(self):
        self.client = AsyncIOMotorClient(Config.MONGO_DB_URI)
        self.db = self.client["SonamBMusic"]
        self.groups = self.db["groups"]

    async def add_group(self, chat_id):
        await self.groups.update_one(
            {"chat_id": chat_id},
            {"$set": {"chat_id": chat_id}},
            upsert=True
        )

    async def get_all_groups(self):
        return [g["chat_id"] async for g in self.groups.find()]

db = Database()
