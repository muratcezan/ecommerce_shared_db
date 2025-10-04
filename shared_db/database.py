from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from .config import DatabaseConfig

db = SQLAlchemy()
migrate = Migrate()

def init_db(app):
    """Flask uygulamasına DB bağlantısını bağlar"""
    DatabaseConfig.init_app(app)
    db.init_app(app)
    migrate.init_app(app, db)
    return db
