from django import forms 
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import CustomUser
from django.core.validators import RegexValidator
from phonenumber_field.formfields import PhoneNumberField
User = get_user_model()

class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        
class ExtraInfoForm(forms.ModelForm):

    first_name = forms.CharField(
        max_length=30, 
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'First Name'})
    )
    last_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'Last Name'})
    )
    phone_no = PhoneNumberField(
        region="IN",
        widget=forms.TextInput(attrs={'placeholder': 'Enter your phone number'})
    )
    date_of_birth = forms.DateField(
        required=True,
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    address = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'placeholder': 'Your address', 'rows': 3})
    )

    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'phone_no', 'date_of_birth', 'address']
