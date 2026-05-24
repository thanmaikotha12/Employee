#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employee.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
'''
 terminal 
 (.venv) anvitha@Cherrys-MacBook-Air employee % pip install django
Collecting django
  Using cached django-6.0.5-py3-none-any.whl.metadata (3.9 kB)
Collecting asgiref>=3.9.1 (from django)
  Using cached asgiref-3.11.1-py3-none-any.whl.metadata (9.3 kB)
Collecting sqlparse>=0.5.0 (from django)
  Using cached sqlparse-0.5.5-py3-none-any.whl.metadata (4.7 kB)
Using cached django-6.0.5-py3-none-any.whl (8.4 MB)
Using cached asgiref-3.11.1-py3-none-any.whl (24 kB)
Using cached sqlparse-0.5.5-py3-none-any.whl (46 kB)
Installing collected packages: sqlparse, asgiref, django
Successfully installed asgiref-3.11.1 django-6.0.5 sqlparse-0.5.5

[notice] A new release of pip is available: 26.0.1 -> 26.1.1
[notice] To update, run: pip install --upgrade pip
(.venv) anvitha@Cherrys-MacBook-Air employee % pip freeze
asgiref==3.11.1
Django==6.0.5
sqlparse==0.5.5
(.venv) anvitha@Cherrys-MacBook-Air employee % django-admin startproject employee
(.venv) anvitha@Cherrys-MacBook-Air employee % cd employee/
(.venv) anvitha@Cherrys-MacBook-Air employee % python manage.py runserver
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).

You have 18 unapplied migration(s). Your project may not work properly until you apply the migrations for app(s): admin, auth, contenttypes, sessions.                 
Run 'python manage.py migrate' to apply them.
May 23, 2026 - 03:21:51
Django version 6.0.5, using settings 'employee.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.0/howto/deployment/                                                                
Not Found: /apple-touch-icon.png
[23/May/2026 03:22:02] "GET /apple-touch-icon.png HTTP/1.1" 404 2237
Not Found: /apple-touch-icon-precomposed.png
[23/May/2026 03:22:02] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 2273
[23/May/2026 03:22:02] "GET / HTTP/1.1" 200 12068
Not Found: /favicon.ico
[23/May/2026 03:22:02] "GET /favicon.ico HTTP/1.1" 404 2210
[23/May/2026 03:22:02] "GET / HTTP/1.1" 200 12068
Not Found: /apple-touch-icon-precomposed.png
[23/May/2026 03:22:02] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 2273
Not Found: /apple-touch-icon.png
[23/May/2026 03:22:02] "GET /apple-touch-icon.png HTTP/1.1" 404 2237
Not Found: /favicon.ico
[23/May/2026 03:22:02] "GET /favicon.ico HTTP/1.1" 404 2210
^C%                                                                                                                                                                    (.venv) anvitha@Cherrys-MacBook-Air employee % python manage.py startapp emp_app

(.venv) anvitha@Cherrys-MacBook-Air employee % python manage.py runserver       
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).

You have 18 unapplied migration(s). Your project may not work properly until you apply the migrations for app(s): admin, auth, contenttypes, sessions.                 
Run 'python manage.py migrate' to apply them.
May 23, 2026 - 03:37:01
Django version 6.0.5, using settings 'employee.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.0/howto/deployment/                                                                
Not Found: /
[23/May/2026 03:37:03] "GET / HTTP/1.1" 404 2400
Not Found: /
[23/May/2026 03:37:09] "GET / HTTP/1.1" 404 2400
[23/May/2026 03:37:11] "GET /employee HTTP/1.1" 200 15
 '''