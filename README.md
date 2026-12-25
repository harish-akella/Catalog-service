# Catalog-service

Full catalog: a small keyword search over a product list.

## Run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

python -m catalog "running shoes"
```

## Check it

```bash
ruff check .   # style and common mistakes
pytest -q      # tests
```

GitHub Actions runs both on every pull request and on every push to `main`.
