from flask import Flask
from flask_sqlalchemy import SQLAlchemy

def configure_db(app):
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
    db = SQLAlchemy(app)

