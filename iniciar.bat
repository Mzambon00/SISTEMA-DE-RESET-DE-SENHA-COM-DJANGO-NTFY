@echo off
echo Iniciando Django...
python -m venv venv 2>nul
call venv\Scripts\activate
pip install -r requirements.txt -q
python manage.py makemigrations
python manage.py migrate
echo Servidor em http://localhost:8000
python manage.py runserver
