from os import getenv
from dotenv import load_dotenv

load_dotenv()

API_ID = int(getenv("API_ID"))
API_HASH = getenv("API_HASH")
BOT_TOKEN = getenv("BOT_TOKEN")
STRING_SESSION = getenv("STRING_SESSION")

OWNER_ID = int(getenv("OWNER_ID", "0"))
MONGO_DB_URI = getenv("MONGO_DB_URI")
LOGGER_ID = getenv("LOGGER_ID")
BOT_NAME = getenv("BOT_NAME", "Vibe Music XVibe")

YOUTUBE_API_KEY ="AIzaSyCSyCmdmMygUG0S8MrMKlSe1HioQjb1rEQ"
