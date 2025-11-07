# Car Management System

A production-ready Flask application implementing full CRUD operations for Cars and Manufacturers tables in SQLite.

## Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python run.py
   ```

3. Open your browser to `http://localhost:5000`

## Routes

### Cars
- `GET /cars/` - List all cars (with search)
- `GET /cars/create` - Show create form
- `POST /cars/create` - Create new car
- `GET /cars/<id>` - View car details
- `GET /cars/<id>/edit` - Show edit form
- `POST /cars/<id>/edit` - Update car
- `GET /cars/<id>/delete` - Show delete confirmation
- `POST /cars/<id>/delete` - Delete car

### Manufacturers
- `GET /manufacturers/` - List all manufacturers
- `GET /manufacturers/create` - Show create form
- `POST /manufacturers/create` - Create new manufacturer
- `GET /manufacturers/<id>` - View manufacturer details
- `GET /manufacturers/<id>/edit` - Show edit form
- `POST /manufacturers/<id>/edit` - Update manufacturer
- `GET /manufacturers/<id>/delete` - Show delete confirmation
- `POST /manufacturers/<id>/delete` - Delete manufacturer

## Search

On the Cars list page, use the search box to filter by make or model. The search is case-insensitive and matches partial strings.

## Testing

Run tests with:
```bash
pytest tests/
```

## Features

- Parameterized SQL queries (SQL injection protection)
- Client-side and server-side validation
- Delete confirmation pages
- Flash messages for user feedback
- Security headers
- Error handling with friendly messages

