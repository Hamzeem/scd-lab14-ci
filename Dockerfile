FROM python:3.14-slim-trixie
WORKDIR /app
RUN useradd --create-home --uid 10001 appuser
COPY notifications/ notifications/
COPY main.py .
USER appuser
CMD ["python", "main.py"]
