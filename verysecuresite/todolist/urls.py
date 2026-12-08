from django.urls import path

from .views import indexView, registerView, mainView, removeView, loginView

app_name = "todolist"
urlpatterns = [
    path("", indexView, name="index"),
    path("register/", registerView, name="register"),
    path("login/", loginView, name="login"),
    path("main/", mainView, name="main"),
    path("remove/<int:task_id>/", removeView, name="remove")
]