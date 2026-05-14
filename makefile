format:
	uv run ruff format

lint:
	uv run mypy .

run-chat:
	uv run python -m agent.app

run-agent:
	uv run python -m agent.agent