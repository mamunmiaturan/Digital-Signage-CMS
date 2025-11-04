from django.db import models

class Device(models.Model):
    name = models.CharField(max_length=100)
    device_key = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.name


class Video(models.Model):
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to='videos/')
    duration = models.PositiveIntegerField(default=0)  # in seconds
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Playlist(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name='playlists')
    video = models.ForeignKey(Video, on_delete=models.CASCADE)
    order = models.PositiveIntegerField(default=0)  # order in playlist

    def __str__(self):
        return f"{self.device.name} - {self.video.title}"
