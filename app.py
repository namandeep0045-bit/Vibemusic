from pyrogram import Client
from config import API_ID, API_HASH, BOT_TOKEN, STRING_SESSION
from pytgcalls import PyTgCalls

app = Client(
    "VibeMusicXvibe",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

user = Client(
    "music_user",
    api_id=API_ID,
    api_hash=API_HASH,
    session_string=STRING_SESSION
)

call = PyTgCalls(user)
