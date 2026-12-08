#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
import sqlite3
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent / "todolist"
DB_DUMP = BASE_PATH / "db.sql"
DB_PATH = BASE_PATH / "db.sqlite3"

def create_db():
    DB_PATH.touch()
    with sqlite3.connect(DB_PATH) as conn:
        conn.executescript(DB_DUMP.read_text("utf-8"))        

def main():
    """Run administrative tasks."""
    create_db()
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "verysecuresite.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
