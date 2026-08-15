# This script creates the application object as an instance of
# class Flask, imported from the flask package

# The variable __name__ passed to the Flask class as a Python 
# predefined variable, which is set to teh name of the module
# in which it is used

# Flask application instance
from flask import Flask 
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
login = LoginManager(app)
login.login_view = 'login'

from app import routes, models
# Putting the routes import at the bottom avoids circular imports, a
# common problem with Flask applications

# The routes module needs to import the app variable defined here,
# so putting the import at the bottom avoids the error that results
# from the mutual references between this file and routes.py 