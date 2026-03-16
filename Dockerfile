FROM python:3.10-slim

WORKDIR /app

# Copy project files
COPY . .

# Install dependencies with uv
RUN pip install uv

# Install project dependencies with uv
RUN uv sync --frozen

# Expose port
EXPOSE 5000

# Run the web application
CMD ["uv", "run", "python", "app.py"]