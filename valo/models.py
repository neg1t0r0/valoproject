from django.db import models
from accounts.models import CustomUser

# Create your models here.

class Category(models.Model):

    title = models.CharField(
        verbose_name = 'カテゴリ',
        max_length = 20
    )

    def __str__(self):
        return self.title
    
class CharacterPost(models.Model):

    user = models.ForeignKey(
        CustomUser,
        verbose_name = 'ユーザー',
        on_delete = models.CASCADE
    )

    category = models.ForeignKey(
        Category,
        verbose_name = 'カテゴリ',
        on_delete = models.PROTECT
    )

    title = models.CharField(
        verbose_name = 'タイトル',
        max_length = 200
    )

    comment = models.TextField(
        verbose_name = 'コメント',
    )

    image1 = models.ImageField(
        verbose_name = 'イメージ1',
        upload_to = 'character_photo'
    )

    image2 = models.ImageField(
        verbose_name = 'イメージ2',
        upload_to = 'character_photo',
    )

    posted_at = models.DateTimeField(
        verbose_name = '投稿日時',
        auto_now_add = True
    )

    def __str__(self):
        return self.title
    
class MapPost(models.Model):

    user = models.ForeignKey(
        CustomUser,
        verbose_name = 'ユーザー',
        on_delete = models.CASCADE
    )

    category = models.ForeignKey(
        Category,
        verbose_name = 'カテゴリ',
        on_delete = models.PROTECT
    )

    title = models.CharField(
        verbose_name = 'タイトル',
        max_length = 200
    )

    comment = models.TextField(
        verbose_name = 'コメント',
    )

    image1 = models.ImageField(
        verbose_name = 'イメージ1',
        upload_to = 'map_photo'
    )

    image2 = models.ImageField(
        verbose_name = 'イメージ2',
        upload_to = 'map_photo',
        blank = True,
        null = True
    )

    image3 = models.ImageField(
        verbose_name = 'イメージ3',
        upload_to = 'map_photo',
        blank = True,
        null = True
    )

    posted_at = models.DateTimeField(
        verbose_name = '投稿日時',
        auto_now_add = True
    )

    def __str__(self):
        return self.title