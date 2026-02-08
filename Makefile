.PHONY: run test

run:
	python3 -m http.server 8000

test:
	python3 tests/test_smoke.py
