from django.db import models
from django.contrib.auth import get_user_model


class Profile(models.Model):
    user = models.OneToOneField(
        get_user_model(),
        related_name='profile',
        on_delete=models.CASCADE,
    )
    avatar = models.ImageField(
        upload_to='user_pics',
    )

    def __str__(self):
        return f'Profile - {self.user.username}'

    class Meta:
        db_table = 'profile'