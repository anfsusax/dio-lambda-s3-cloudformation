FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml requirements.txt ./
COPY src/ ./src/
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir --no-deps .

COPY artifacts/model.joblib ./artifacts/model.joblib

EXPOSE 8000

CMD ["uvicorn", "ice_cream_ml.api:app", "--host", "0.0.0.0", "--port", "8000"]
