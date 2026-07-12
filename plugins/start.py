import json
from pyrogram import filters
from app import app, user


def save_user(user_id):
    try:
        with open("users.json", "r") as f:
            users = json.load(f)
    except:
        users = []

    if user_id not in users:
        users.append(user_id)

    with open("users.json", "w") as f:
        json.dump(users, f)


def save_group(chat_id):
    try:
        with open("groups.json", "r") as f:
            groups = json.load(f)
    except:
        groups = []

    if chat_id not in groups:
        groups.append(chat_id)

    with open("groups.json", "w") as f:
        json.dump(groups, f)

