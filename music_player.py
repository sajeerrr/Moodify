# music_player.py

import os
import random
import pygame


class MusicPlayer:

    def __init__(self):

        pygame.mixer.init()

        self.current_song = None

        self.song_folders = {
            "happy": "songs/happy",
            "sad": "songs/sad",
            "neutral": "songs/neutral",
            "angry": "songs/sad",
            "fear": "songs/neutral",
            "surprise": "songs/happy"
        }

    def get_random_song(self, emotion):

        folder = self.song_folders.get(
            emotion,
            "songs/neutral"
        )

        if not os.path.exists(folder):
            return None

        songs = [
            song for song in os.listdir(folder)
            if song.endswith(".mp3")
        ]

        if not songs:
            return None

        selected_song = random.choice(songs)

        return os.path.join(folder, selected_song)

    def play_song(self, emotion):

        song_path = self.get_random_song(emotion)

        if not song_path:
            print("No song found")
            return

        # Avoid replaying same song
        if self.current_song == song_path:
            return

        try:

            pygame.mixer.music.stop()

            pygame.mixer.music.load(song_path)

            pygame.mixer.music.play()

            self.current_song = song_path

            print(f"\n🎵 Playing: {song_path}")

        except Exception as e:
            print("Music Error:", e)

    def stop_music(self):

        pygame.mixer.music.stop()