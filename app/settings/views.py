from rest_framework.response import Response
from rest_framework.views import APIView


class HelloView(APIView):
    def get(self, request):
        return Response({
            "status": "success",
            "message": "Hello world"
        })


class CalculatorView(APIView):
    def post(self, request):
        first_value = request.data.get("first_value")
        second_value = request.data.get("second_value")
        operator = request.data.get("operator")

        if first_value is None or second_value is None or operator is None:
            return Response({"error": "first_value, second_value and operator are required"}, status=400)

        try:
            first_value = float(first_value)
            second_value = float(second_value)
        except (TypeError, ValueError):
            return Response({"error": "first_value and second_value must be numbers"}, status=400)

        if operator == "+":
            result = first_value + second_value
        elif operator == "-":
            result = first_value - second_value
        elif operator == "*":
            result = first_value * second_value
        elif operator == "/":
            if second_value == 0:
                return Response({"error": "division by zero is not allowed"}, status=400)
            result = first_value / second_value
        else:
            return Response({"error": "unsupported operator"}, status=400)

        return Response({"result": result})


class TemperatureView(APIView):
    def post(self, request):
        data = request.data
        if hasattr(data, "get"):
            temperature = data.get("temperature")
        else:
            temperature = data

        if temperature is None:
            return Response({"error": "temperature is required"}, status=400)

        try:
            temperature = float(temperature)
        except (TypeError, ValueError):
            return Response({"error": "temperature must be a number"}, status=400)

        if -10 <= temperature <= 10:
            status = "low"
        elif 10 < temperature <= 25:
            status = "normal"
        elif 25 < temperature <= 40:
            status = "very_hot"
        else:
            status = "out_of_range"

        return Response({"temperature": temperature, "status": status})
