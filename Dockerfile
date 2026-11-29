FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN python scripts/generate_data.py && python -m aegis.train
EXPOSE 8000 8501
CMD ["uvicorn", "aegis.api:app", "--host", "0.0.0.0", "--port", "8000"]
