from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Topic, Comment
from .forms import TopicForm, CommentForm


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

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.setdefault('form', CommentForm())
        return context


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


class CommentCreateView(LoginRequiredMixin, CreateView):
    model = Comment
    form_class = CommentForm
    template_name = 'forum/topic_detail.html'

    def dispatch(self, request, *args, **kwargs):
        self.topic = get_object_or_404(Topic, pk=self.kwargs['pk'])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.topic = self.topic
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['topic'] = self.topic
        return context

    def get_success_url(self):
        return self.topic.get_absolute_url()


class CommentUpdateView(AuthorRequiredMixin, UpdateView):
    model = Comment
    form_class = CommentForm
    template_name = 'forum/comment_form.html'


class CommentDeleteView(AuthorRequiredMixin, DeleteView):
    model = Comment
    template_name = 'forum/comment_confirm_delete.html'
    context_object_name = 'comment'

    def get_success_url(self):
        return self.object.topic.get_absolute_url()