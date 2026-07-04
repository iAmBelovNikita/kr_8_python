from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.paginator import Paginator
from django.db.models import Count
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Topic, Comment
from .forms import TopicForm, CommentForm

TOPICS_PER_PAGE = 5
COMMENTS_PER_PAGE = 5


def paginate_comments(request, topic):
    paginator = Paginator(topic.comments.all(), COMMENTS_PER_PAGE)
    page_obj = paginator.get_page(request.GET.get('page'))
    counts = {
        row['author']: row['n']
        for row in topic.comments.values('author').annotate(n=Count('id'))
    }
    for comment in page_obj:
        comment.author_topic_count = counts.get(comment.author_id, 0)
    return page_obj


class AuthorOrModeratorMixin(LoginRequiredMixin, UserPassesTestMixin):
    moderator_perm = None

    def test_func(self):
        user = self.request.user
        return self.get_object().author == user or user.has_perm(self.moderator_perm)


class IndexView(ListView):
    model = Topic
    template_name = 'forum/index.html'
    context_object_name = 'topics'
    paginate_by = TOPICS_PER_PAGE


class TopicDetailView(DetailView):
    model = Topic
    template_name = 'forum/topic_detail.html'
    context_object_name = 'topic'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        page_obj = paginate_comments(self.request, self.object)
        context['page_obj'] = page_obj
        context['comments'] = page_obj
        context['is_paginated'] = page_obj.has_other_pages()
        context.setdefault('form', CommentForm())
        return context


class TopicCreateView(LoginRequiredMixin, CreateView):
    model = Topic
    form_class = TopicForm
    template_name = 'forum/topic_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class TopicUpdateView(AuthorOrModeratorMixin, UpdateView):
    model = Topic
    form_class = TopicForm
    template_name = 'forum/topic_form.html'
    moderator_perm = 'forum.change_topic'


class TopicDeleteView(AuthorOrModeratorMixin, DeleteView):
    model = Topic
    template_name = 'forum/topic_confirm_delete.html'
    context_object_name = 'topic'
    success_url = reverse_lazy('index')
    moderator_perm = 'forum.delete_topic'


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
        page_obj = paginate_comments(self.request, self.topic)
        context['topic'] = self.topic
        context['page_obj'] = page_obj
        context['comments'] = page_obj
        context['is_paginated'] = page_obj.has_other_pages()
        return context

    def get_success_url(self):
        paginator = Paginator(self.topic.comments.all(), COMMENTS_PER_PAGE)
        return f'{self.topic.get_absolute_url()}?page={paginator.num_pages}'


class CommentUpdateView(AuthorOrModeratorMixin, UpdateView):
    model = Comment
    form_class = CommentForm
    template_name = 'forum/comment_form.html'
    moderator_perm = 'forum.change_comment'


class CommentDeleteView(AuthorOrModeratorMixin, DeleteView):
    model = Comment
    template_name = 'forum/comment_confirm_delete.html'
    context_object_name = 'comment'
    moderator_perm = 'forum.delete_comment'

    def get_success_url(self):
        return self.object.topic.get_absolute_url()