#!/usr/bin/env python
import os

from flask.cli import FlaskGroup
from dotenv import load_dotenv

load_dotenv()

from app import create_app
from app.extensions import db

app = create_app(os.environ.get('FLASK_ENV', 'development'))
cli = FlaskGroup(create_app=lambda _: app)


@cli.command('create-db')
def create_db():
    with app.app_context():
        db.create_all()
        print('Database tables created.')


@cli.command('drop-db')
def drop_db():
    with app.app_context():
        db.drop_all()
        print('Database tables dropped.')


if __name__ == '__main__':
    cli()
