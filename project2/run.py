#!/usr/bin/env python3
"""
Run the Flask development server.
"""

import os
import sys
import logging
from app import create_app

# Configure logging
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Create the Flask app
logger.info("Creating Flask app...")
try:
    app = create_app()
    logger.info("Flask app created successfully!")
    logger.info(f"Debug mode: {app.debug}")
    logger.info(f"Template folder: {app.template_folder}")
    logger.info(f"Blueprints registered: {app.blueprints.keys()}")
except Exception as e:
    logger.error(f"Error creating app: {e}")
    sys.exit(1)

if __name__ == '__main__':
    # Run the app in debug mode
    logger.info("Starting Flask development server...")
    try:
        app.run(debug=True, host='127.0.0.1', port=8080)
    except Exception as e:
        logger.error(f"Error running server: {e}")
        sys.exit(1)