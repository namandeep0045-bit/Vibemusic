from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from progress import start_progress


async def send_now_playing(message, title, duration, thumbnail):

    music_buttons = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "00:00 ━━━━━━━━━━━━ " + duration,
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

        return sent

    else:
        return await message.reply_text(
            f"✨ **{title}**"
        )
