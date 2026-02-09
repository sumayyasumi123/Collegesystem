from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='list'),
    path('add/', views.student_add, name='add'),
]

