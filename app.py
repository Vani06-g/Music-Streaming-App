import streamlit as st
import pandas as pd
from utils.auth import create_user_table, add_user, login_user
from utils.recommender import cluster_songs, recommend_by_cluster
from utils.spotify_api import search_spotify_track
from utils.voice_search import get_voice_input
from utils.playlists import (
    get_user_playlists,
    save_playlist,
    add_song_to_playlist,
    remove_song_from_playlist,
    clear_playlist
)

print("✅ Starting MusicStream app")

# 🔍 Inspect raw CSV content line by line (optional debug)
with open("data/songs.csv", "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        print(f"Line {i+1}: {line.strip()}")

# ✅ Load and cluster songs
try:
    song_df = pd.read_csv("data/songs.csv", sep=",")
    print("✅ songs.csv loaded successfully")
except Exception as e:
    print(f"❌ Error loading songs.csv: {e}")
    st.error("Failed to load songs.csv. Please check formatting.")
    st.stop()

create_user_table()
song_df = cluster_songs(song_df)

# 🎨 Welcome Banner
st.markdown("""
<div style='text-align: center; padding: 20px; background-color: #FF4B4B; color: white; border-radius: 10px;'>
    <h2>🎉 Welcome to MusicStream 🎉</h2>
    <p>Your intelligent music companion.</p>
</div>
""", unsafe_allow_html=True)

# 📋 Sidebar Navigation
menu = ["🏠 Home", "🔐 Login", "🆕 Sign Up", "🎤 Voice Search"]
choice = st.sidebar.radio("Navigate", menu)

# 🆕 Sign Up
if choice == "🆕 Sign Up":
    st.subheader("Create New Account")
    new_user = st.text_input("Username")
    new_pass = st.text_input("Password", type='password')
    if st.button("Sign Up"):
        if not new_user or not new_pass:
            st.warning("Username and password cannot be empty.")
        elif login_user(new_user, new_pass):
            st.error("User already exists.")
        else:
            add_user(new_user, new_pass)
            st.success("Account created!")

# 🔐 Login
elif choice == "🔐 Login":
    st.subheader("Login")
    user = st.text_input("Username")
    passwd = st.text_input("Password", type='password')
    if st.button("Login"):
        user_data = login_user(user, passwd)
        if user_data:
            st.success(f"Welcome {user}!")
            st.subheader("🎯 Cluster-Based Recommendations")

            # Dummy user history (replace with actual logic later)
            history = [101, 102]
            recs = recommend_by_cluster(history, song_df)
            playlist = get_user_playlists(user)

            for _, row in recs.iterrows():
                try:
                    st.image(f"assets/album_art/{row['song_id']}.jpg", width=150)
                except:
                    st.warning("Album art not found.")
                st.markdown(f"**🎵 {row['title']}** by *{row['artist']}*")
                try:
                    st.audio(f"assets/audio/{row['song_id']}.mp3", format='audio/mp3')
                except:
                    st.warning("Audio file not found.")

                if st.button(f"➕ Add '{row['title']}' to Playlist", key=row['song_id']):
                    add_song_to_playlist(user, row['song_id'])
                    st.success(f"Added '{row['title']}' to your playlist!")

            # 📜 Playlist Display
            st.subheader("📜 Your Playlist")
            playlist = get_user_playlists(user)
            if playlist:
                for song_id in playlist:
                    song = song_df[song_df['song_id'] == song_id].iloc[0]
                    st.markdown(f"🎵 {song['title']} by {song['artist']}")
                    if st.button(f"❌ Remove '{song['title']}'", key=f"remove_{song_id}"):
                        remove_song_from_playlist(user, song_id)
                        st.warning(f"Removed '{song['title']}' from your playlist.")
                if st.button("🧹 Clear Playlist"):
                    clear_playlist(user)
                    st.success("Playlist cleared.")
            else:
                st.info("Your playlist is empty.")
        else:
            st.error("Invalid credentials")

# 🎤 Voice Search
elif choice == "🎤 Voice Search":
    st.subheader("🎤 Speak a song name")
    if st.button("Start Listening"):
        query = get_voice_input()
        st.info(f"You said: {query}")
        result = search_spotify_track(query)
        if result:
            st.image(result['album_art'], width=150)
            st.markdown(f"**🎵 {result['title']}** by *{result['artist']}*")
            st.audio(result['preview_url'])
        else:
            st.error("No match found on Spotify.")

# 🏠 Home
elif choice == "🏠 Home":
    st.subheader("🎵 Discover Music Like Never Before")
    st.markdown("""
    - 🔐 Secure login  
    - 🎯 Smart recommendations  
    - 📜 Personalized playlists  
    - 🎤 Voice-powered search  
    - 🎧 Spotify previews  
    """)