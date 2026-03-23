FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY frontend ./frontend

EXPOSE 8501
CMD ["streamlit", "run", "frontend/main.py", "--server.address=0.0.0.0", "--server.port= 8501"]
