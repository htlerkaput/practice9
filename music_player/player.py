"""
player.py - Playlist and playback logic for the Music Player.
Uses pygame.mixer to load and control audio tracks.
"""

import os
import pygame


class MusicPlayer:
    """
    Manages a playlist of audio files and controls playback.

    Attributes
    ----------
    playlist      : list of absolute file paths
    current_index : index of the currently loaded track
    is_playing    : True while a track is playing (not stopped/paused)
    """

    def __init__(self):
        pygame.mixer.init()
        self.playlist: list[str] = []
        self.current_index: int  = 0
        self.is_playing: bool    = False

    # ------------------------------------------------------------------
    # Playlist management
    # ------------------------------------------------------------------

    def load_directory(self, directory: str) -> None:
        """Scan *directory* for .mp3 and .wav files and add them to playlist."""
        supported = (".mp3", ".wav", ".ogg")
        for fname in sorted(os.listdir(directory)):
            if fname.lower().endswith(supported):
                self.playlist.append(os.path.join(directory, fname))

    def add_track(self, path: str) -> None:
        """Add a single track path to the playlist."""
        self.playlist.append(path)

    # ------------------------------------------------------------------
    # Playback controls
    # ------------------------------------------------------------------

    def play(self) -> None:
        """Play (or resume) the current track."""
        if not self.playlist:
            return
        if pygame.mixer.music.get_busy() and self.is_playing:
            return  # already playing
        if not self.is_playing:
            self._load_current()
            pygame.mixer.music.play()
        self.is_playing = True

    def stop(self) -> None:
        """Stop playback entirely."""
        pygame.mixer.music.stop()
        self.is_playing = False

    def next_track(self) -> None:
        """Advance to the next track and play it."""
        if not self.playlist:
            return
        self.current_index = (self.current_index + 1) % len(self.playlist)
        self._load_and_play()

    def previous_track(self) -> None:
        """Go back to the previous track and play it."""
        if not self.playlist:
            return
        self.current_index = (self.current_index - 1) % len(self.playlist)
        self._load_and_play()

    # ------------------------------------------------------------------
    # Information
    # ------------------------------------------------------------------

    def current_track_name(self) -> str:
        """Return the filename (without path) of the current track."""
        if not self.playlist:
            return "No tracks loaded"
        return os.path.basename(self.playlist[self.current_index])

    def track_count(self) -> int:
        return len(self.playlist)

    def status(self) -> str:
        if not self.playlist:
            return "Empty playlist"
        return "▶ Playing" if self.is_playing else "■ Stopped"

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _load_current(self) -> None:
        """Load the current track into pygame.mixer without playing."""
        pygame.mixer.music.load(self.playlist[self.current_index])

    def _load_and_play(self) -> None:
        """Load current track and start playing immediately."""
        self._load_current()
        pygame.mixer.music.play()
        self.is_playing = True

    def check_end_of_track(self) -> None:
        """
        Call this every frame. If a track finished naturally,
        auto-advance to the next one.
        """
        if self.is_playing and not pygame.mixer.music.get_busy():
            self.next_track()
