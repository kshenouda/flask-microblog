# This file completes the application by defining the Flask
# application instance

# Main application module
from app import app, db
# This statement imports the app variable that is a member of the
# app package

# To tell Flask how to import the application, set the FLASK_APP
# environment variable in the terminal using:
# $ export FLASK_APP=microblog.py
# To run the Flask application, type in terminal:
# $ flask run
# This statement will look for a Flaks application instance in the
# module referenced by FLASK_APP env variable, which is microblog.py

# Following function creates a shell context that adds the database
# instance and models to the shell session:
import sqlalchemy as sa
import sqlalchemy.orm as so
from app.models import User, Post

@app.shell_context_processor
def make_shell_context():
    return {
        'sa': sa,
        'so': so,
        'db': db,
        'User': User,
        'Post': Post
    }