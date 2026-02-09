from django.urls import path
from . import views

urlpatterns = [
    path('', views.teacher_list, name='list'),
    path('add/', views.teacher_add, name='add'),
]
