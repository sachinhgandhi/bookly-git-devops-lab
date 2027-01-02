# Bookly - Git & DevOps Lab

docker compose -p bookly-dev exec db psql -U postgres -d bookly_dev -c "\dt"

uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked python -m pytest -q