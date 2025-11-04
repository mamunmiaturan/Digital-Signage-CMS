from django.urls import path
from . import views

urlpatterns = [
    path("player/", views.player_page, name="player-page"),
    # API endpoint to get playlist for a device
    path(
        "api/device/<str:device_key>/playlist/",
        views.device_playlist,
        name="device-playlist",
    ),
]
