FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .

ENV VULN_MODE=true \
    DB_HOST=mysql \
    DB_USER=svc_app \
    DB_PASS=SvcApp!2026 \
    DB_NAME=storefront

EXPOSE 5000
CMD ["python", "app.py"]
