from pyrogram import filters
from app import app

print("Group Plugin Loaded ✅")

@app.on_message(filters.command("chatid") & filters.group)
async def chat_id(client, message):
    await message.reply_text(
        f"Chat ID: `{message.chat.id}`"
    )

@app.on_message(filters.command("info") & filters.group)
async def user_info(client, message):
    user = None

    # Forward message user
    if message.reply_to_message and message.reply_to_message.from_user:
        user = message.reply_to_message.from_user

    # Username given
    elif len(message.command) > 1:
        try:
            user = await client.get_users(message.command[1])
        except:
            return await message.reply_text("User not found")

    # Own info
    else:
        user = message.from_user

    text = (
        f"User Info\n\n"
        f"Name: {user.first_name}\n"
        f"ID: `{user.id}`\n"
        f"Username: @{user.username if user.username else 'None'}"
    )

    await message.reply_text(text)
