from pyrogram import filters
from app import app
from song_queue import get_queue


@app.on_message(filters.command("queue"))
async def queue_cmd(_, message):

    songs = get_queue(message.chat.id)

    if not songs:
        return await message.reply_text(
            "**ǫᴜᴇᴜᴇ ɪs ᴇᴍᴘᴛʏ**"
        )

    text = "**ᴜᴘᴄᴏᴍɪɴɢ sᴏɴɢs:**\n\n"

    for i, song in enumerate(songs, 1):
        text += f"{i}. {song['title']}\n"

    await message.reply_text(text)
