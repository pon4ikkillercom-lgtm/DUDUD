FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV FLASK_APP=run.py
ENV FLASK_ENV=production

WORKDIR /app

# Системные зависимости
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc sqlite3 bash \
    && rm -rf /var/lib/apt/lists/*

# Установка зависимостей
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir \
    Flask==2.3.3 \
    Flask-SQLAlchemy==3.1.1 \
    Flask-Login==0.6.3 \
    Flask-WTF==1.2.1 \
    SQLAlchemy==2.0.36 \
    Werkzeug==2.3.7 \
    gunicorn==21.2.0

COPY . .

# Создаем папку для БД и даем права
RUN mkdir -p /app/instance && chmod 777 /app/instance

EXPOSE 5000

# НЕ инициализируем БД здесь — делаем это при старте контейнера
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "run:app"]
