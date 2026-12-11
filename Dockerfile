# Image de l'application web iplus1 (service « web » de compose.yaml).
FROM python:3.13-slim

# Pas de fichiers .pyc ; journaux affichés tout de suite dans le terminal.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# On copie requirements.txt seul d'abord : tant qu'il ne change pas, Docker
# réutilise la couche déjà construite et ne réinstalle pas les dépendances.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Puis le reste du code.
COPY . .

EXPOSE 8000

# Serveur de développement de Django. Un vrai serveur (gunicorn) viendra
# avec le déploiement en ligne.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
