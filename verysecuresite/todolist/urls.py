from django.urls import path

from .views import indexView

app_name = "todolist"
urlpatterns = [
    path("", indexView, name="index"),
]