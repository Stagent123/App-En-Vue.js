from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from .filter import UsuarioFilter
from rest_framework import viewsets
from Usuarios.models import Usuario
from Usuarios.serializers import UsuarioSerializer
from django.shortcuts import render
from django.contrib.auth import authenticate,login,logout
from rest_framework.views import APIView
from rest_framework import status
from Usuarios.permissions import permissions, isGerente
from rest_framework.response import Response
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset= Usuario.objects.all()
    serializer_class = UsuarioSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = UsuarioFilter
    permission_classes = [permissions.IsAuthenticated, isGerente]

@method_decorator(csrf_exempt, name='dispatch')
class LoginView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self,request):
        username = request.data.get('email')
        password = request.data.get('password')

        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return Response({"message": 'Login Successful'}, status=status.HTTP_200_OK)
        return Response({"error": "Invalid credencials"}, status=status.HTTP_400_BAD_REQUEST)

class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self,request):
        logout(request)
        return Response({"message" : "Logged out successfully"}, status=status.HTTP_200_OK)

class CurrentUserView(APIView):
  permission_classes = [permissions.IsAuthenticated]

  def get(self, request):
    serializer = UsuarioSerializer(request.user)
    return Response(serializer.data, status=status.HTTP_200_OK)