#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
import django.core.management.utils


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'WebGames2026.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


def generate_secret_key():
    private_filename = os.path.join(os.getcwd(), "WebGames2026", "private.py")
    if not os.path.exists(private_filename):
        private_file = open(private_filename, "w")
        private_file.write(f"SECRET_KEY = '{django.core.management.utils.get_random_secret_key()}'\n")
        database_password = input("Input postgres database password: ")
        private_file.write(f"HOME_DESKTOP_LOCAL_DATABASE_PASSWORD = '{database_password}'\n")
        private_file.close()


if __name__ == '__main__':
    generate_secret_key()
    main()
