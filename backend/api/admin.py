from django.contrib import admin
from .models import Ping, PingResponse

admin.site.register(Ping)
admin.site.register(PingResponse)