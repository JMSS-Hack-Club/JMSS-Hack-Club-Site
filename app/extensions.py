from flask_sqlalchemy import SQLAlchemy
from authlib.integrations.flask_client import OAuth, OAuthError


db = SQLAlchemy()

oauth = OAuth()
