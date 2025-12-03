#!/usr/bin/env python3
"""
Reset users in the database.
"""

import sys
import os
sys.path.append(os.path.abspath('.'))

from app import create_app
from app.models import User
from app.extensions import db

app = create_app()

with app.app_context():
    # Delete all existing users
    User.query.delete()
    db.session.commit()
    print('All users deleted successfully!')
    
    # Create admin user
    admin = User(
        username='admin',
        email='admin@example.com',
        is_admin=True
    )
    admin.set_password('admin123')
    db.session.add(admin)
    
    # Create regular user
    user = User(
        username='user',
        email='user@example.com',
        is_admin=False
    )
    user.set_password('user123')
    db.session.add(user)
    
    db.session.commit()
    print('Users created successfully!')
    print('Admin: username=admin, password=admin123')
    print('User: username=user, password=user123')
