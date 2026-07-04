from django import forms

from accounts.forms import BootstrapMixin
from .models import Topic, Comment


class TopicForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['title', 'content']


class CommentForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        labels = {'content': 'Your answer'}
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Write your answer...',
            }),
        }