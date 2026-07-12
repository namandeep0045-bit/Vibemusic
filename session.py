from pyrogram import Client

api_id = 33632118
api_hash = "f113d4383e47794984e891fb0b3a1557"

app = Client(
    "my_account",
    api_id=api_id,
    api_hash=api_hash,
    in_memory=True
)

with app:
    print("\nYour Session String:\n")
    print(app.export_session_string())
