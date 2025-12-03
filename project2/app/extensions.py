from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt

# Initialize extensions
# These will be initialized with the app in the create_app function

db = SQLAlchemy()
migrate = Migrate()
bcrypt = Bcrypt()
