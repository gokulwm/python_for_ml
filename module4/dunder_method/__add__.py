"""Extend the Playlist class:
1. Implement __add__() so that adding two playlists produces a new playlist containing songs from both.
2. Test that the new playlist contains all songs.
3. Print the lengths of all three playlists.
4. Verify that the original playlists remain unchanged."""

class Playlist:
    def __init__(self, songs):
            self.songs = songs.copy()
    def __len__(self):
        return len(self.songs)
    def __add__(self, other):
         if not isinstance(other, Playlist):
              return NotImplemented
         return Playlist(self.songs + other.songs)
    def __str__(self):
         return str(self.songs)

p1 = Playlist(["jfdk", "vkvl"])
p2 = Playlist(["lknv", "fjner"])
print(p1+p2)
print(p1 + 22)