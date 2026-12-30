# Dashboard_crypto

## Goal1

Centralize all my crypto dashboard in one app. Verify if all my crypto wallet are accesible

list of wallet to centralise :
| Wallet | api ? | status |
|--------|-------|--------|
| Bitget | ?     | Non    |
| Mexc   | ?     | Non    |
| CoinBase | ?     | Non    |
| Uniswap | ?     | Non    |

## Run

```bash
docker compose up --build
# or, without Docker:
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000. Secrets go in a local `.env` file, which is never committed.

## Test

```bash
pip install -r requirements-dev.txt
pytest
ruff check .
```
