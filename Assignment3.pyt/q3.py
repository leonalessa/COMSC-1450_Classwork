# Parent Class
class MediaItem:
    def __init__(self, title, minutes):
        self.title = title
        self.minutes = minutes

    def play(self):
        return f"Playing {self.title} ({self.minutes} mins)"


# Child Class
class PodcastEpisode(MediaItem):
    def __init__(self, title, minutes, host):
        super().__init__(title, minutes)
        self.host = host

    def play(self):
        return f"{super().play()} - Hosted by {self.host}"


# Testing
episode = PodcastEpisode("Tech Talk", 45, "Alex")
print(episode.play())
