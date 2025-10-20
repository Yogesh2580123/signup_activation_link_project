from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth import get_user_model
from .forms import SignupForm, ExtraInfoForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib.sites.shortcuts import get_current_site
from django.utils import timezone
from datetime import timedelta
from .models import CustomUser
from django.contrib.auth.decorators import login_required
from .task import send_activation_email, delete_unverified_user
from django.views.decorators.cache import cache_page
from django.core.cache import cache
from .models import ActivateLog
User = get_user_model()

def signup_form(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.save()
            user.save()
            delete_unverified_user.apply_async((user.id,), countdown=120)

            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)
            link = f"http://{get_current_site(request).domain}/app/activate/{uid}/{token}/"

            # Send email via Celery + Redis
            send_activation_email.delay(user.email, user.username, link)

            return render(request, "app/signup.html", {
                "form": form,
                "email": user.email,
                "username": user.username,
                "timeout": 120,
                "already": False,
                "show_timer": True
            })
    else:
        form = SignupForm()
    return render(request, "app/signup.html", {"form": form})

def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except:
        user = None

    if user and default_token_generator.check_token(user, token):
        # Expiry check 10 min
        if not cache.get(f"activation_{user.id}"):
            ActivateLog.objects.create(user=user, status="expired")
            user.delete()
            return render(request, "registration/activation_invalid.html", {"user": user})

        user.is_active = True
        cache.delete(f"activation_{user.id}")   
        user.save()
        CustomUser.objects.filter(pk=user.pk).update(
            first_name="",
            last_name="",
            phone_no="",
            date_of_birth=None,
            address=""
        )
        login(request, user)
        return redirect('extra_info')  
    else:
        return render(request, "registration/activation_invalid.html", {"user": user})



@login_required
def extra_info(request):
    user = request.user
    if request.method == "POST":
        form = ExtraInfoForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('login') 
    else:
        form = ExtraInfoForm(instance=user)

    return render(request, "app/extra_info.html", {"form": form})

@cache_page(60 * 5) 
def home(request):
    return HttpResponse("this is home page")

def login_form(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return HttpResponse("user login successfully...")
    else:
        form = AuthenticationForm()
    return render(request, "app/login.html", {"form":form})

def logout_request(request):
    logout(request)
    return redirect("login")

