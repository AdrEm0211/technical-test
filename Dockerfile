FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dependencias del sistema (curl para healthcheck)
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && pip install --no-cache-dir pytest

# Código
COPY src ./src
COPY ui ./ui
COPY main.py .

# ENV por defecto 
ENV USER_ID=G987AG \
    API_BASE_URL=https://4advance.co/testapi/get.php \
    DB_PATH=/app/data/app.db \ 
    PYTHONPATH=/app

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s \
    CMD curl -fs http://localhost:8000/records || exit 1
    
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
