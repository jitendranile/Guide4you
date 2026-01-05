from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                       # Home page
    path('features/', views.features, name='features'),      # Features page
    path('login/', views.login_user, name='login'),          # Login page
    path('register/', views.register_user, name='register'), # Registration page
    path('career/', views.career_page, name='career'),  # <-- This is needed
    path('recommendation/', views.recommendation_page, name='recommendation_page'), # Recommendation results
]
