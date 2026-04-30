# api_lessons

API testing practice with Python `requests` against the public JSONPlaceholder
API. Companion repo to `selenium_lessons` and `playwright_lessons`.

## What's covered
- `requests.get/post` against a real REST API
- Status code assertions (200, 201, 404)
- Response shape validation (keys, types)
- Query parameters and JSON request bodies
- Negative tests (error paths)
- Plain-script style (`api_basics.py`) and pytest style (`api_basics_pytest.py`)

## Setup

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

## Run

```cmd
python api_basics.py
pytest api_basics_pytest.py -v
```
