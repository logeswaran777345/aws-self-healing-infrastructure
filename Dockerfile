
FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir psutil

COPY scripts/ ./scripts/
COPY dashboard/ ./dashboard/

RUN mkdir -p screenshots

EXPOSE 8000

CMD ["python", "scripts/server.py"]
