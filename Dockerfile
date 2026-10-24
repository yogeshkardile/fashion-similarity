FROM python:3.10-slim

# Install system dependencies required for OpenCV / FAISS
RUN apt-get update && apt-get install -y \
    build-essential \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy dependencies and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY artifacts/ ./artifacts/
COPY backend/ ./backend/
COPY app.py .

EXPOSE 7860

# Run Uvicorn directly on port 7860
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "7860"]