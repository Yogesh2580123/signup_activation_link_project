from django.contrib import admin
from .forms import SignupForm
from .models import CustomUser
from django.contrib.auth.admin import UserAdmin
from .models import ActivateLog

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = [
        'username', 'email', 'first_name', 'last_name',
        'phone_no', 'date_of_birth', 'is_staff', 'is_active'
    ]
    list_filter = ['is_staff', 'is_active', 'groups']
    search_fields = ['username', 'email', 'first_name', 'last_name', 'phone_no', "date_of_birth"]
    ordering = ['username']
admin.site.register(CustomUser, CustomUserAdmin)



@admin.register(ActivateLog)
class ActivationLogAdmin(admin.ModelAdmin):
    list_display = ("user", "status", "timestamp")
    list_filter = ("status", "timestamp")
    search_fields = ("user__username", "user__email")
