## WeatherApp2 – Deployment Guide

### Prerequisites
- Set an environment variable `API_KEY` with your OpenWeather API key.

### Run locally (development)
```bash
pip install -r requirements.txt
$env:API_KEY="YOUR_KEY"  # PowerShell (Windows)
python app.py
```
Open `http://127.0.0.1:5000`.

### Production with Gunicorn (no Docker)
```bash
pip install -r requirements.txt
$env:API_KEY="YOUR_KEY"
gunicorn -b 0.0.0.0:8000 app:app --workers=2 --threads=4 --timeout=120
```

### Deploy to a PaaS (Heroku/Render/Fly.io)
- Ensure `Procfile` is present (`web: gunicorn app:app --workers=2 --threads=4 --timeout=120`).
- Set environment variable `API_KEY` in the platform dashboard.
- Deploy the repository; the platform will install `requirements.txt` and run the `web` process.

### Docker
Build the image:
```bash
docker build -t weatherapp2 .
```

Run the container (PowerShell):
```bash
docker run -e API_KEY=$env:API_KEY -p 8000:8000 weatherapp2
```
Then open `http://localhost:8000`.

Notes:
- `app.py` uses Flask debug mode only when run directly; production runs via Gunicorn.
- Do not commit `.env`; set `API_KEY` via platform or `docker run -e`.

