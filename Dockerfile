FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8000

WORKDIR /app

COPY requirements.txt ./
RUN pip install -r requirements.txt

COPY app.py weather.py ./
COPY templates ./templates

EXPOSE 8000

CMD ["gunicorn", "-b", "0.0.0.0:${PORT}", "app:app", "--workers=2", "--threads=4", "--timeout=120"]

