from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from rest_framework import status
from rest_framework.test import APIClient

from .models import Message

CHANNEL_LAYERS_TEST = {
    "default": {
        "BACKEND": "channels.layers.InMemoryChannelLayer",
    }
}


class MessageListViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user1 = User.objects.create_user(
            username="breeder1", password="securepass123"
        )
        self.user2 = User.objects.create_user(
            username="breeder2", password="securepass123"
        )
        self.user3 = User.objects.create_user(
            username="breeder3", password="securepass123"
        )
        self.token1 = self._get_token("breeder1")

        Message.objects.create(sender=self.user1, receiver=self.user2, text="Hello!")
        Message.objects.create(sender=self.user2, receiver=self.user1, text="Hi!")
        Message.objects.create(
            sender=self.user1, receiver=self.user3, text="Wrong chat"
        )

    def _get_token(self, username):
        response = self.client.post(
            "/api/accounts/login/",
            {"username": username, "password": "securepass123"},
        )
        return response.data["token"]

    def test_message_history(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token1}")
        response = self.client.get(f"/api/chat/messages/{self.user2.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 2)

    def test_message_history_excludes_other_chats(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token1}")
        response = self.client.get(f"/api/chat/messages/{self.user2.id}/")
        texts = [m["text"] for m in response.data["results"]]
        self.assertNotIn("Wrong chat", texts)


@override_settings(CHANNEL_LAYERS=CHANNEL_LAYERS_TEST)
class ChatConsumerTest(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(
            username="breeder1", password="securepass123"
        )
        self.user2 = User.objects.create_user(
            username="breeder2", password="securepass123"
        )

    def test_message_saved_to_db(self):
        Message.objects.create(
            sender=self.user1, receiver=self.user2, text="Test message"
        )
        self.assertEqual(Message.objects.count(), 1)
        msg = Message.objects.first()
        self.assertEqual(msg.sender, self.user1)
        self.assertEqual(msg.receiver, self.user2)
        self.assertEqual(msg.text, "Test message")
