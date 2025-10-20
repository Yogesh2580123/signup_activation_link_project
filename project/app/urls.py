from .views import signup_form, login_form, activate, home, extra_info
from django.urls import path
from django.contrib.auth.views import PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView

urlpatterns = [
    path("signup/", signup_form, name="signup"),
    path("login/", login_form, name="login"),
    path("activate/<uidb64>/<token>/", activate, name="activate"),
    path("home/", home, name="home"),
    path('extra-info/', extra_info, name='extra_info'),

    # forget password views 
    path("password_reset/", PasswordResetView.as_view(template_name="registration/password_reset.html"), name="password_reset"),
    path("password_reset/done/", PasswordResetDoneView.as_view(template_name="registration/password_reset_done.html"), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", PasswordResetConfirmView.as_view(template_name="registration/password_reset_confirm.html"), name="password_reset_confirm"),
    path("reset/done/", PasswordResetCompleteView.as_view(template_name="registration/password_reset_complete.html"), name="password_reset_complete"),
]