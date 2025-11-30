from django.urls import path
from . import views


urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('video_feed/', views.VideoFeedView.as_view(), name='video_feed'),
]

