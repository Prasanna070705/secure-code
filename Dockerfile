FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update && apt-get install -y --no-install-recommends \
      build-essential bubblewrap clang cppcheck ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt ./requirements.txt
RUN pip install -r requirements.txt
COPY . .

RUN useradd --create-home --uid 10001 appuser \
    && mkdir -p /state /work \
    && chown -R appuser:appuser /app /state /work
USER appuser

EXPOSE 8000 8501
