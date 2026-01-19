# ---------- Builder stage ----------
FROM python:3.10-slim AS builder

WORKDIR /app

# System deps (minimal)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy only dependency files first (for caching)
COPY requirements.lock .

# Install dependencies into a virtual location
RUN pip install --no-cache-dir --prefix=/install -r requirements.lock


# ---------- Runtime stage ----------
FROM python:3.10-slim

WORKDIR /app

# Copy installed dependencies from builder
COPY --from=builder /install /usr/local

# Copy application code
COPY app ./app

# Expose port
EXPOSE 8000

# Environment variables
ENV PYTHONUNBUFFERED=1

# Start FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
