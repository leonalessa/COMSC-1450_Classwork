class Playlist:
    def __init__(self, title):
        self.title = title
        self.songs = []

    def add_song(self, song_name):
        self.songs.append(song_name)

    def remove_song(self, song_name):
        if song_name in self.songs:
            self.songs.remove(song_name)
        else:
            print("Song not found.")

    def get_summary(self):
        return f"Playlist: {self.title}, Total Songs: {len(self.songs)}"



playlist = Playlist("Road Trip")

playlist.add_song("Life is a Highway")
playlist.add_song("On the Road Again")
playlist.add_song("Take It Easy")

playlist.remove_song("On the Road Again")

print(playlist.get_summary())
