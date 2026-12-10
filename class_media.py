class media():

    def play(self):
        raise NotImplementedError("subclass must impliment this method")

class audio(media):
    def __init__(self, filename, duration):
        self.filename = filename
        self.duration = duration

    def play(self):
        print(f"play audio file {self.filename} for {self.duration} minutes")


audio_instance = audio("song.mp3", 3)
audio_instance.play()
