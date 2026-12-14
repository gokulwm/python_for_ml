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
    def __iter__(self):
         return iter(self.songs)
         