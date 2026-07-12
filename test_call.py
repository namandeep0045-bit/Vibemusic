from pyrogram import Client
from pytgcalls import PyTgCalls
from config import API_ID, API_HASH, STRING_SESSION
import asyncio

user = Client(
    "new_session",
    api_id=API_ID,
    api_hash=API_HASH,
    session_string=STRING_SESSION
)

call = PyTgCalls(user)

async def main():
    await user.start()
    await call.start()
    print("VC Connection Ready ✅")
    await asyncio.Event().wait()

user.run(main())
