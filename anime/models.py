from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

CATEGORY = [('action','アクション、バトル'),('SF','SF'),('fantasy','ファンタジー'),('daily','日常'),('romance','恋愛,ラブコメ'),('comedy','コメディ、ギャグ'),('horror','ホラー'),('sports','スポーツ'),('music','音楽'),('jobs','仕事'),('other','その他')]

class Anime(models.Model):
    title = models.CharField(max_length=200)
    title_en = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=100,choices=CATEGORY)
    category_key = models.CharField(max_length=200)
    text = models.TextField(blank=True)
    image = models.ImageField(
        upload_to="anime_images/",
        null=True,
        blank=True
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.title


class Review(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True
    )
    anime = models.ForeignKey(
        'Anime',
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    rating = models.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'anime')

    def __str__(self):
        return f'{self.user} - {self.anime} ({self.rating})'