from rest_framework import serializers
from django.contrib.auth.models import User
from .models import ChatMessage

class UserRegistrationSerializer(serializers.ModelSerializer):
    
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
   
        return User.objects.create_user(**validated_data)
    

class ChatHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatMessage
        fields = ['user_query', 'bot_response', 'timestamp']
        read_only_fields = ['timestamp']