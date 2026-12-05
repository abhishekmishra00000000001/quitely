from django.contrib import admin
from django.urls import path

from journal.views import health

urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz/", health, name="health"),
]
