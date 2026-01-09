from django.shortcuts import render, redirect
from django.contrib import messages
from .models import UserProfile
from .forms import RegisterForm
from django.contrib.auth.hashers import make_password, check_password

# -------------------------------
# Home Page
# -------------------------------
def home(request):
    return render(request, 'home.html')


# -------------------------------
# Recommendation / Interest Page
# -------------------------------
def recommendation_page(request):
    return render(request, 'recommendation_page.html')


# -------------------------------
# Features Page
# -------------------------------
def features(request):
    return render(request, 'features.html')


# -------------------------------
# Career Path Page
# -------------------------------
def career_path(request):
    return render(request, 'career_path.html')


# -------------------------------
# Registration Page
# -------------------------------
def register_user(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Save user but encrypt password first
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data['password'])
            user.save()

            messages.success(request, "Registration successful! Please login.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below")
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


# -------------------------------
# Login Page
# -------------------------------
def login_user(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = UserProfile.objects.get(email=email)
            if check_password(password, user.password):
                # Store user ID in session
                request.session['user_id'] = user.id
                return redirect('career_page')  # Go to Career Page
            else:
                messages.error(request, "Incorrect password")
        except UserProfile.DoesNotExist:
            messages.error(request, "User not found")

    return render(request, 'login.html')
