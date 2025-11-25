from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
import json
import re
from django.contrib.auth import authenticate
from .models import User

# Regex patterns
phone_regex = re.compile(r'^(\+92[0-9]{10}|03[0-9]{9})$')
password_regex = re.compile(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)')


@csrf_exempt   # ✅ disable CSRF for this endpoint
@require_http_methods(["POST"])
def login_user(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    phone = data.get("phone")
    password = data.get("password")

    # Required fields
    if not all([phone, password]):
        return JsonResponse({"error": "Phone and password are required"}, status=400)

    # Phone validation
    if not phone_regex.match(phone):
        return JsonResponse({"error": "Invalid phone format"}, status=400)

    # Authenticate user
    user = authenticate(request, phone=phone, password=password)

    if user is None:
        return JsonResponse({"error": "Invalid phone or password"}, status=401)

    return JsonResponse({
        "message": "Login successful",
        "user": {
            "id": user.id,
            "name": user.name,
            "phone": user.phone,
        }
    }, status=200)


@csrf_exempt
@require_http_methods(["POST"])
def register_user(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    name = data.get("name")
    phone = data.get("phone")
    password = data.get("password")
    confirm_password = data.get("confirmPassword")

    if not all([name, phone, password, confirm_password]):
        return JsonResponse({"error": "Name, phone, password, and confirmPassword are required"}, status=400)

    if not phone_regex.match(phone):
        return JsonResponse({"error": "Invalid phone format"}, status=400)

    if not password_regex.match(password):
        return JsonResponse({"error": "Password must contain uppercase, lowercase, and number"}, status=400)

    if password != confirm_password:
        return JsonResponse({"error": "Passwords do not match"}, status=400)

    if User.objects.filter(phone=phone).exists():
        return JsonResponse({"error": "Phone number already registered"}, status=400)

    user = User.objects.create_user(name=name, phone=phone, password=password)

    return JsonResponse({
        "message": "Registration successful",
        "user": {
            "id": user.id,
            "name": user.name,
            "phone": user.phone,
        }
    }, status=201)


def home(request):
    return HttpResponse("Ok di report aay")
