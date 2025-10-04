# ecommerce_shared_db

Shared SQLAlchemy database and migration layer for Flask microservices.

## Overview

`ecommerce_shared_db` is a reusable library that provides:

- A shared SQLAlchemy database object (`db`)
- Flask-Migrate integration (`migrate`)
- Automatic database configuration via `.env`
- Support for multiple microservices sharing the same database

This library is designed to be used in multiple Flask projects, including admin panels, institution panels, and public web apps, while keeping a single source of truth for models and database connection.

## Features

- Reusable `db` object for SQLAlchemy models
- Migration support with Flask-Migrate
- Environment-based configuration (`.env`)
- MySQL support via PyMySQL
- Works with multiple independent Flask apps sharing the same database

## Installation

Clone the repository and install in editable mode:

```bash
git clone https://github.com/<your-username>/ecommerce_shared_db.git
cd ecommerce_shared_db
pip install -e .
```

## Usage

**1. Create `.env` file in your project**

```bash
DB_USER=myuser
DB_PASSWORD=mypassword
DB_HOST=localhost
DB_PORT=3306
DB_NAME=mydatabase
FLASK_ENV=development
SQLALCHEMY_ECHO=True
```

**2. Initialize in your Flask app**

```python
from flask import Flask
from ecommerce_shared_db import init_db, db
def create_app():
    app = Flask(**name**)
    init_db(app)
    return app
```

**3. Use db in your models**

```python
from ecommerce_shared_db import db
import uuid
from datetime import datetime

class Admin(db.Model):
**tablename** = "admins"

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

**4. Run migrations**

```bash
   flask db init # Run once per project
   flask db migrate -m "initial migration"
   flask db upgrade
```

## Dependencies

- Flask >= 2.3
- Flask-SQLAlchemy >= 3.1
- SQLAlchemy >= 2.0
- Flask-Migrate >= 4.0
- PyMySQL >= 1.1
- python-dotenv >= 1.0

## License

MIT License – See `LICENSE` file for details.
