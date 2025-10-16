from django.contrib.auth.models import User
from django.db import models

# Create your models here.
from django.urls import reverse


class Category(models.Model):
    title = models.CharField(max_length=100, verbose_name='Название категории')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('category', kwargs={'category_id': self.pk})

    class Meta:
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'


class VideoContent(models.Model):
    title = models.CharField(max_length=150, verbose_name='Название видео')
    content = models.TextField(verbose_name='Описание')
    image = models.ImageField(upload_to='images/', null=True, blank=True, verbose_name='Заставка (картинка)')
    video = models.FileField(upload_to='videos/', null=True, blank=True, verbose_name='Видео')
    views = models.ManyToManyField('Ip', related_name="content_views", blank=True, null=True, verbose_name='Ip просмотров')
    created_ad = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    updated_ad = models.DateTimeField(auto_now=True, verbose_name='Дата изменения')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория')
    author = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True, verbose_name='Автор')

    def __str__(self):
        return self.title

    def total_views(self):
        return self.views.count()

    class Meta:
        verbose_name = 'Видео контент'
        verbose_name_plural = 'Видео контенты'
    # Метод умная ссылыка
    def get_absolute_url(self):
        return reverse('content', kwargs={'pk': self.pk})


    def get_image(self):  # Метод для получения изображения
        if self.image:
            try:
                return self.image.url
            except:
                return 'https://static.mtml.ru/images/video_soon.jpg'
        else:
            return 'https://static.mtml.ru/images/video_soon.jpg'


    def get_video(self): # Метод для получения видео
        if self.video:
            try:
                return self.video.url
            except:
                return ''
        else:
            return ''



class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    content = models.ForeignKey(VideoContent, on_delete=models.CASCADE, verbose_name='Контент', related_name='comments')
    text = models.CharField(max_length=1000, verbose_name='Текст комментария')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата комментария')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True,
                               related_name='children')


    def __str__(self):
        return f'Комментарий от {self.user.username} на контент {self.content.title}'

    class Meta:
        verbose_name = 'Комментрий'
        verbose_name_plural = 'Комментрии'


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Имя')
    name = models.CharField(max_length=150, default='User', verbose_name='Имя профиля')
    nik_name = models.CharField(max_length=150, default='@user', verbose_name='Никнейм профиля')
    photo = models.ImageField(upload_to='profiles/', verbose_name='Фото профиля', null=True, blank=True)

    def __str__(self):
        return f'Профиль пользователя: {self.user.username}'

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'

    def get_profile_photo(self):
        if self.photo:
            try:
                return self.photo.url
            except:
                return 'https://cs14.pikabu.ru/avatars/1802/x1802227-1310229306.png'
        else:
            return 'https://cs14.pikabu.ru/avatars/1802/x1802227-1310229306.png'



class Ip(models.Model): # наша таблица где будут айпи адреса
    ip = models.CharField(max_length=100, verbose_name='Ip пользователя')

    def __str__(self):
        return self.ip



















