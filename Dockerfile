# ---- build frontend ----
FROM node:20-alpine AS web
WORKDIR /app/web
COPY web/package.json web/package-lock.json* ./
RUN npm install
COPY web/ ./
RUN npm run build

# ---- runtime ----
FROM python:3.12-slim AS runtime
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# install API extras
COPY pyproject.toml setup.py ./
COPY reviewgate/ ./reviewgate/
RUN pip install -e ".[full]"

COPY --from=web /app/web/dist ./web/dist
COPY config.example.yaml ./config.example.yaml

EXPOSE 8000
ENTRYPOINT ["reviewgate"]
CMD ["serve", "--host", "0.0.0.0", "--port", "8000"]
