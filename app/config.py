import os
from datetime import timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


class BaseConfig:
    ENVIRONMENT = 'base'

    SECRET_KEY = os.environ.get('SECRET_KEY', 'change-this-secret')

    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    LOG_FORMAT = '%(asctime)s | %(levelname)s | %(name)s | %(message)s'

    APP_NAME = os.environ.get('APP_NAME', 'Flask Application')

    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', f'sqlite:///{BASE_DIR / "app.db"}')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    API_KEY = os.environ.get('API_KEY', '')

    SESSION_COOKIE_SECURE = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = timedelta(days=7)

    @staticmethod
    def init_app(app):
        return app


class DevelopmentConfig(BaseConfig):
    ENVIRONMENT = 'development'
    DEBUG = True


class TestingConfig(BaseConfig):
    ENVIRONMENT = 'testing'
    TESTING = True
    SQLALCHEMY_DATABASE_URI = os.environ.get('TEST_DATABASE_URL', 'sqlite:///:memory:')


class ProductionConfig(BaseConfig):
    ENVIRONMENT = 'production'
    SESSION_COOKIE_SECURE = True

    @staticmethod
    def init_app(app):
        required = ['SECRET_KEY', 'DATABASE_URL']
        missing = [key for key in required if not os.environ.get(key)]
        if missing:
            raise RuntimeError(f'Missing required environment variables: {", ".join(missing)}')
        return app


CONFIG_MAP = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
}


def get_config(name=None):
    selected = (name or os.environ.get('FLASK_ENV') or os.environ.get('APP_ENV') or 'development').lower()
    return CONFIG_MAP.get(selected, DevelopmentConfig)
