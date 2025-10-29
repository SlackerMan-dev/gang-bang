# Flask Application Scaffold

This project scaffolds a Flask application using the application factory pattern. It provides a modular structure with dedicated packages for API, web, service, and database layers along with environment-aware configuration and sensible defaults.

## Project Structure

```
.
├── app
│   ├── api            # API blueprint and routes
│   ├── config.py      # Environment-specific configuration
│   ├── db             # Database package (SQLAlchemy models)
│   ├── services       # Application services
│   ├── static         # Public static assets
│   ├── templates      # Jinja2 templates
│   ├── web            # Web blueprint and routes
│   ├── extensions.py  # Flask extensions
│   ├── logging_config.py # Logging configuration utilities
│   └── __init__.py    # Application factory
├── manage.py          # Flask CLI entry point
├── requirements.txt   # Project dependencies
├── wsgi.py            # WSGI entry point for production servers
└── .env.example       # Example environment configuration
```

## Getting Started

### Prerequisites

* Python 3.10+
* Virtual environment tool of your choice (optional but recommended)

### Installation

1. **Clone the repository and change into the project directory**

   ```bash
   git clone <repository-url>
   cd <repository>
   ```

2. **Create a virtual environment** (optional but recommended)

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

### Environment Configuration

Copy the example environment file and adjust values as needed:

```bash
cp .env.example .env
```

Environment variables include:

* `FLASK_ENV` — Flask environment (`development`, `testing`, or `production`)
* `SECRET_KEY` — Secret key used for session management
* `DATABASE_URL` — Database connection string (defaults to SQLite)
* `API_KEY` — Optional external API key
* `LOG_LEVEL` — Logging level (e.g., `DEBUG`, `INFO`)

The application automatically loads environment variables from the `.env` file when using the provided entry points.

## Running the Application

### Development Server

Use the Flask CLI wrapper provided in `manage.py`:

```bash
python manage.py run
```

Alternatively, set `FLASK_APP` to `manage.py` and run the default Flask development server:

```bash
export FLASK_APP=manage.py
flask run
```

### WSGI Entry Point

For production deployments, point your WSGI server (e.g., Gunicorn) to `wsgi:app`:

```bash
gunicorn wsgi:app
```

## Database Management

The `manage.py` script offers simple helpers for creating and dropping database tables:

```bash
python manage.py create-db
python manage.py drop-db
```

Flask-Migrate is installed and ready for use when you add database models.

## Logging

Logging is configured via `app/logging_config.py` and utilizes environment variables to customize the logging level and format. Logs are emitted to standard output by default.

---

You're ready to start building features by adding routes, services, and database models inside the provided structure.
