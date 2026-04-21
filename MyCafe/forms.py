from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django import forms
from django.contrib.auth.models import User
from .models import Comment

class LoginUserForm(AuthenticationForm):
    username = forms.CharField(label='Введите логин',widget=forms.TextInput(attrs={
        'class': 'form-control',
    }))
    password = forms.CharField(label='Введите пароль',widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }))

class RegisterUserForm(UserCreationForm):
    username = forms.CharField(label='Введите логин', widget=forms.TextInput(attrs={
        'class': 'form-control',
    }))
    password1 = forms.CharField(label='Введите пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }))
    password2 = forms.CharField(label='Подтвердите пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control',
    }))
    first_name = forms.CharField(label='Введите ваше имя', widget=forms.TextInput(attrs={
        'class': 'form-control',
    }))
    last_name = forms.CharField(label='Введите вашу фамилию', widget=forms.TextInput(attrs={
        'class': 'form-control',
    }))
    email = forms.EmailField(label='Введите вашу почту', widget=forms.EmailInput(attrs={
        'class': 'form-control'
    }))

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email', 'password1', 'password2')

class CommentForm(forms.ModelForm):
    text = forms.CharField(label=False, widget=forms.Textarea(attrs={
        'class': 'form-control',
        'placeholder': 'Оставить отзыв'
    }))
    class Meta:
        model = Comment
        fields = ('text',)
