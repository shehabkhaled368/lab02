from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('tic/', views.tic, name='tic'),
    path('quiz/', views.quiz, name='quiz'),
    path('snake/', views.snake, name='snake'),
]
