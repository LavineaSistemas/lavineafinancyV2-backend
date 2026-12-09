FROM python:3.12-slim

# uv (mesma família de versão usada no pyproject)
COPY --from=ghcr.io/astral-sh/uv:0.13 /uv /uvx /bin/

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1

WORKDIR /app

# 1) Dependências primeiro (aproveita o cache do Docker)
#    --no-install-project: o Django não é um pacote instalável, só instalamos as libs
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

# 2) Código da aplicação
COPY . .
ENV PATH="/app/.venv/bin:$PATH"

# Coleta os estáticos do admin (não acessa o banco)
RUN SECRET_KEY=build-only python manage.py collectstatic --noinput

EXPOSE 8000
# Sem migrate automático: as migrations são aplicadas manualmente
CMD ["gunicorn", "LavineaFinancy.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--access-logfile", "-"]
