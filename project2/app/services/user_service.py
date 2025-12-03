from app.models import User
from app.extensions import db


class UserService:
    """User service for handling user-related business logic."""
    
    @staticmethod
    def _user_to_dict(user):
        """Convert User object to dictionary."""
        return {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'is_admin': user.is_admin,
            'is_active': user.is_active,
            'created_at': user.created_at.isoformat(),
            'updated_at': user.updated_at.isoformat()
        }
    
    def get_all_users(self):
        """Get all users from the database."""
        users = User.query.all()
        # Add to_dict method to each user object for API response
        for user in users:
            user.to_dict = lambda: self._user_to_dict(user)
        return users
    
    def get_user_by_id(self, user_id):
        """Get a single user by ID."""
        user = User.query.get(user_id)
        if user:
            user.to_dict = lambda: self._user_to_dict(user)
        return user
    
    def create_user(self, user_data):
        """Create a new user."""
        # Check if username or email already exists
        if User.query.filter_by(username=user_data['username']).first():
            raise ValueError('Username already exists')
        if User.query.filter_by(email=user_data['email']).first():
            raise ValueError('Email already exists')
        
        # Create new user
        new_user = User(
            username=user_data['username'],
            email=user_data['email'],
            is_admin=user_data.get('is_admin', False),
            is_active=user_data.get('is_active', True)
        )
        
        # Set password if provided
        if 'password' in user_data:
            # In a real application, you would hash the password here
            new_user.password_hash = user_data['password']
        
        # Save to database
        new_user.save()
        new_user.to_dict = lambda: self._user_to_dict(new_user)
        return new_user
    
    def update_user(self, user_id, user_data):
        """Update an existing user."""
        user = User.query.get(user_id)
        if not user:
            return None
        
        # Update fields if provided
        if 'username' in user_data:
            # Check if username already exists
            if User.query.filter_by(username=user_data['username']).first() and user.username != user_data['username']:
                raise ValueError('Username already exists')
            user.username = user_data['username']
        
        if 'email' in user_data:
            # Check if email already exists
            if User.query.filter_by(email=user_data['email']).first() and user.email != user_data['email']:
                raise ValueError('Email already exists')
            user.email = user_data['email']
        
        if 'password' in user_data:
            # In a real application, you would hash the password here
            user.password_hash = user_data['password']
        
        if 'is_admin' in user_data:
            user.is_admin = bool(user_data['is_admin'])
        
        if 'is_active' in user_data:
            user.is_active = bool(user_data['is_active'])
        
        # Save changes
        user.save()
        user.to_dict = lambda: self._user_to_dict(user)
        return user
    
    def delete_user(self, user_id):
        """Delete a user by ID."""
        user = User.query.get(user_id)
        if user:
            user.delete()
            return True
        return False
