FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.6.4 /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml README.md /app/
RUN uv pip install --system .

COPY project /app/project
COPY manifest.yaml /app/manifest.yaml

CMD ["uvicorn", "project.acp:acp", "--host", "0.0.0.0", "--port", "8000"]
