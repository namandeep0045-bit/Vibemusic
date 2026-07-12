from pyrogram import filters
from app import app, call
from pytgcalls.types import MediaStream, VideoQuality
import yt_dlp
import requests
from config import YOUTUBE_API_KEY


@app.on_message(filters.command("vplay"))
async def vplay(_, message):

    if len(message.command) < 2:
        return await message.reply_text(
            "Usage: /vplay song name"
        )

    query = " ".join(message.command[1:])

    try:
        msg = await message.reply_text("🔎 Searching...")

        url = (
            "https://www.googleapis.com/youtube/v3/search?"
            f"part=snippet&type=video&maxResults=1&q={query}"
            f"&key={YOUTUBE_API_KEY}"
        )

        data = requests.get(url).json()

        video_id = data["items"][0]["id"]["videoId"]

        youtube_url = (
            f"https://www.youtube.com/watch?v={video_id}"
        )

        ydl_opts = {
            "format": "worst",
            "quiet": True,
            "noplaylist": True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(
                youtube_url,
                download=False
            )

        title = info.get("title", "Unknown")

        stream_url = info["url"]

        if not stream_url:
            raise Exception("Video stream not found")

        try:
            await msg.delete()
        except:
            pass

        await call.play(
            message.chat.id,
            MediaStream(
    stream_url
)
        )

        await message.reply_text(
            f"**Now Playing Video**\n\n{title}"
        )

    except Exception as e:
        await message.reply_text(
            f"❌ Error: {e}"
        )
