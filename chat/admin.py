from django.contrib import admin
from .models import ChatMessage

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
  
    list_display = ('user', 'user_query_short', 'timestamp')
    
    
    list_filter = ('user', 'timestamp')
    
 
    search_fields = ('user__username', 'user_query', 'bot_response')
    
   
    readonly_fields = ('timestamp',)


    def user_query_short(self, obj):
        return obj.user_query[:50] + "..." if len(obj.user_query) > 50 else obj.user_query
    user_query_short.short_description = 'User Query'