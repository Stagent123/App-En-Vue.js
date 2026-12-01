from celery import shared_task
from .models import GithubStatus

@shared_task
def process_github_event(event_type, payload):
    data = payload if isinstance(payload, dict) else {}
    repo = data.get("repository")
    sender = data.get("sender")

    repo_name = repo.get("full_name") if isinstance(repo, dict) else "desconocido"
    sender_name = sender.get("login") if isinstance(sender, dict) else "sistema"

    GithubStatus.objects.create(
        Tipos_de_Eventos=event_type or "event",
        Repositorio=repo_name or "desconocido",
        Autor=sender_name or "desconocido",
        Payload=data,
    )