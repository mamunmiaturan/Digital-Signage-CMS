from rest_framework import serializers
from .models import Device, Video, Playlist

# Video serializer
class VideoSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Video
        fields = ('id', 'title', 'duration', 'file_url')

    def get_file_url(self, obj):
        request = self.context.get('request')
        if obj.file:
            return request.build_absolute_uri(obj.file.url)
        return ''


# Playlist serializer for API per device
class PlaylistSerializer(serializers.ModelSerializer):
    video = VideoSerializer()

    class Meta:
        model = Playlist
        fields = ('order', 'video')
