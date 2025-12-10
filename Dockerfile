FROM python:3.13-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

ENV UV_PROJECT_ENVIRONMENT=/usr/local
ENV PYTHONPATH=/app

# Set working directory
WORKDIR /app

# Copy project definition
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen --no-dev --no-install-project

# Copy application code
COPY . .

# Set permissions for entrypoint
RUN chmod +x app/entrypoint.sh

# Run application
CMD ["./app/entrypoint.sh"]
