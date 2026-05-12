from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient


class CatViewSetTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(
            username="breeder1", password="securepass123"
        )
        self.user2 = User.objects.create_user(
            username="breeder2", password="securepass123"
        )
        self.token1 = self._get_token("breeder1")
        self.token2 = self._get_token("breeder2")
        self.url = "/api/cats/"

    def _get_token(self, username):
        response = self.client.post(
            "/api/accounts/login/",
            {"username": username, "password": "securepass123"},
        )
        return response.data["token"]

    def _auth(self, token):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    def test_create_cat(self):
        self._auth(self.token1)
        data = {
            "name": "Whiskers",
            "age": 3,
            "breed": "persian",
            "hairiness": "long",
        }
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "Whiskers")
        self.assertEqual(response.data["owner"], "breeder1")

    def test_list_own_cats_only(self):
        self._auth(self.token1)
        self.client.post(
            self.url,
            {"name": "Cat1", "age": 1, "breed": "siamese", "hairiness": "short"},
        )
        self._auth(self.token2)
        self.client.post(
            self.url,
            {"name": "Cat2", "age": 2, "breed": "bengal", "hairiness": "short"},
        )
        self._auth(self.token1)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 1)
        self.assertEqual(response.data["results"][0]["name"], "Cat1")

    def test_update_own_cat(self):
        self._auth(self.token1)
        create_resp = self.client.post(
            self.url,
            {"name": "OldName", "age": 1, "breed": "other", "hairiness": "short"},
        )
        cat_id = create_resp.data["id"]
        response = self.client.patch(
            f"{self.url}{cat_id}/", {"name": "NewName"}
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "NewName")

    def test_cannot_access_other_users_cat(self):
        self._auth(self.token1)
        create_resp = self.client.post(
            self.url,
            {"name": "MyCat", "age": 1, "breed": "other", "hairiness": "short"},
        )
        cat_id = create_resp.data["id"]
        self._auth(self.token2)
        response = self.client.get(f"{self.url}{cat_id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_own_cat(self):
        self._auth(self.token1)
        create_resp = self.client.post(
            self.url,
            {"name": "ToDelete", "age": 1, "breed": "other", "hairiness": "short"},
        )
        cat_id = create_resp.data["id"]
        response = self.client.delete(f"{self.url}{cat_id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_unauthenticated_access(self):
        self.client.credentials()
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
