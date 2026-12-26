FROM python:3.12-slim
WORKDIR /app
RUN useradd --uid 10001 --no-create-home app
COPY frontend/server.py frontend/index.html ./
ENV PORT=8080 PYTHONUNBUFFERED=1
USER 10001
EXPOSE 8080
CMD ["python", "server.py"]