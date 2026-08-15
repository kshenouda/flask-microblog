import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')

# Flask and some of its extension uses the value of the SECRET_KEY
# as a cryptographic key which is used to generate signatures
# or tokens

# The Flask-WTF extension uses it to protect against attacks called
# Cross-Site Request Forgery or CSRF ("seasurf")