from django.db import models
from django.contrib.auth import get_user_model


class Topic(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(
        get_user_model(),
        related_name='topics',
        on_delete=models.CASCADE,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'topic'
        ordering = ['-created_at']