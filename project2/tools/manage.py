#!/usr/bin/env python3
"""Command-line interface for managing the Flask application."""

import os
import sys
from flask.cli import FlaskGroup
from app import create_app
from app.extensions import db
from app.models import User

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Create the Flask app
app = create_app()

# Create a FlaskGroup for CLI commands
cli = FlaskGroup(app)


@cli.command(help='Create database tables')
def create_tables():
    """Create all database tables."""
    with app.app_context():
        db.create_all()
        print('Database tables created successfully!')


@cli.command(help='Drop database tables')
def drop_tables():
    """Drop all database tables."""
    with app.app_context():
        db.drop_all()
        print('Database tables dropped successfully!')


@cli.command(help='Seed database with test data')
def seed_data():
    """Seed the database with test data."""
    with app.app_context():
        # Create test users
        test_users = [
            User(username='admin', email='admin@example.com'),
            User(username='user1', email='user1@example.com'),
            User(username='user2', email='user2@example.com')
        ]
        
        # Add users to the database
        db.session.bulk_save_objects(test_users)
        db.session.commit()
        
        print('Database seeded with test data successfully!')


@cli.command(help='Run tests')
def run_tests():
    """Run the application tests."""
    import unittest
    tests = unittest.TestLoader().discover('tests')
    result = unittest.TextTestRunner(verbosity=2).run(tests)
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    cli()
