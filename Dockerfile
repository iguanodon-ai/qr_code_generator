FROM python:3.10-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy project files
COPY . .

# Install dependencies with uv
RUN pip install --no-cache-dir uv

# Install project dependencies with uv
RUN uv sync --frozen

# Expose port
EXPOSE 5000

# Run the web application with a production WSGI server
CMD ["uv", "run", "gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--threads", "4", "--timeout", "120", "app:app"]