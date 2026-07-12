from song_queue import add_to_queue, get_next_song, get_queue, clear_queue
from playing import is_playing, set_playing, remove_playing


def queue_song(chat_id, song):
    if is_playing(chat_id):
        add_to_queue(chat_id, song)
        return False
    else:
        set_playing(chat_id, song)
        return True


def next_song(chat_id):
    song = get_next_song(chat_id)

    if song:
        set_playing(chat_id, song)
        return song

    remove_playing(chat_id)
    clear_queue(chat_id)
    return None
