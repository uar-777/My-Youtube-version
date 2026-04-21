from django.contrib.auth.models import User
from django.db import models
from django.core.validators import FileExtensionValidator

# Create your models here.

class Category(models.Model):
    title = models.CharField(max_length=50, verbose_name='Название категории')
    slug = models.SlugField(blank=True, null=True, unique=True, verbose_name='Слаг категории')


    option1 = 'Блюдо'
    option2 = 'Напиток'
    option3 = 'Печенька'
    type_choices = [(option1, 'Блюдо'), (option2, 'Напиток'), (option3, 'Печенька')]
    cat_type = models.CharField(max_length=30, choices=type_choices, default=option1, verbose_name='Тип контента≠')

    class Meta:
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.title

class Product(models.Model):
    title = models.CharField(max_length=150, verbose_name='Позиции')
    description = models.TextField(verbose_name='Описание позиции')
    price = models.TextField('Цена позиции')
    photo = models.ImageField(upload_to='images/', verbose_name='Фото позиции')
    option1 = 'Блюдо'
    option2 = 'Напиток'
    option3 = 'Печенька'
    type_choices = [(option1, 'Блюдо'), (option2, 'Напиток'), (option3, 'Печенька')]
    product_type = models.CharField(max_length=30, choices=type_choices, default=option1, verbose_name='Тип контента≠')
    category = models.ManyToManyField(Category, verbose_name='Категория позиции')
    slug = models.SlugField(blank=True, null=True, unique=True, verbose_name='Слаг продукта')
    views = models.ManyToManyField('ApiVisitor', verbose_name='Просмотры', blank=True)

    class Meta:
        verbose_name = 'Позиция'
        verbose_name_plural = 'Позиции'

    def __str__(self):
        return self.title


class Branches(models.Model):
    title = models.CharField(max_length=150, verbose_name='Название филиала')
    address = models.TextField(verbose_name='Адрес филиала')
    contact_data = models.TextField(verbose_name='Контактные данные ')
    photo = models.ImageField(upload_to='images/', verbose_name='Фото филиала')

    class Meta:
        verbose_name = 'Филиал'
        verbose_name_plural = 'Филиалы'

    def __str__(self):
        return self.title

class News(models.Model):
    title = models.CharField(max_length=150, verbose_name='Новости')
    description = models.TextField(verbose_name='Описание новости')
    slug = models.SlugField(max_length=30, blank=True, null=True, unique=True)
    photo = models.ImageField(upload_to='images/', verbose_name='Фото новости', null=True, blank=True)
    video = models.FileField(upload_to='videos/', null=True, blank=True,
                             validators=[FileExtensionValidator(allowed_extensions=['mp4', 'mov', 'webm', 'avi'])],
                             verbose_name='Видеообзор новости')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано ')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Изменено')
    views = models.ManyToManyField('ApiVisitor', verbose_name='Просмотры',blank=True)

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'

    def __str__(self):
        return self.title

class ApiVisitor(models.Model):
    ip = models.CharField(max_length=30, verbose_name='IP посетителя')
    class Meta:
        verbose_name = 'IP посетителя'
        verbose_name_plural = 'IP посетителей'

    def __str__(self):
        return self.ip

class Comment(models.Model):
    text = models.TextField(max_length=300, verbose_name='Текст комментария')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата добавления')

    def __str__(self):
        return f'Комментарий от {self.author.username}'

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

