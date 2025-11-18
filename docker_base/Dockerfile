# Docker de base pour tous les pipelines
FROM python:3.11-slim

WORKDIR /app

# Copier le code core et adapters
COPY ../core ./core
COPY ../adapters ./adapters

# Installer les dépendances partagées
COPY shared_requirements.txt ./shared_requirements.txt
RUN pip install --no-cache-dir -r shared_requirements.txt

# Définir le répertoire de travail pour les sources
WORKDIR /app/sources
