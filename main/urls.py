from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add_news/', views.add_news, name='add_news'),
    path('thanks/', views.thanks, name='thanks'),
    path('news/<int:pk>', views.detail, name='detail'),
    path('update/<int:pk>', views.update, name='update'),
    path('delete/<int:pk>', views.delete, name='delete'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('exits/', views.exits, name='exits'),
    path('my_news/', views.my_news, name='my_news'),
    path('my_news_like/<int:pk>/', views.my_news_like, name='my_news_like'),
    path('like/<int:pk>/', views.like, name='like'),
    path('comment/<int:pk>/', views.add_comment, name='add_comment'),
    path('comments/<int:pk>/', views.add_comments, name='add_comments'),
    path('like_comment/<int:pk>/', views.like_comment, name='like_comment')
]