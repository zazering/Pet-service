import datetime

import jwt
from django.conf import settings
from django.contrib.auth.models import User
from rest_framework import authentication, exceptions


class JWTAuthentication(authentication.BaseAuthentication):
    keyword = "Bearer"

    def authenticate(self, request):
        auth_header = authentication.get_authorization_header(request).split()
        if not auth_header or auth_header[0].lower() != self.keyword.lower().encode():
            return None
        if len(auth_header) != 2:
            raise exceptions.AuthenticationFailed("Invalid token header.")
        try:
            token = auth_header[1].decode("utf-8")
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=["HS256"],
            )
        except jwt.ExpiredSignatureError:
            raise exceptions.AuthenticationFailed("Token has expired.")
        except jwt.InvalidTokenError:
            raise exceptions.AuthenticationFailed("Invalid token.")
        try:
            user = User.objects.get(pk=payload["user_id"])
        except User.DoesNotExist:
            raise exceptions.AuthenticationFailed("User not found.")
        return (user, token)

    @staticmethod
    def generate_token(user):
        payload = {
            "user_id": user.pk,
            "username": user.username,
            "exp": datetime.datetime.now(tz=datetime.timezone.utc)
            + datetime.timedelta(hours=settings.JWT_EXPIRATION_HOURS),
            "iat": datetime.datetime.now(tz=datetime.timezone.utc),
        }
        return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm="HS256")
