from playing import remove_playing
from pyrogram import filters
from app import app
from app import app, call
from song_queue import get_next_song
from pytgcalls.types import MediaStream, AudioQuality
from queue_manager import next_song
from now_playing import send_now_playing

@app.on_message(filters.command("pause"))
async def pause(_, message):
    try:
        await call.pause_stream(message.chat.id)
        await message.reply_text("⏸️ Music paused.")
    except Exception as e:
        await message.reply_text(f"❌ Error: {e}")

@app.on_message(filters.command("resume"))
async def resume(_, message):
    try:
        await call.resume_stream(message.chat.id)
        await message.reply_text("▶️ Music resumed.")
    except Exception as e:
        await message.reply_text(f"❌ Error: {e}")

@app.on_message(filters.command("end"))
async def end(_, message):
    try:
        await call.leave_call(message.chat.id)
        remove_playing(message.chat.id)

        await message.reply_text("⏹️ Stream stopped.")
    except Exception as e:
        await message.reply_text(f"❌ Error: {e}")
 

@app.on_message(filters.command("skip"))
async def skip(_, message):
    try:
        song = next_song(message.chat.id)

        if not song:
            remove_playing(message.chat.id)
            await call.leave_call(message.chat.id)
            return await message.reply_text("⏹️ Queue finished.")

        await call.play(
            message.chat.id,
            MediaStream(
                song["url"],
                audio_parameters=AudioQuality.LOW,
                video_flags=MediaStream.Flags.IGNORE
            )
        )

        await send_now_playing(
    message,
    song["title"],
    song["duration"],
    song["thumbnail"]
)

    except Exception as e:
        await message.reply_text(f"❌ Error: {e}")
