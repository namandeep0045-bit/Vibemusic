import asyncio
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

_progress_tasks = {}


def make_bar(current: int, total: int, length: int = 12):
    if total <= 0:
        return "─" * length

    filled = int((current / total) * length)
    if filled > length:
        filled = length

    return "━" * filled + "─" * (length - filled)


def make_markup(current: int, total: int):
    current_m = current // 60
    current_s = current % 60

    total_m = total // 60
    total_s = total % 60

    bar = make_bar(current, total)

    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    f"{current_m:02d}:{current_s:02d} {bar} {total_m:02d}:{total_s:02d}",
                    callback_data="progress"
                )
            ],
            [
                InlineKeyboardButton(
                    "ᴀᴅᴅ ᴍᴇ ᴛᴏ ɢʀᴏᴜᴘ",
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


async def start_progress(chat_id, message):
    if chat_id in _progress_tasks:
        _progress_tasks[chat_id].cancel()

    async def runner():
        current = 0
        total = 196  # अभी temporary (03:16)

        while current <= total:
            try:
                await message.edit_reply_markup(
                    reply_markup=make_markup(current, total)
                )
            except Exception:
                break

            await asyncio.sleep(5)
            current += 5

    task = asyncio.create_task(runner())
    _progress_tasks[chat_id] = task
