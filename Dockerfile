FROM python:3.11-slim
WORKDIR /app
COPY app/ ./app/
RUN useradd --system --uid 10001 calculator
USER 10001
ENTRYPOINT ["python", "-m", "app.cli"]
CMD ["add", "2", "3"]
