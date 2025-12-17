import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import json
import os

sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIFY_CLIENT_SECRET")
    )
)

USERS_FILE = "users.json"

def load_users():
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(data):
    with open(USERS_FILE, "w") as f:
        json.dump(data, f, indent=4)

def extract_user_id(url):
    return url.rstrip("/").split("/")[-1]

def login_user(discord_id, profile_url):
    users = load_users()
    users[str(discord_id)] = extract_user_id(profile_url)
    save_users(users)

def logout_user(discord_id):
    users = load_users()
    users.pop(str(discord_id), None)
    save_users(users)

def get_user_playlists(discord_id):
    users = load_users()
    user_id = users.get(str(discord_id))
    if not user_id:
        return None

    playlists = sp.user_playlists(user_id)
    return playlists["items"]

def get_playlist_tracks(playlist_url):
    playlist_id = playlist_url.split("/")[-1].split("?")[0]
    tracks = sp.playlist_items(playlist_id)

    results = []
    for item in tracks["items"]:
        track = item["track"]
        if track:
            name = track["name"]
            artist = track["artists"][0]["name"]
            results.append(f"{name} {artist}")
    return results
