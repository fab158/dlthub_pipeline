# Utilise l'image de base
FROM dlthub_core_adapters:latest

WORKDIR /app

# Copier le YAML de config et le main.py
COPY source_config.yaml ./source_config.yaml
COPY ../../main.py ./main.py

# CMD pour lancer le pipeline avec le YAML
CMD ["python", "main.py", "--config", "source_config.yaml"]
