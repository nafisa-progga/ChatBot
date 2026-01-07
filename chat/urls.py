from django.urls import path
from .views import SignupView, ChatView, ChatHistoryView

urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup'),
    path('chat/', ChatView.as_view(), name='chat'),
    path('chat-history/', ChatHistoryView.as_view(), name='chat-history'),
]