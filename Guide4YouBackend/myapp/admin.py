from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'email',
        'education',
        'career_goal',
        'created_at'
    )
    search_fields = ('full_name', 'email')
