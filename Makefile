all: install run

.PHONY: fastapi
run:
	poetry run fastapi dev --reload --host=0.0.0.0 --port=7000 start_app.py

.PHONY: install
install:
	poetry install
