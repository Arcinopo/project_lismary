from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('<slug:course_slug>/', views.course_intro, name='course_intro'),
    path('<slug:course_slug>/lesson/<int:lesson_number>/', views.lesson_detail, name='lesson_detail'),
]