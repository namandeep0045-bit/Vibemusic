from pyrogram.types import ChatMemberUpdated
import os
from pytgcalls.types import MediaStream, AudioQuality
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from pytgcalls.types import MediaStream
import yt_dlp
from config import API_ID, API_HASH, BOT_TOKEN, STRING_SESSION


from app import app, user, call

import plugins.group
import plugins.admin
import plugins.music_control
import plugins.help
import plugins.ping
import plugins.owner
import requests
from config import YOUTUBE_API_KEY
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
        return await message.reply("Song name likho\nExample: /play Arijit Singh")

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
        "quiet": True,
        "noplaylist": True,
    "extract_flat": False,

}
    

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch1:{query}", download=False)
        entry = info["entries"][0]
    await searching.delete()

    audio_url = entry["url"]
    print(audio_url)


    await call.play(
        message.chat.id,
        MediaStream(
            audio_url,
            audio_parameters=AudioQuality.LOW,
            video_flags=MediaStream.Flags.IGNORE
        )
    )


    try:
        await message.delete()
    except Exception as e:
        print(f"Delete error: {e}")

    title = entry.get("title", "Unknown")
    video_id = entry.get("id")
    thumbnail = f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg"


    print("Thumbnail:", thumbnail)
    print("Title:", title)

    if thumbnail:
        await message.reply_photo(
            photo=thumbnail,
            caption=f"✨ **{title}**"
        )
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
import asyncio

async def main():
    await user.start()
    await call.start()
    print("Music VC Ready ✅")

    await app.start()
    print("Bot Started ✅")

    await asyncio.Event().wait()

app.run(main())

