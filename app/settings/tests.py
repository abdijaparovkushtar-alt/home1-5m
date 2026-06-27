from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient


class CalculatorApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_calculator_returns_result_for_valid_operator(self):
        response = self.client.post(
            reverse("calculator"),
            {"first_value": 10, "second_value": 5, "operator": "+"},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["result"], 15)

    def test_calculator_rejects_unsupported_operator(self):
        response = self.client.post(
            reverse("calculator"),
            {"first_value": 10, "second_value": 5, "operator": "%"},
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("unsupported operator", response.json()["error"].lower())


class TemperatureApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_temperature_returns_low_status(self):
        response = self.client.post(
            reverse("temperature"),
            {"temperature": 5},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "low")

    def test_temperature_returns_very_hot_status(self):
        response = self.client.post(
            reverse("temperature"),
            {"temperature": 30},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "very_hot")

    def test_temperature_accepts_raw_numeric_payload(self):
        response = self.client.post(
            reverse("temperature"),
            5,
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "low")
