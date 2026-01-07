from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import ChatMessage
from .serializers import ChatHistorySerializer, UserRegistrationSerializer
from .rag_logic import get_rag_response

class SignupView(APIView):
    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User created successfully"}, status=201)
        return Response(serializer.errors, status=400)

class ChatView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        query = request.data.get('query') or request.data.get('message')

        if not query:
            return Response({"error": "Please provide a 'query' in the request body."}, status=400)

        try:
            response_text = get_rag_response(query)

            ChatMessage.objects.create(
                user=request.user, 
                user_query=query, 
                bot_response=response_text
            )
            
            return Response({"bot_response": response_text})
            
        except Exception as e:
         
            return Response({"error": str(e)}, status=500)
    
class ChatHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        history = ChatMessage.objects.filter(user=request.user).order_by('-timestamp')
        serializer = ChatHistorySerializer(history, many=True)
        
        return Response(serializer.data)