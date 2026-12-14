"""Create a Playlist class:
1. Its constructor accepts a list of songs.
2. Store that list as an instance attribute.
3. Implement __len__() to return the number of songs.
4. Test it using len() with a playlist containing four songs."""

class Playlist:
    def __init__(self, songs):
        self.songs = songs.copy()
    def __len__(self):
        return len(self.songs)

p1 = Playlist(["ani", "kolaar416", "hiphop", "spb"])
print(len(p1))