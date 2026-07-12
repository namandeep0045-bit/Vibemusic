from pyrogram import filters
from app import app
import time

@app.on_message(filters.command("ping"))
async def ping(_, message):
    start = time.time()
    msg = await message.reply_text("🏓 Pinging...")
    end = time.time()

    ms = round((end - start) * 1000)

    await msg.edit_text(f"🏓 Pong!\n\n⚡ Response Time: `{ms} ms`")
