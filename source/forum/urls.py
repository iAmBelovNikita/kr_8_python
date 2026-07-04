from django.urls import path

from .views import IndexView, TopicDetailView, TopicCreateView

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('topics/create/', TopicCreateView.as_view(), name='topic_create'),
    path('topics/<int:pk>/', TopicDetailView.as_view(), name='topic_detail'),
]