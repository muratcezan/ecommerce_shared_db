"""Setup module for the ecommerce_shared_db package.

This module provides the configuration for packaging the shared_db library,
which contains a shared SQLAlchemy database and migration layer for Flask
microservices. It includes automatic support for MySQL via PyMySQL and
.env configuration via python-dotenv.
"""

import os
from setuptools import setup, find_packages


def read_long_description():
    """Reads the README.md file if it exists, otherwise returns an empty string.

    Returns:
        str: The content of README.md or empty string.
    """
    readme_path = os.path.join(os.path.dirname(__file__), "README.md")
    if os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""


setup(
    name="shared_db",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "Flask>=2.3.0",            # Flask web framework
        "Flask-SQLAlchemy>=3.1.1", # SQLAlchemy integration with Flask
        "SQLAlchemy>=2.0.20",      # ORM core library
        "Flask-Migrate>=4.0.5",    # Database migration (Alembic wrapper)
        "PyMySQL>=1.1.0",           # MySQL driver
        "python-dotenv>=1.0.1",    # Load environment variables from .env
    ],
    python_requires=">=3.9",
    author="Murat CEZAN",
    author_email="muratcezan@gmail.com",
    description="Shared SQLAlchemy database and migration layer for Flask microservices.",
    long_description=read_long_description(),
    long_description_content_type="text/markdown",
    license="MIT",
    url="https://github.com/muratcezan",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Framework :: Flask",
        "Operating System :: OS Independent",
        "License :: OSI Approved :: MIT License",
    ],
)
