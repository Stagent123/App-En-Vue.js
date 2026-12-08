

import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from rest_framework.permissions import AllowAny
from .tasks import process_github_event  # Tu tarea asíncrona
from .serializer import GitHubEventSerializer
from .models import GithubStatus
from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets, status
from rest_framework.response import Response
from .utils import VerificarFirma

class GitHubEventViewSet(viewsets.ModelViewSet):
    queryset = GithubStatus.objects.all().order_by('-Creado')
    serializer_class = GitHubEventSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        data = request.data if isinstance(request.data, dict) else {}
        repo = data.get('repository')
        sender = data.get('sender')

        mapped_data = {
            'Tipos_de_Eventos': request.headers.get('X-Github-Event') or data.get('action') or 'event',
            'Repositorio': repo.get('full_name') if isinstance(repo, dict) else 'desconocido',
            'Autor': sender.get('login') if isinstance(sender, dict) else 'desconocido',
            'Payload': data,
        }

        serializer = self.get_serializer(data=mapped_data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def filter_queryset(self, queryset):
        return super().filter_queryset(queryset)
    
