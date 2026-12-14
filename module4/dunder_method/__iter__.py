"""Extend your existing Playlist class:
1. Implement __iter__() so that the playlist can be used directly in a for loop.
2. Print every song using for song in p1.
3. Convert the playlist into a list using list(p1).
4. Explain why return self.songs and return iter(self.songs) are not equivalent in this context."""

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

p1 = Playlist(["kjn", "jn", "r"])
for song in p1:
    print(song)

print(list(p1))#uses iter that was overriden in out=r class explanation

"""self.songs returns iterable object which is list, but iter(self.songs) returns iterator which follows lazy evaluation and used for generating iteable object and used in for loops internally"""