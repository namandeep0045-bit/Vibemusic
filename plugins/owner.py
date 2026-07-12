import json
import os
import sys
import time
import platform

import pyrogram
import pytgcalls

from pyrogram import filters
from app import app, user
from config import OWNER_ID

START_TIME = time.time()


@app.on_message(filters.command("stats") & filters.user(OWNER_ID))
async def stats(_, message):
    uptime = int(time.time() - START_TIME)

    text = (
        "📊 **Bot Stats**\n\n"
        f"⏱ Uptime: `{uptime} sec`\n"
        f"🐍 Python: `{platform.python_version()}`\n"
        f"🤖 Pyrogram: `{pyrogram.__version__}`\n"
        f"🎵 PyTgCalls: `{pytgcalls.__version__}`"
    )

    await message.reply_text(text)


@app.on_message(filters.command("restart") & filters.user(OWNER_ID))
async def restart(_, message):
    await message.reply_text("🔄 Restarting bot...")
    os.execl(sys.executable, sys.executable, *sys.argv)


@app.on_message(filters.command("logs") & filters.user(OWNER_ID))
async def logs(_, message):
    try:
        await message.reply_document(
            "unknown_errors.txt",
            caption="📄 Bot Logs"
        )
    except FileNotFoundError:
        await message.reply_text("❌ No log file found.")

@app.on_message(filters.command("addsudo") & filters.user(OWNER_ID))
async def addsudo(_, message):
    if len(message.command) != 2:
        return await message.reply_text("Usage: /addsudo user_id")

    user_id = int(message.command[1])

    try:
        with open("sudo.json", "r") as f:
            sudo = json.load(f)
    except:
        sudo = []

    if user_id not in sudo:
        sudo.append(user_id)

    with open("sudo.json", "w") as f:
        json.dump(sudo, f)

    await message.reply_text(f"✅ `{user_id}` added as Sudo User.")


@app.on_message(filters.command("delsudo") & filters.user(OWNER_ID))
async def delsudo(_, message):
    if len(message.command) != 2:
        return await message.reply_text("Usage: /delsudo user_id")

    user_id = int(message.command[1])

    try:
        with open("sudo.json", "r") as f:
            sudo = json.load(f)
    except:
        sudo = []

    if user_id in sudo:
        sudo.remove(user_id)

    with open("sudo.json", "w") as f:
        json.dump(sudo, f)

    await message.reply_text(f"❌ `{user_id}` removed from Sudo Users.")


@app.on_message(filters.command("sudolist") & filters.user(OWNER_ID))
async def sudolist(_, message):
    try:
        with open("sudo.json", "r") as f:
            sudo = json.load(f)
    except:
        sudo = []

    if not sudo:
        return await message.reply_text("❌ No Sudo Users Found.")

    text = "👑 **Sudo Users**\n\n"

    for i, uid in enumerate(sudo, start=1):
        text += f"{i}. `{uid}`\n"

    await message.reply_text(text)

@app.on_message(filters.command("broadcast") & filters.user(OWNER_ID))
async def broadcast(_, message):
    if not message.reply_to_message and len(message.command) < 2:
        return await message.reply_text(
            "Usage: Reply to a message or use /broadcast text"
        )

    success = 0
    failed = 0

    if message.reply_to_message:
        msg = message.reply_to_message
    else:
        msg = None
        text = message.text.split(None, 1)[1]

    async for dialog in user.get_dialogs():
        try:
            if msg:
                await msg.copy(dialog.chat.id)
            else:
                await app.send_message(dialog.chat.id, text)

            success += 1

        except:
            failed += 1

    await message.reply_text(
        f"📢 Broadcast Completed\n\n"
        f"✅ Success: {success}\n"
        f"❌ Failed: {failed}"
    )


@app.on_message(filters.command("botstats") & filters.user(OWNER_ID))
async def botstats(_, message):

    try:
        with open("users.json", "r") as f:
            users = json.load(f)
    except:
        users = []

    try:
        with open("groups.json", "r") as f:
            groups = json.load(f)
    except:
        groups = []

    text = (
        "📊 **Bot Statistics**\n\n"
        f"👤 Users: `{len(users)}`\n"
        f"👥 Groups: `{len(groups)}`\n"
        f"📦 Total Chats: `{len(users) + len(groups)}`"
    )

    await message.reply_text(text)
