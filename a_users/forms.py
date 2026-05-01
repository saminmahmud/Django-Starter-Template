from django import forms
from .models import CustomUser

class ChangeAvatarForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['image']