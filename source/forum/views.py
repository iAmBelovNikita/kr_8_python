from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Topic
from .forms import TopicForm


class AuthorRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.get_object().author == self.request.user


class IndexView(ListView):
    model = Topic
    template_name = 'forum/index.html'
    context_object_name = 'topics'
    paginate_by = 10


class TopicDetailView(DetailView):
    model = Topic
    template_name = 'forum/topic_detail.html'
    context_object_name = 'topic'


class TopicCreateView(LoginRequiredMixin, CreateView):
    model = Topic
    form_class = TopicForm
    template_name = 'forum/topic_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class TopicUpdateView(AuthorRequiredMixin, UpdateView):
    model = Topic
    form_class = TopicForm
    template_name = 'forum/topic_form.html'


class TopicDeleteView(AuthorRequiredMixin, DeleteView):
    model = Topic
    template_name = 'forum/topic_confirm_delete.html'
    context_object_name = 'topic'
    success_url = reverse_lazy('index')