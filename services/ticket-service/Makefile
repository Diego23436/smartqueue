.PHONY: install lint format test run

install:
	pip install -r requirements.txt -r requirements-dev.txt

lint:
	ruff check app tests
	black --check app tests

format:
	ruff check --fix app tests
	black app tests

test:
	pytest --cov=app --cov-report=term-missing --cov-fail-under=80

run:
	flask --app wsgi run --port 5002 --debug
