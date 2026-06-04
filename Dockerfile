FROM python:3.11-slim

WORKDIR /app

# Separate dep layer so code changes don't bust the pip cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')"

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8080"]
