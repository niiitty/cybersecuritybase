from django.contrib.auth.views import LoginView
from django.urls import path

from .views import indexView, registerView, mainView

app_name = "todolist"
urlpatterns = [
    path("", indexView, name="index"),
    path("register/", registerView, name="register"),
    path("login/", LoginView.as_view(template_name="todolist/login.html"), name="login"),
    path("main/", mainView, name="main"),
]