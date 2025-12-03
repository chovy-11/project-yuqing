# Flask REST API Framework

A modern, scalable Flask-based REST API framework with a clean architecture and best practices.

## Features

- **Clean Architecture**: Separation of concerns with models, services, and routes
- **RESTful API**: Well-designed API endpoints with versioning
- **Database Integration**: SQLAlchemy ORM with Flask-Migrate for database migrations
- **Environment Configuration**: Dotenv-based configuration for different environments
- **Testing Support**: Unit tests with Flask-Testing
- **Command-Line Tools**: Custom CLI commands for managing the application

## Project Structure

```
├── app/
│   ├── __init__.py          # Application factory
│   ├── config.py            # Configuration settings
│   ├── extensions.py        # Flask extensions
│   ├── models.py            # Database models
│   ├── routes/
│   │   ├── __init__.py
│   │   └── api_v1.py        # API v1 routes
│   └── services/
│       ├── __init__.py
│       └── user_service.py  # User-related business logic
├── migrations/              # Database migrations
├── tests/                   # Unit tests
├── static/                  # Static files
├── templates/               # HTML templates
├── docs/                    # Documentation
├── requirements/            # Dependencies
├── tools/                   # Management scripts
├── .env.example             # Environment variables template
└── README.md                # This file
```

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd <project-directory>
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

```bash
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

4. Install dependencies:

```bash
# For development
pip install -r requirements/dev.txt

# For production
pip install -r requirements/prod.txt
```

5. Configure environment variables:

```bash
cp .env.example .env
# Edit .env file with your configuration
```

## Usage

### Development Server

Run the Flask development server:

```bash
flask run
```

The API will be available at `http://localhost:5000`.

### Database Management

```bash
# Create database tables
python tools/manage.py create_tables

# Drop database tables
python tools/manage.py drop_tables

# Seed database with test data
python tools/manage.py seed_data

# Run database migrations
flask db migrate
flask db upgrade
```

### Testing

Run the test suite:

```bash
# Using the custom CLI command
python tools/manage.py run_tests

# Or using pytest directly
pytest
```

## API Documentation

API documentation is available in the `docs/api.md` file. The main endpoints are:

- `GET /api/v1/healthcheck` - Health check endpoint
- `GET /api/v1/users` - Get all users
- `GET /api/v1/users/<id>` - Get a single user
- `POST /api/v1/users` - Create a new user
- `PUT /api/v1/users/<id>` - Update a user
- `DELETE /api/v1/users/<id>` - Delete a user

## Configuration

The application can be configured using environment variables in the `.env` file:

- `SECRET_KEY`: Secret key for Flask application
- `DATABASE_URL`: Database connection URL
- `FLASK_ENV`: Environment (development, testing, production)
- `FLASK_DEBUG`: Enable/disable debug mode

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit a pull request

## License

MIT License
