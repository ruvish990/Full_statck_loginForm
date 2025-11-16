from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

# Predefined admins
ADMINS = [
    {"email": "admin1@example.com", "password": "admin123"},
    {"email": "admin2@example.com", "password": "admin123"},
    {"email": "admin3@example.com", "password": "admin123"},
]

@csrf_exempt
def signup(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=email).exists():
            return JsonResponse({'message': 'User already exists'}, status=400)

        User.objects.create_user(username=email, password=password, email=email)
        return JsonResponse({'message': 'User created successfully'})


@csrf_exempt
def user_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Check hardcoded admins
        for admin in ADMINS:
            if admin["email"] == email and admin["password"] == password:
                return JsonResponse({'role': 'admin', 'message': 'Hello Admins'})

        # Check normal users
        user = authenticate(username=email, password=password)
        if user is not None:
            login(request, user)
            return JsonResponse({'role': 'user', 'message': 'Hello Users'})
        else:
            return JsonResponse({'message': 'Invalid credentials'}, status=400)
