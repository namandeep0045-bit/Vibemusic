playing = {}

def is_playing(chat_id):
    return chat_id in playing

def set_playing(chat_id, song):
    playing[chat_id] = song

def remove_playing(chat_id):
    playing.pop(chat_id, None)
