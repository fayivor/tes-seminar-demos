FROM python:3.11-slim

WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

EXPOSE 8003
CMD ["gunicorn", "-b", "0.0.0.0:8003", "-w", "1", "--threads", "2", "main:app"]
