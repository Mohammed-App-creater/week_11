import sys
import os
import unittest
import json

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.app import create_app

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.config['TESTING'] = True

    def test_status(self):
        response = self.client.get('/api/status')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['status'], 'ok')

    def test_prices(self):
        response = self.client.get('/api/prices?start_date=2020-01-01&end_date=2020-01-05')
        self.assertEqual(response.status_code, 200)
        data = response.json
        self.assertTrue(isinstance(data, list))
        # Depending on data availability, list might be empty or not
        if len(data) > 0:
            self.assertTrue('price' in data[0])
            self.assertTrue('date' in data[0])

    def test_summary(self):
        response = self.client.get('/api/summary')
        self.assertEqual(response.status_code, 200)
        data = response.json
        self.assertTrue('avg_price' in data)
        self.assertTrue('volatility' in data)

    def test_events(self):
        response = self.client.get('/api/events')
        self.assertEqual(response.status_code, 200)
        data = response.json
        self.assertTrue(isinstance(data, list))
        if len(data) > 0:
            self.assertTrue('event_name' in data[0])

    def test_change_points(self):
        response = self.client.get('/api/change-points')
        self.assertEqual(response.status_code, 200)
        data = response.json
        self.assertTrue(isinstance(data, list))
        self.assertTrue('mean_before' in data[0])

if __name__ == '__main__':
    unittest.main()
