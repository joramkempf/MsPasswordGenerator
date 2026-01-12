FROM python:3.15.0a3-alpine

WORKDIR /app
COPY . .
RUN pip install -r requirements.txt


CMD ["python3", "main.py", "--port=5000"]