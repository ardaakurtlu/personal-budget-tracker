FROM python:3.12-slim

# Güvenlik güncellemesi: CVE-2026-150246 (shadow-utils / passwd) düzeltmesi
RUN apt-get update && apt-get install -y --only-upgrade passwd && rm -rf /var/lib/apt/lists/*

WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]