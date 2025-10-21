# Small school dashboard

Small Python web application using Flask with environment variable configuration. Contains backend Python code and optional JavaScript assets. Pretend to be school website with registration+authentication logic and possibility to create posts  containging images on updating dashboard.

## Features

- Flask application factory pattern (`create_app`)
- Environment configuration via `.env`
- WSGI-compatible entrypoint (`run.py`)
- Python package dependencies in `requirements.txt`
- Tests with `pytest`

## Requirements

- Python 3.10+ (or compatible)
- pip
- (Optional) Node.js / npm for frontend assets

Install Python dependencies:

```bash
python -m pip install -r requirements.txt
```

## Environment
Create a .env file in the project root with required variables. Example:
```env
FLASK_ENV=development
SECRET_KEY=replace_with_a_secure_value
DATABASE_URL=sqlite:///data.db
```
The app loads .env automatically in run.py.

## Running
Development (Flask CLI):

```bash
export FLASK_APP=run.py
export FLASK_ENV=development
flask run
```

Production (WSGI server):

```bash
gunicorn run:app
``` 

## Testing
Run tests with pytest:

```bash
pytest
```

## Frontend Assets (Optional)
If using JavaScript assets, install Node.js dependencies:  

```bash
npm install
```
Build assets with:

```bash
npm run build
```
## Project structure
app/ — application package (blueprints, models, config)

run.py — WSGI entrypoint (application = create_app())

requirements.txt — Python dependencies

tests/ — test suite

static/ and templates/ — frontend assets (if present)
  

