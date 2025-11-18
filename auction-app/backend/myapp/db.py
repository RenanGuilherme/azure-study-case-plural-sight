# db.py

from flask import current_app
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def init_db():
    """Initialize the database."""
    with current_app.app_context():
        db.create_all()

def seed_db():
    """Seed the database with initial data."""
    with current_app.app_context():
        # Here you can add your seed data insertion logic.
        pass


# At the end of your db.py file, you can add the following lines to ensure the database is initialized:
if __name__ == '__main__':
    db.init_app(current_app)
    
    # Run the database initialization command when this script is executed directly
    if __name__ == '__main__':
        init_db()
