from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse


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

    def get_absolute_url(self):
        return reverse('topic_detail', kwargs={'pk': self.pk})

    class Meta:
        db_table = 'topic'
        ordering = ['-created_at']


class Comment(models.Model):
    topic = models.ForeignKey(
        Topic,
        related_name='comments',
        on_delete=models.CASCADE,
    )
    content = models.TextField()
    author = models.ForeignKey(
        get_user_model(),
        related_name='comments',
        on_delete=models.CASCADE,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comment by {self.author.username} on {self.topic.title}'

    def get_absolute_url(self):
        return reverse('topic_detail', kwargs={'pk': self.topic.pk})

    class Meta:
        db_table = 'comment'
        ordering = ['created_at']