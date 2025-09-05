import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import streamlit as st

sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=st.secrets["SPOTIPY_CLIENT_ID"],
    client_secret=st.secrets["SPOTIPY_CLIENT_SECRET"]
))

def search_spotify_track(query):
    results = sp.search(q=query, limit=1, type='track')
    if results['tracks']['items']:
        track = results['tracks']['items'][0]
        return {
            'title': track['name'],
            'artist': track['artists'][0]['name'],
            'preview_url': track['preview_url'],
            'album_art': track['album']['images'][0]['url']
        }
    return None