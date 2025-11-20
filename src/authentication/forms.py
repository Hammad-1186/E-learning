from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile
from django.contrib.auth.forms import PasswordChangeForm

class CustomUserCreationForm(UserCreationForm):
    user_type = forms.ChoiceField(choices=UserProfile.USER_TYPE_CHOICES)
    profile_image = forms.ImageField(required=False)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2", "user_type", "profile_image")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]

        if commit:
            user.save()

        user_profile, created = UserProfile.objects.get_or_create(user=user)
        user_profile.user_type = self.cleaned_data["user_type"]

        if self.cleaned_data.get("profile_image"):
            user_profile.profile_image = self.cleaned_data["profile_image"]

        user_profile.save()
        return user



class CustomPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(
        label="old Password",
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "current-password", "class": "form-control"}),
    )
    new_password1 = forms.CharField(
        label="New Password",
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password", "class": "form-control"}),
        help_text="Enter your new password.",
    )
    new_password2 = forms.CharField(
        label="Confirm Password",
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password", "class": "form-control"}),
    )

    class Meta:
        model = User
        fields = ["old_password", "new_password1", "new_password2"]