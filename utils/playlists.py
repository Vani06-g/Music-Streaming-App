print("✅ playlists.py loaded")
user_playlists = {}

def get_user_playlists(username):
    return user_playlists.get(username, [])

def save_playlist(username, playlist):
    user_playlists[username] = playlist

def add_song_to_playlist(username, song_id):
    playlist = user_playlists.get(username, [])
    if song_id not in playlist:
        playlist.append(song_id)
        user_playlists[username] = playlist

def remove_song_from_playlist(username, song_id):
    playlist = user_playlists.get(username, [])
    if song_id in playlist:
        playlist.remove(song_id)
        user_playlists[username] = playlist

def clear_playlist(username):
    user_playlists[username] = []