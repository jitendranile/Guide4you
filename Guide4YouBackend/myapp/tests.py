from django.test import TestCase, Client
from django.urls import reverse
from .models import UserProfile
from django.contrib.auth.hashers import make_password

class UserProfileTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = UserProfile.objects.create(
            full_name="Test User",
            age=25,
            gender="male",
            education="bachelor",
            specialization="Computer Science",
            graduation_year=2025,
            email="testuser@example.com",
            password=make_password("testpassword"),
            skills="Python, Django",
            career_goal="Software Developer"
        )

    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')

    def test_login_page(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'login.html')

    def test_register_page(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'register.html')

    def test_login_user_correct_password(self):
        response = self.client.post(reverse('login'), {
            'email': 'testuser@example.com',
            'password': 'testpassword'
        })
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('home'))

    def test_login_user_wrong_password(self):
        response = self.client.post(reverse('login'), {
            'email': 'testuser@example.com',
            'password': 'wrongpassword'
        }, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Invalid password!")

    def test_register_user(self):
        response = self.client.post(reverse('register'), {
            'full_name': 'New User',
            'age': 22,
            'gender': 'female',
            'education': 'master',
            'specialization': 'IT',
            'graduation_year': 2026,
            'email': 'newuser@example.com',
            'password': 'newpassword',
            'skills': 'Java, SQL',
            'career_goal': 'Data Analyst'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(UserProfile.objects.filter(email='newuser@example.com').exists())
