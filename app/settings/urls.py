from django.urls import path

from app.settings.views import HelloView

urlpatterns = [
    path("hello/", HelloView.as_view(), name="hello")
]

