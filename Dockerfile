FROM node:24-bookworm-slim AS frontend
WORKDIR /build
COPY web/package.json web/package-lock.json ./
RUN --mount=type=secret,id=move_ca \
    if [ -f /run/secrets/move_ca ]; then export NODE_EXTRA_CA_CERTS=/run/secrets/move_ca; fi; \
    npm ci
COPY web/ ./
RUN npm run build

FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 MOVE_DATA_DIR=/app/data MOVE_MODE=DEMO
WORKDIR /app
COPY requirements.lock .
RUN --mount=type=secret,id=move_ca \
    if [ -f /run/secrets/move_ca ]; then export PIP_CERT=/run/secrets/move_ca; fi; \
    python -m pip install --no-cache-dir --require-hashes --only-binary=:all: -r requirements.lock \
    && useradd --system --uid 10001 --home-dir /app move \
    && install -d -o move -g move /app/data
COPY --chown=move:move move ./move
COPY --from=frontend /build/dist ./web/dist
COPY --chmod=755 scripts/container-start.sh /usr/local/bin/move-start
USER move
EXPOSE 8765
ENTRYPOINT ["/bin/sh", "/usr/local/bin/move-start"]
