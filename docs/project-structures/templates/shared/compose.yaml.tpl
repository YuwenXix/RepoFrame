services:
  api:
    build: ./backend
  web:
    build: ./frontend
    depends_on:
      - api
    ports:
      - "127.0.0.1:${WEB_PORT:-8080}:80"
    healthcheck:
      test: ["CMD-SHELL", "wget -qO- http://127.0.0.1/api/health | grep -q 'ok'"]
      interval: 5s
      timeout: 3s
      retries: 12
      start_period: 15s
