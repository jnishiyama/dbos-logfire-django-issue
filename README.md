# Info
This is meant to simply reproduce the error `RuntimeError: CurrentThreadExecutor already quit or is broken` that occurs when `logfire.instrument_django` is invoked prior to a fire and forget DBOS workflow

# Setup
- Setup a postgres database and configure settings.DATABASES
- Setup a logfire write api key and configure settings.LOGFIRE_API_KEY
- `uv sync`
- `uv run python manage.py migrate`
- `uv run python manage.py runserver`
- navigate to http://127.0.0.1:8000/polls/callWorkflow/
- Logs should show `CurrentThreadExecutor already quit or is broken` after a second or two.