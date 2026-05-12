from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient


class RegisterViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = "/api/accounts/register/"

    def test_register_success(self):
        data = {
            "username": "breeder1",
            "email": "breeder1@example.com",
            "password": "securepass123",
        }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn("token", response.data)
        self.assertEqual(response.data["user"]["username"], "breeder1")
        self.assertTrue(User.objects.filter(username="breeder1").exists())

    def test_register_short_password(self):
        data = {
            "username": "breeder2",
            "password": "short",
        }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_register_duplicate_username(self):
        User.objects.create_user(username="breeder1", password="securepass123")
        data = {
            "username": "breeder1",
            "password": "securepass123",
        }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class LoginViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = "/api/accounts/login/"
        self.user = User.objects.create_user(
            username="breeder1", password="securepass123"
        )

    def test_login_success(self):
        data = {"username": "breeder1", "password": "securepass123"}
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)

    def test_login_invalid_credentials(self):
        data = {"username": "breeder1", "password": "wrongpassword"}
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class UserProfileViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = "/api/accounts/me/"
        self.user = User.objects.create_user(
            username="breeder1", password="securepass123"
        )
        login_response = self.client.post(
            "/api/accounts/login/",
            {"username": "breeder1", "password": "securepass123"},
        )
        self.token = login_response.data["token"]

    def test_profile_authenticated(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token}")
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "breeder1")

    def test_profile_unauthenticated(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
