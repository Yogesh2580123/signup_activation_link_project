from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings 
from datetime import timedelta
from django.contrib.auth import get_user_model
from django.utils import timezone

@shared_task
def send_activation_email(email, username, link):
    return send_mail(  
        subject="Activate your account",
        message=f"Hi {username}, click here to activate your account: {link}",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
    )

User = get_user_model()

@shared_task
def delete_unverified_user(user_id):
    try:
        user = User.objects.get(pk=user_id)
        if not user.is_active and timezone.now() - user.date_joined > timedelta(minutes=10):
            user.delete()
    except User.DoesNotExist:
        pass    