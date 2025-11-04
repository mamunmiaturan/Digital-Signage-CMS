from django.contrib import admin
from .models import Device, Video, Playlist

# ------------------------
# Device admin
# ------------------------
@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ('name', 'device_key')
    search_fields = ('name', 'device_key')


# ------------------------
# Video admin
# ------------------------
@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at', 'duration')
    search_fields = ('title',)
    ordering = ('-uploaded_at',)


# ------------------------
# Playlist admin
# ------------------------
@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ('device', 'video', 'order')
    list_filter = ('device',)
    ordering = ('device', 'order')
