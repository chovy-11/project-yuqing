import unittest
from app import create_app
from app.config import TestingConfig


class HealthCheckTestCase(unittest.TestCase):
    """Test case for the health check endpoint."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.app = create_app(config_class=TestingConfig)
        self.client = self.app.test_client()
        
    def test_healthcheck_status(self):
        """Test that healthcheck endpoint returns 200 OK."""
        response = self.client.get('/api/v1/healthcheck')
        self.assertEqual(response.status_code, 200)
        
    def test_healthcheck_response(self):
        """Test that healthcheck returns the correct JSON response."""
        response = self.client.get('/api/v1/healthcheck')
        data = response.get_json()
        
        self.assertEqual(data['status'], 'ok')
        self.assertEqual(data['message'], 'API is running successfully')


if __name__ == '__main__':
    unittest.main()
