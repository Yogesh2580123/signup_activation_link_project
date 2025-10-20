from django.contrib.auth.models import AbstractUser
from django.db import models
from django.contrib.auth import get_user_model
from phonenumber_field.modelfields import PhoneNumberField
from django.conf import settings 

class CustomUser(AbstractUser):
    first_name = models.CharField(max_length=50, default="")
    last_name = models.CharField(max_length=50, default="")
    phone_no = PhoneNumberField(region="IN", blank=True, db_index=True)
    date_of_birth = models.DateField(null=True, blank=True, db_index=True)
    address = models.TextField(blank=True)
    email = models.EmailField(blank=True, null=True, db_index=True)

Status_choice = [
    ("activated", "Activated"),
    ("expired", "Expired"),
]

class ActivateLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="activation_logs")
    status = models.CharField(max_length=20, choices=Status_choice)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.status} at {self.timestamp}"