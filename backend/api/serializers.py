from rest_framework import serializers
from .models import Ping, PingResponse

class PingResponseSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = PingResponse
        fields = ["id", "username", "response", "created_at"]


class PingSerializer(serializers.ModelSerializer):
    sender_username = serializers.CharField(source="sender.username", read_only=True)
    responses = PingResponseSerializer(many=True, read_only=True)

    class Meta:
        model = Ping
        fields = [
            "id",
            "sender",
            "sender_username",
            "activity_type",
            "location_name",
            "latitude",
            "longitude",
            "created_at",
            "responses",
        ]