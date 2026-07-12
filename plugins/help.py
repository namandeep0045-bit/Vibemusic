from pyrogram import filters
from app import app

@app.on_message(filters.command("help"))
async def help_menu(_, message):
    await message.reply_text(
        """
**𝐕ɪʙᴇ 𝗠υsɪᴄ 𝐗𝐕ɪʙᴇ - ᴄᴏᴍᴍᴀɴᴅꜱ**

/start - sᴛᴀʀᴛ ᴛʜᴇ ʙᴏᴛ
/play - ᴘʟᴀʏ ᴍᴜꜱɪᴄ
/pause - ᴘᴀᴜꜱᴇ ᴍᴜꜱɪᴄ
/resume - ʀᴇꜱᴜᴍᴇ ᴍᴜꜱɪᴄ
/skip - ꜱᴋɪᴘ ᴛʀᴀᴄᴋ
/end - ꜱᴛᴏᴘ ꜱᴛʀᴇᴀᴍ
/ping - ʙᴏᴛ ᴘɪɴɢ
/queue - ǫᴜᴇᴜᴇ ʟɪꜱᴛ
/song - ᴄᴜʀʀᴇɴᴛ ꜱᴏɴɢ
"""
    )
