from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Device, Playlist
from .serializers import PlaylistSerializer


# ------------------------
# Web Player Page
# ------------------------
def player_page(request):
    """
    Simple HTML page that will fetch playlist via JS.
    """
    return render(request, "player.html")


# ------------------------
# API Endpoint for Device Playlist
# ------------------------
@api_view(["GET"])
def device_playlist(request, device_key):
    """
    Return the playlist assigned to a device as JSON.
    """
    try:
        device = Device.objects.get(device_key=device_key)
    except Device.DoesNotExist:
        return Response({"error": "Device not found"}, status=404)

    playlist_qs = Playlist.objects.filter(device=device).order_by("order")
    serializer = PlaylistSerializer(
        playlist_qs, many=True, context={"request": request}
    )
    return Response({"device": device.name, "playlist": serializer.data})
