from django.conf import settings
from django.db import models


class Cat(models.Model):
    class Breed(models.TextChoices):
        PERSIAN = "persian", "Persian"
        SIAMESE = "siamese", "Siamese"
        MAINE_COON = "maine_coon", "Maine Coon"
        BRITISH = "british", "British Shorthair"
        SPHYNX = "sphynx", "Sphynx"
        BENGAL = "bengal", "Bengal"
        RAGDOLL = "ragdoll", "Ragdoll"
        ABYSSINIAN = "abyssinian", "Abyssinian"
        OTHER = "other", "Other"

    class Hairiness(models.TextChoices):
        HAIRLESS = "hairless", "Hairless"
        SHORT = "short", "Short Hair"
        MEDIUM = "medium", "Medium Hair"
        LONG = "long", "Long Hair"

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    breed = models.CharField(
        max_length=20,
        choices=Breed.choices,
        default=Breed.OTHER,
    )
    hairiness = models.CharField(
        max_length=10,
        choices=Hairiness.choices,
        default=Hairiness.SHORT,
    )
    description = models.TextField(blank=True, default="")
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="cats",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.breed})"
