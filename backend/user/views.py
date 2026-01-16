from django.shortcuts import render
from .models import User
# Create your views here.
from rest_framework import generics, permissions,response
from .serializers import UserSerializer
from rest_framework.views import APIView


class Userview(generics.ListCreateAPIView):
    permission_classes = [permissions.AllowAny]
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
class me(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self,request):
        try:
            user = User.objects.get(username = request.user.username)
            serializer = UserSerializer(user)
            return response.Response(serializer.data)
        except Exception:
            return response.Response ({"User":"no user"})
        