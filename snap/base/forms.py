from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Post


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "password1", "password2")
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'placeholder': 'Username',
            'class': 'form-input text-input'
        })
        self.fields['username'].label = ''
        self.fields['username'].help_text = ''
        
        self.fields['password1'].widget.attrs.update({
            'placeholder': 'Password',
            'class': 'form-input password-input'
        })
        self.fields['password1'].label = ''
        self.fields['password1'].help_text = ''
        
        self.fields['password2'].widget.attrs.update({
            'placeholder': 'Confirm password',
            'class': 'form-input password-input'
        })
        self.fields['password2'].label = ''
        self.fields['password2'].help_text = ''


class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'placeholder': 'Username',
            'class': 'form-input text-input'
        })
        self.fields['username'].label = ''
        
        self.fields['password'].widget.attrs.update({
            'placeholder': 'Password', 
            'class': 'form-input password-input'
        })
        self.fields['password'].label = ''


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["image", "caption"]
        widgets = {
            "caption": forms.Textarea(
                attrs={
                    "rows": 3,
                    "placeholder": "Write a caption...",
                    "class": "caption-textarea",
                }
            ),
            "image": forms.FileInput(
                attrs={
                    "accept": "image/*",
                }
            ),
        }
