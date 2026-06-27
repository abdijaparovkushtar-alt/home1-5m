from django.urls import path

from app.settings.views import CalculatorView, HelloView, TemperatureView

urlpatterns = [
    path("hello/", HelloView.as_view(), name="hello"),
    path("calculator/", CalculatorView.as_view(), name="calculator"),
    path("temperature/", TemperatureView.as_view(), name="temperature"),
]

