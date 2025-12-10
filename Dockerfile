FROM python:3.12-slim

WORKDIR /app

# Copia todo el proyecto dentro del contenedor
COPY . .

# Ejecuta el programa principal
CMD ["python", "main.py"]
