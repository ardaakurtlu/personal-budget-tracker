FROM python:3.12-slim

# Güvenlik güncellemeleri: passwd, openssl, libzstd1, libc6 ve libc-bin
RUN apt-get update && apt-get install -y --only-upgrade passwd openssl libzstd1 libc6 libc-bin && rm -rf /var/lib/apt/lists/*

WORKDIR /code

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# Run as an unprivileged user with a numeric ID, so Kubernetes can verify it.
RUN useradd --system --uid 10001 --no-create-home appuser
USER 10001

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]