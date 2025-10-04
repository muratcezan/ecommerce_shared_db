import os
from dotenv import load_dotenv

# .env dosyasını otomatik yükle
load_dotenv()

class DatabaseConfig:
    """Ortak veritabanı yapılandırması"""

    # Environment değişkenlerinden al
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "3306")
    DB_NAME = os.getenv("DB_NAME", "shared_db")

    # SQLAlchemy URI oluştur
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = os.getenv("SQLALCHEMY_ECHO", "False").lower() == "true"

    @staticmethod
    def init_app(app):
        """Flask uygulamasına config uygula"""
        app.config["SQLALCHEMY_DATABASE_URI"] = DatabaseConfig.SQLALCHEMY_DATABASE_URI
        app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = DatabaseConfig.SQLALCHEMY_TRACK_MODIFICATIONS
        app.config["SQLALCHEMY_ECHO"] = DatabaseConfig.SQLALCHEMY_ECHO
