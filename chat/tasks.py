from datetime import datetime, timedelta
from .models import ChatMessage
from django.core.mail import send_mail
from apscheduler.schedulers.background import BackgroundScheduler

def delete_old_chat_history():
    limit = datetime.now() - timedelta(days=30)
    ChatMessage.objects.filter(timestamp__lt=limit).delete()

def send_welcome_email(user_email, username):
    send_mail(
        'Welcome!', f'Hi {username}, thank you for registering.',
        'noreply@chatbot.com', [user_email]
    )

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(delete_old_chat_history, 'interval', days=1)
    scheduler.start()