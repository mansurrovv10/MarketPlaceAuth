from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(16), MaxValueValidator(60)],
                                      null=True, blank=True)
    phone_number = PhoneNumberField(blank=True, null=True)
    STATUS_CHOICES = (
        ("client","client"),
        ("owner","owner"))
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="client")
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username}, {self.status}"

