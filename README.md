# Snake Game

A self-contained browser Snake game.

## Run locally

### Option 1: Python static server (recommended)
```bash
python3 -m http.server 8000
```
Then open <http://127.0.0.1:8000>.

### Option 2: Open file directly
Open `index.html` in your browser.

## Test

Run the smoke test:
```bash
python3 tests/test_smoke.py
```

This test starts a local HTTP server on a random port and verifies:
- the page is served successfully
- key UI text exists (`Snake Game`, `Start / Restart`)
- core game functions exist in the source (`startGame`, `tick`, `setDirection`)
