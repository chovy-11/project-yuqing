#!/usr/bin/env python3
"""
Test script to run the Flask app and catch any errors.
"""

import sys
import traceback
from app import create_app

try:
    # Create the Flask app
    app = create_app()
    
    # Print app configuration
    print(f"App created successfully!")
    print(f"Debug mode: {app.debug}")
    print(f"Template folder: {app.template_folder}")
    
    # Run the app
    print("Starting server...")
    app.run(debug=True, host='0.0.0.0', port=5000)
    
except Exception as e:
    print(f"Error occurred: {str(e)}")
    traceback.print_exc()
    sys.exit(1)
