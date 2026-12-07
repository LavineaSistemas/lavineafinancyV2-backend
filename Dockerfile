FROM python:3.12-slim

# Instala o uv copiando o binário oficial
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Instala as dependências usando o uv.lock
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

# Copia o código da API Django
COPY . .

# Roda o Gunicorn usando o ambiente virtual criado pelo uv
CMD ["uv", "run", "gunicorn", "--bind", "0.0.0.0:8000", "--timeout", "120", "LavineaFinancy.wsgi:application"]