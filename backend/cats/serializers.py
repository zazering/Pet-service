from rest_framework import serializers

from .models import Cat


class CatSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")

    class Meta:
        model = Cat
        fields = (
            "id",
            "name",
            "age",
            "breed",
            "hairiness",
            "description",
            "owner",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "owner", "created_at", "updated_at")
