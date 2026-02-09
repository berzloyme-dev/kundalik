from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import path

from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),

    path("", IndexView.as_view(), name="home"),
    path("tasks/<int:task_id>/update/", TaskUpdateView.as_view(), name="update"),
    path('edit-task/<int:pk>/', edit_task, name='edit_task'),
    path('delete-task/<int:pk>/', delete_task, name='delete_task'),
    path('register/',RegisterView.as_view(), name="register"),
    path('login/', LoginView.as_view(), name="login"),
    path('logout/', logauth_view, name="logout"),

]
