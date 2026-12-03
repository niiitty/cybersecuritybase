from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from .models import Task


def indexView(request):
    return render(request, "todolist/index.html")


class RegistrationForm(UserCreationForm):
    email = forms.EmailField()

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data.get("email")
        if commit:
            user.save()
        return user


def registerView(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("todolist:login")
    else:
        form = RegistrationForm()

    return render(request, "todolist/register.html", {"form": form})


def mainView(request):
    if request.method == "POST":
        Task.objects.create(user=request.user, task=request.POST.get("task"))
    
    tasks = Task.objects.filter(user=request.user)
    return render(request, "todolist/main.html", {"tasks": tasks})


def removeView(request, task_id):
    if request.method == "POST":
        task = Task.objects.get(pk=task_id)
        task.delete()
    return redirect("todolist:main")