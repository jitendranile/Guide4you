from django.db import models

class UserProfile(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]
  
    EDUCATION_CHOICES = [
        ('highschool', 'High School'),
        ('bachelor', 'Bachelor Degree'),
        ('master', 'Master Degree'),
        ('phd', 'PhD'),
    ]

    full_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    education = models.CharField(max_length=20, choices=EDUCATION_CHOICES, blank=True, null=True)
    specialization = models.CharField(max_length=100, blank=True)
    graduation_year = models.PositiveIntegerField(blank=True, null=True)

    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    skills = models.TextField(blank=True)
    career_goal = models.CharField(max_length=150, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
