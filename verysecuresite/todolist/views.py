# import logging

from django.db import connection
from django.shortcuts import redirect, render
# from django.contrib.auth.hashers import make_password, check_password
# from django.core.exceptions import PermissionDenied

# from django_ratelimit.decorators import ratelimit

# logger = logging.getLogger(__name__)


def indexView(request):
    return render(request, "todolist/index.html")


def registerView(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        # if len(password) < 8 or username == password:
        #     return redirect("todolist:register")


        # password_hash = make_password(password)
        with connection.cursor() as cursor:
            cursor.execute(
                """INSERT INTO users (username, password) VALUES (%s, %s)""",
                [username, password],
            )

            # cursor.execute(
            #     """INSERT INTO users (username, password) VALUES (%s, %s)""",
            #     [username, password_hash],
            # )
            return redirect("todolist:login")


    return render(request, "todolist/register.html")

# @ratelimit(key="user_or_ip", rate="10/m")
def loginView(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # encoded_password = get_password_hash(username)
        # if not encoded_password:
        #     return redirect("todolist:login")
        # if check_password(password, encoded_password):
        #     user = get_user2(username)
        #     request.session["user_id"] = user[0]
        #     request.session["username"] = user[1]
        #     return redirect("todolist:main")

        user = get_user(username, password)
        if user is not None:
            request.session["user_id"] = user[0]
            request.session["username"] = user[1]
            return redirect("todolist:main")

        # logger.info("Failed login attempt with username: %s", username)
        return redirect("todolist:login")

    return render(request, "todolist/login.html")


def get_user(username, password):
    sql = f"SELECT rowid, username FROM users WHERE username = '{username}' AND password = '{password}'"
    # sql = "SELECT rowid, username FROM users WHERE username = %s AND password = %s"

    with connection.cursor() as cursor:
        cursor.execute(sql)
        # cursor.execute(sql, [username, password])
        return cursor.fetchone()


def get_password_hash(username):
    """For password hash fix."""
    sql = "SELECT password FROM users WHERE username = %s"
    with connection.cursor() as cursor:
        cursor.execute(sql, [username])
        result = cursor.fetchone()
        return result[0] if result else None


def get_user2(username):
    """For password hash fix."""
    sql = "SELECT rowid, username FROM users WHERE username = %s"
    with connection.cursor() as cursor:
        cursor.execute(sql, [username])
        return cursor.fetchone()


def mainView(request):
    user_id = request.session.get("user_id")
    if request.method == "POST":
        task = request.POST.get("task")
        if task:
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO tasks (user_id, task) VALUES (%s, %s)", [user_id, task]
                )

    tasks = get_tasks(user_id)
    user = request.session.get("username")
    return render(request, "todolist/main.html", {"tasks": tasks, "user": user})


def get_tasks(user_id):
    with connection.cursor() as cursor:
        cursor.execute("SELECT rowid, task FROM tasks WHERE user_id = %s", [user_id])
        return [{"pk": row[0], "task": row[1]} for row in cursor.fetchall()]


def removeView(request, task_id):
    # user_id = request.session.get("user_id")
    # if request.method == "POST":
    if request.method == "GET":
        with connection.cursor() as cursor:
            # result = cursor.execute("SELECT user_id FROM tasks WHERE rowid = %s", [task_id]).fetchone()
            # if user_id != result[0]:
            #     logger.warning("Failed attempt to delete task id: %s", task_id)
            #     raise PermissionDenied()
            # cursor.execute("DELETE FROM tasks WHERE rowid = %s AND user_id = %s", [task_id, user_id])
            cursor.execute("DELETE FROM tasks WHERE rowid = %s", [task_id])
        # logger.info("task id %s successfully deleted", task_id)
    return redirect("todolist:main")
