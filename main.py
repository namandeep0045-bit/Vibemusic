from pyrogram.types import ChatMemberUpdated
import os
from pytgcalls.types import MediaStream, AudioQuality
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from pytgcalls.types import MediaStream
import yt_dlp
from config import API_ID, API_HASH, BOT_TOKEN, STRING_SESSION,YOUTUBE_API_KEY


from app import app, user, call

import plugins.group
import plugins.admin
from progress import start_progress
from song_queue import add_to_queue, get_queue
from now_playing import send_now_playing
import plugins.video_play
from playing import is_playing, set_playing, remove_playing
from queue_manager import queue_song
import plugins.music_control
import plugins.help
import plugins.ping
import plugins.owner
import requests
from pyrogram.errors import UserAlreadyParticipant

@app.on_message(filters.new_chat_members)
async def assistant_join(_, message):
    try:
        me = await app.get_me()

        # Bot add hua hai ya nahi
        if not any(member.id == me.id for member in message.new_chat_members):
            return

        # Invite link banao
        invite = await app.export_chat_invite_link(message.chat.id)

        # Assistant join kare
        await user.join_chat(invite)

        await message.reply("✅ Assistant joined successfully.")

    except UserAlreadyParticipant:
        await message.reply("✅ Assistant is already in this group.")

    except Exception as e:
        print(f"Assistant join error: {e}")
from pyrogram.types import ChatMemberUpdated

@app.on_chat_member_updated()
async def bot_added(client, update: ChatMemberUpdated):

    if update.new_chat_member and update.new_chat_member.user.is_self:

        await client.send_message(
            update.chat.id,
            """╭─── ✦ ᴠɪʙᴇᴍᴜsɪᴄx ✦ ───╮

✨ ᴛʜᴀɴᴋs ғᴏʀ ᴀᴅᴅɪɴɢ ᴍᴇ!

ᴘʟᴇᴀsᴇ ᴍᴀᴋᴇ ᴍᴇ ᴀᴅᴍɪɴ
ᴛᴏ ᴜsᴇ ᴀʟʟ ᴍᴜsɪᴄ ғᴇᴀᴛᴜʀᴇs.

ʀᴇǫᴜɪʀᴇᴅ ᴘᴇʀᴍɪssɪᴏɴs:
• ᴍᴀɴᴀɢᴇ ᴠɪᴅᴇᴏ ᴄʜᴀᴛ
• ᴅᴇʟᴇᴛᴇ ᴍᴇssᴀɢᴇs
• ɪɴᴠɪᴛᴇ ᴜsᴇʀs

╰──────────────╯"""
        )
@app.on_message(filters.command("play"))
async def play(_, message):
    if len(message.command) < 2:
      return await message.reply(
        """╭─── ✦ ᴠɪʙᴇ ᴍᴜꜱɪᴄ x ✦ ───╮

**ɴᴏ sᴏɴɢ ɴᴀᴍᴇ ᴘʀᴏᴠɪᴅᴇᴅ**

**ᴜsᴀɢᴇ :**
/play [sᴏɴɢ ɴᴀᴍᴇ]

╰───────────────❖"""
    )

    bot = await app.get_chat_member(message.chat.id, "me")

    if not bot.privileges:
        return await message.reply_text(
    " **I need to be an admin to play music!**\n\n"
    "Please make me an admin and allow these permissions:\n"
    "• Manage Voice Chats\n"
    "• Delete Messages (optional)\n"
    "• Invite Users (optional)"
    )

    try:
        await call.get_participants(message.chat.id)
    except Exception:
        return await message.reply_text(
        "**ᴠᴏɪᴄᴇ ᴄʜᴀᴛ ɪꜱ ɴᴏᴛ ᴀᴄᴛɪᴠᴇ!**\n\n"
        "ᴘʟᴇᴀꜱᴇ ꜱᴛᴀʀᴛ ᴀ ᴠᴏɪᴄᴇ ᴄʜᴀᴛ ꜰɪʀꜱᴛ,\n"
        "ᴛʜᴇɴ ᴜꜱᴇ **/play** ᴀɢᴀɪɴ."
    )

    query = " ".join(message.command[1:])

    try:
        await user.get_chat(message.chat.id)
    except:
        try:
            invite = await app.export_chat_invite_link(message.chat.id)
            await user.join_chat(invite)
        except Exception as e:
            print("Assistant join:", e)

    try:
        await message.delete()
    except:
        pass

    searching = await message.reply("🧪")
        

   

    ydl_opts = {
    "format": "bestaudio/best",
    "outtmpl": "downloads/%(id)s.%(ext)s",
    "noplaylist": True,
    "skip_download": True,
    "cookiefile": "/etc/secrets/cookies.txt",
    "quiet": True,
}
    

    url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&type=video&maxResults=1&q={query}&key={YOUTUBE_API_KEY}"

    data = requests.get(url).json()

    video_id = data["items"][0]["id"]["videoId"]

    youtube_url = f"https://www.youtube.com/watch?v={video_id}"

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(youtube_url, download=False)
        entry = info
    
        file_path = ydl.prepare_filename(info)

        if "requested_downloads" in info:
            file_path = info["requested_downloads"][0]["filepath"]

    await searching.delete()
    print(file_path)

    duration = entry.get("duration", 0)

    minutes = duration // 60
    seconds = duration % 60

    duration = f"{minutes:02d}:{seconds:02d}"
    title = entry.get("title", "Unknown").split("|")[0].strip()
    video_id = entry.get("id")
    thumbnail = f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"

    song = {
        "url": file_path,
        "title": title,
        "duration": duration,
        "thumbnail": thumbnail
    }


    play_now = queue_song(message.chat.id, song)

    if not play_now:
        await message.reply_text(
            f"**ǫᴜᴇᴜᴇᴅ**\n\n{title}"
        )
        return

    await call.play(
    message.chat.id,
    MediaStream(
        file_path,
        audio_parameters=AudioQuality.MEDIUM,
        video_flags=MediaStream.Flags.IGNORE

   )
 )



    music_buttons = InlineKeyboardMarkup(
    [
        [
            InlineKeyboardButton(
                "00:00 ━━━━━━━━━━━━ 03:16",
                callback_data="progress"
            )
        ],
        [
            InlineKeyboardButton(
    "❖ ᴀᴅᴅ ᴍᴇ ᴛᴏ ɢʀᴏᴜᴘ ❖",
    url="https://t.me/VibeMusicXVibe_bot?startgroup=true"
)
        ],
        [
            InlineKeyboardButton(
                "ᴄʟᴏꜱᴇ",
                callback_data="close"
            )
        ]
    ]
)

    print("Thumbnail:", thumbnail)
    print("Title:", title)

    if thumbnail:
        sent = await message.reply_photo(
            photo=thumbnail,
            caption=f"""╭──〔 **ᴠɪʙᴇ ᴍᴜꜱɪᴄ x** 〕──╮

➥ **ɴᴏᴡ ᴘʟᴀʏɪɴɢ :** {title}
➥ **ᴅᴜʀᴀᴛɪᴏɴ :** {duration}
➥ **ʀᴇǫᴜᴇꜱᴛᴇᴅ ʙʏ :** {message.from_user.mention}

╰───────────────❖""",
            reply_markup=music_buttons
        )

        await start_progress(message.chat.id, sent)
    else:
               await message.reply(
            f"✨ **{title}**"
        )

buttons = InlineKeyboardMarkup(
    [
        [
            InlineKeyboardButton(
                "ᴀᴅᴅ ᴍᴇ ᴛᴏ ɢʀᴏᴜᴘ",
                url="https://t.me/VibeMusicXVibe_bot?startgroup=true"
            )
        ],
        [
            InlineKeyboardButton(
                "ᴄᴏᴍᴍᴀɴᴅꜱ",
                callback_data="commands"
            ),
            InlineKeyboardButton(
                "ᴏᴡɴᴇʀ",
                url="https://t.me/Namankumarv"
            )
        ],
        [
            InlineKeyboardButton(
                "ꜱᴜᴘᴘᴏʀᴛ",
                url="https://t.me/Vibexmusicbots"
            ),
            InlineKeyboardButton(
                "ᴜᴘᴅᴀᴛᴇꜱ",
                url="https://t.me/Vibesxmusic"
            )
        ]
    ]
)
            

@app.on_message(filters.command("start"))
async def start(_, message):
    await message.reply_photo(
        photo="https://i.ibb.co/kVMQDtN2/image.jpg",
        caption=f"""**нєу** {message.from_user.mention}, ✨

๏ ᴛʜɪs ɪs **𝐕ɪʙᴇ 𝗠υsɪᴄ 𝐗𝐕ɪʙᴇ**

➻ ᴀ ꜰᴀꜱᴛ, ꜱᴛᴀʙʟᴇ & ᴘᴏᴡᴇʀꜰᴜʟ ᴛᴇʟᴇɢʀᴀᴍ ᴍᴜꜱɪᴄ ʙᴏᴛ.

➻ ꜱᴛʀᴇᴀᴍ ʜɪɢʜ Qᴜᴀʟɪᴛʏ ᴍᴜꜱɪᴄ, ᴠɪᴅᴇᴏꜱ & ʟɪᴠᴇ ꜱᴛʀᴇᴀᴍꜱ.

➻ ⚡ ꜰᴀꜱᴛ • ꜱᴛᴀʙʟᴇ • 24/7 ᴏɴʟɪɴᴇ.

➻ 🎧 ᴊᴜꜱᴛ ᴀᴅᴅ ᴍᴇ ᴛᴏ ʏᴏᴜʀ ɢʀᴏᴜᴘ ᴀɴᴅ ᴇɴᴊᴏʏ ɴᴏɴ-ꜱᴛᴏᴘ ᴍᴜꜱɪᴄ.

๏ ᴇɴᴊᴏʏ ᴛʜᴇ ʙᴇꜱᴛ ᴍᴜꜱɪᴄ ᴇxᴘᴇʀɪᴇɴᴄᴇ ᴡɪᴛʜ ❤️ **𝐕ɪʙᴇ 𝗠υsɪᴄ 𝐗𝐕ɪʙᴇ** ❤️""",
        reply_markup=buttons
    )
print("Bot Started...")
@app.on_callback_query(filters.regex("commands"))
async def commands_menu(_, query):
    await query.message.edit_caption(
        caption="""
**𝐕ɪʙᴇ 𝗠υsɪᴄ 𝐗𝐕ɪʙᴇ - ᴄᴏᴍᴍᴀɴᴅꜱ**

start - sᴛᴀʀᴛ ᴛʜᴇ ʙᴏᴛ
help - ʜᴇʟᴘ ᴍᴇɴᴜ
play - ᴘʟᴀʏ ᴍᴜꜱɪᴄ
vplay - ᴘʟᴀʏ ᴠɪᴅᴇᴏ
pause - ᴘᴀᴜꜱᴇ ᴍᴜꜱɪᴄ
resume - ʀᴇꜱᴜᴍᴇ ᴍᴜꜱɪᴄ
skip - ꜱᴋɪᴘ ᴛʀᴀᴄᴋ
end - ꜱᴛᴏᴘ ꜱᴛʀᴇᴀᴍ
ping - ʙᴏᴛ ᴘɪɴɢ
""",
        reply_markup=InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        "ʙᴀᴄᴋ",
                        callback_data="back"
                    )
                ]
            ]
        )
    )
@app.on_callback_query(filters.regex("back"))
async def back_menu(_, query):
    await query.message.edit_caption(
        caption=f"""**нєу** {query.from_user.mention}, ✨

๏ ᴛʜɪs ɪs **𝐕ɪʙᴇ 𝗠υsɪᴄ 𝐗𝐕ɪʙᴇ**

➻ ᴀ ꜰᴀꜱᴛ, ꜱᴛᴀʙʟᴇ & ᴘᴏᴡᴇʀꜰᴜʟ ᴛᴇʟᴇɢʀᴀᴍ ᴍᴜꜱɪᴄ ʙᴏᴛ.

➻ ꜱᴛʀᴇᴀᴍ ʜɪɢʜ Qᴜᴀʟɪᴛʏ ᴍᴜꜱɪᴄ, ᴠɪᴅᴇᴏꜱ & ʟɪᴠᴇ ꜱᴛʀᴇᴀᴍꜱ.

➻ ⚡ ꜰᴀꜱᴛ • ꜱᴛᴀʙʟᴇ • 24/7 ᴏɴʟɪɴᴇ.

➻ 🎧 ᴊᴜꜱᴛ ᴀᴅᴅ ᴍᴇ ᴛᴏ ʏᴏᴜʀ ɢʀᴏᴜᴘ ᴀɴᴅ ᴇɴᴊᴏʏ ɴᴏɴ-ꜱᴛᴏᴘ ᴍᴜꜱɪᴄ.

๏ ᴇɴᴊᴏʏ ᴛʜᴇ ʙᴇꜱᴛ ᴍᴜꜱɪᴄ ᴇxᴘᴇʀɪᴇɴᴄᴇ ᴡɪᴛʜ ❤️ **𝐕ɪʙᴇ 𝗠υsɪᴄ 𝐗𝐕ɪʙᴇ** ❤️""",
        reply_markup=buttons
    )

@app.on_callback_query(filters.regex("^close$"))
async def close_callback(_, query):
    await query.message.delete()


import asyncio

async def main():
    await user.start()
    await call.start()
    print("Music VC Ready ✅")

    await app.start()
    print("Bot Started ✅")

    await asyncio.Event().wait()

app.run(main())

