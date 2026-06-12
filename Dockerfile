#Dockerfile

#Imagen oficial de Python 3.11

FROM python:3.11-slim

#Variables de entorno
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DJANGO_SETTING_MODULE=config.settings.development

#Directorio de trabajo
WORKDIR /app

#Instalar dependencias del sistema necesarias para PostgreSQL
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

#Copiar archivo de requerimientos
COPY requirements.txt .

#Instalar dependencias de python
RUN pip install --no-cache-dir- -r requirements.txt

#Copiar todo el proyecto
COPY . .

#Crear directorio para archivos estáticos (si lo requiere)
RUN mkdir -p /app/staticfiles

#Exponer el puerto de Django
EXPOSE 8000

#Comando por defecto (puede ser sobre escrito por docker-compose)
CMD ["python","manage.py", "runserver", "0.0.0.0:8000"]