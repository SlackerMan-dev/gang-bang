import logging.config
from typing import Optional

from dotenv import load_dotenv
from flask import Flask

from app.config import get_config
from app.extensions import db, migrate
from app.logging_config import get_logging_config


def create_app(config_name: Optional[str] = None) -> Flask:
    load_dotenv()

    app = Flask(__name__, static_folder='static', template_folder='templates')

    config_class = get_config(config_name)
    app.config.from_object(config_class)
    app.config['ENVIRONMENT'] = getattr(config_class, 'ENVIRONMENT', 'development')

    init_app = getattr(config_class, 'init_app', None)
    if callable(init_app):
        init_app(app)

    configure_logging(app)
    register_extensions(app)
    register_blueprints(app)
    register_error_handlers(app)

    return app


def configure_logging(app: Flask) -> None:
    log_level = app.config.get('LOG_LEVEL', 'INFO')
    logging.config.dictConfig(get_logging_config(log_level))
    app.logger.setLevel(log_level)
    app.logger.info('%s started in %s mode', app.config.get('APP_NAME'), app.config.get('ENVIRONMENT', 'development'))


def register_extensions(app: Flask) -> None:
    db.init_app(app)
    migrate.init_app(app, db)


def register_blueprints(app: Flask) -> None:
    from app.api import api_bp
    from app.web import web_bp

    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(web_bp)


def register_error_handlers(app: Flask) -> None:
    @app.errorhandler(404)
    def not_found(error):
        from flask import jsonify, request, render_template

        if request.path.startswith('/api/'):
            return jsonify({'error': 'Not found'}), 404
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        from flask import jsonify, request, render_template

        app.logger.exception('Unhandled exception')
        if request.path.startswith('/api/'):
            return jsonify({'error': 'Internal server error'}), 500
        return render_template('errors/500.html'), 500
