from django import forms
from .models import VideoContent, Comment, Profile
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, UserChangeForm
from django.contrib.auth.models import User

# Форма для добавления видео на сайт
class VideoForm(forms.ModelForm):
    class Meta:
        model = VideoContent
        fields = ('title', 'content', 'image', 'video', 'category')
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',

            }),

            'content': forms.Textarea(attrs={
                'class': 'form-control',

            }),

            'image': forms.FileInput(attrs={
                'class': 'form-control',
            }),

            'video': forms.FileInput(attrs={
                'class': 'form-control',
            }),

            'category': forms.Select(attrs={
                'class': 'form-select'
            })
        }

# Форма для Авторизации
class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Имя пользователя', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))



# Форма для регистрации
class RegisterForm(UserCreationForm):
    first_name = forms.CharField(label='Ваше имя', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    last_name = forms.CharField(label='Ваша фамилия', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    email = forms.EmailField(label='Почта', widget=forms.EmailInput(attrs={
        'class': 'form-control'
    }))

    username = forms.CharField(label='Имя пользователя', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    password2 = forms.CharField(label='Подтвердите пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'username', 'password1', 'password2')



# Форма для комментария
class CommentForm(forms.ModelForm):
    text = forms.CharField(label=False, widget=forms.Textarea(attrs={
        'class': 'form-control',
        'placeholder': 'Оставить комментарий'
    }))

    class Meta:
        model = Comment
        fields = ('text', )


class EditAccountForm(UserChangeForm):
    first_name = forms.CharField(label='Ваше имя', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    last_name = forms.CharField(label='Ваша фамилия', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    email = forms.EmailField(label='Почта', widget=forms.EmailInput(attrs={
        'class': 'form-control'
    }))

    username = forms.CharField(label='Имя пользователя', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    old_password = forms.CharField(required=False, label='Текущий пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    new_password = forms.CharField(required=False, label='Новый пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    confirm_password = forms.CharField(required=False, label='Подтвердите пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'username',
                  'old_password', 'new_password', 'confirm_password')




class EditProfileForm(forms.ModelForm):
    name = forms.CharField(label='Название профиля', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    nik_name = forms.CharField(label='Никнейм профиля', widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    photo = forms.ImageField(label='Фото профиля', widget=forms.FileInput(attrs={
        'class': 'form-control'
    }))

    class Meta:
        model = Profile
        fields = ('name', 'nik_name', 'photo')






