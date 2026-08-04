from django.urls import path
from . import views

app_name = 'dtl_lab'

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/', views.profile_card, name='profile_card'),
    path('store/', views.store, name='store'),
    path('quiz/', views.quiz, name='quiz'),
]
