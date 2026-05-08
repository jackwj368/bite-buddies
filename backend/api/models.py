from django.db import models
from django.contrib.auth.models import User

class Ping(models.Model):
    ACTIVITY_CHOICES = [
        ("eating", "Eating"),
        ("studying", "Studying"),
    ]

    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=10, choices=ACTIVITY_CHOICES)

    location_name = models.CharField(max_length=255)
    latitude = models.FloatField()
    longitude = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender.username} is {self.activity_type}"


class PingResponse(models.Model):
    RESPONSE_CHOICES = [
        ("coming", "Coming"),
        ("not_coming", "Not Coming"),
    ]

    ping = models.ForeignKey(Ping, on_delete=models.CASCADE, related_name="responses")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    response = models.CharField(max_length=15, choices=RESPONSE_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.response}"