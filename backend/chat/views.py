from django.db.models import Q
from rest_framework import generics

from .models import Message
from .serializers import MessageSerializer


class MessageListView(generics.ListAPIView):
    serializer_class = MessageSerializer

    def get_queryset(self):
        user = self.request.user
        other_user_id = self.kwargs["user_id"]
        return Message.objects.filter(
            (Q(sender=user) & Q(receiver_id=other_user_id))
            | (Q(sender_id=other_user_id) & Q(receiver=user))
        )
