from pyrogram import filters
from pyrogram.types import ChatPermissions
from app import app


@app.on_message(filters.command("mute") & filters.group)
async def mute_user(client, message):
    if not message.reply_to_message:
        return await message.reply_text("Reply to a user")

    user_id = message.reply_to_message.from_user.id

    await app.restrict_chat_member(
        message.chat.id,
        user_id,
        ChatPermissions()
    )

    await message.reply_text("User muted ✅")


@app.on_message(filters.command("unmute") & filters.group)
async def unmute_user(client, message):
    if not message.reply_to_message:
        return await message.reply_text("Reply to a user")

    user_id = message.reply_to_message.from_user.id

    await app.restrict_chat_member(
        message.chat.id,
        user_id,
        ChatPermissions(
            can_send_messages=True
        )
    )

    await message.reply_text("User unmuted ✅")
@app.on_message(filters.command("ban") & filters.group)
async def ban_user(client, message):
    if not message.reply_to_message:
        return await message.reply_text("Reply to a user")

    user_id = message.reply_to_message.from_user.id

    await app.ban_chat_member(
        message.chat.id,
        user_id
    )

    await message.reply_text("User banned ✅")


@app.on_message(filters.command("unban") & filters.group)
async def unban_user(client, message):
    if not message.reply_to_message:
        return await message.reply_text("Reply to a user")

    user_id = message.reply_to_message.from_user.id

    await app.unban_chat_member(
        message.chat.id,
        user_id
    )

    await message.reply_text("User unbanned ✅")
