from django.urls import path

from .views import IndexView

app_name = 'forum'

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
]