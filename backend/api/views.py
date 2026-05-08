from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from django.contrib.auth.models import User

from .models import Ping, PingResponse
from .serializers import PingSerializer


@api_view(["GET"])
def ping_list(request):
    pings = Ping.objects.all().order_by("-created_at")
    serializer = PingSerializer(pings, many=True)
    return Response(serializer.data)


@api_view(["POST"])
def create_ping(request):
    sender_id = request.data.get("sender")
    activity_type = request.data.get("activity_type")
    location_name = request.data.get("location_name")
    latitude = request.data.get("latitude")
    longitude = request.data.get("longitude")

    try:
        sender = User.objects.get(id=sender_id)
    except User.DoesNotExist:
        return Response({"error": "Sender not found"}, status=status.HTTP_404_NOT_FOUND)

    ping = Ping.objects.create(
        sender=sender,
        activity_type=activity_type,
        location_name=location_name,
        latitude=latitude,
        longitude=longitude,
    )

    serializer = PingSerializer(ping)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["POST"])
def respond_to_ping(request, ping_id):
    user_id = request.data.get("user")
    response = request.data.get("response")

    try:
        ping = Ping.objects.get(id=ping_id)
        user = User.objects.get(id=user_id)
    except Ping.DoesNotExist:
        return Response({"error": "Ping not found"}, status=status.HTTP_404_NOT_FOUND)
    except User.DoesNotExist:
        return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)

    ping_response, created = PingResponse.objects.update_or_create(
        ping=ping,
        user=user,
        defaults={"response": response},
    )

    serializer = PingSerializer(ping)
    return Response(serializer.data)