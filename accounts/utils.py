import secrets
import requests
from django.conf import settings
from .models import PasswordReset

def generate_token():
    return secrets.token_urlsafe(32)

def send_ntfy_notification(email, token):
    reset_link = f'http://localhost:8000/reset/{token}/'
    message = f'RESET DE SENHA\n\nLink: {reset_link}\nVálido por 24 horas.\n\nSe não foi você, ignore.'
    
    headers = {'Title': 'Reset de Senha', 'Priority': 'high', 'Tags': 'key'}
    topic = settings.NTFY_TOPIC
    ntfy_url = f'{settings.NTFY_URL}/{topic}'
    
    try:
        response = requests.post(ntfy_url, data=message.encode('utf-8'), headers=headers)
        return response.status_code == 200
    except:
        return False

def create_password_reset(user):
    token = generate_token()
    PasswordReset.objects.filter(user=user, used=False).delete()
    PasswordReset.objects.create(user=user, token=token)
    return token

def verify_reset_token(token):
    try:
        return PasswordReset.objects.get(token=token, used=False)
    except PasswordReset.DoesNotExist:
        return None
