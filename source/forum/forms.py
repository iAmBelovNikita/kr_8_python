from django import forms

from accounts.forms import BootstrapMixin
from .models import Topic


class TopicForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['title', 'content']