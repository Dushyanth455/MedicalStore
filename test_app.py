import os
import tempfile
import unittest

class SmokeTests(unittest.TestCase):
    def test_auth(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ['MEDISTORE_DB'] = os.path.join(tmp, 'test.db')
            os.environ['MEDISTORE_ADMIN_PASSWORD'] = 'test-only-password-123'
            from app import app
            app.config['TESTING'] = True
            with app.test_client() as client:
                self.assertEqual(client.get('/login').status_code, 200)
                self.assertEqual(client.get('/api/me').status_code, 401)
                self.assertEqual(client.post('/api/login', json={'username':'admin','password':'wrong'}).status_code, 401)
                self.assertEqual(client.post('/api/login', json={'username':'admin','password':'test-only-password-123'}).status_code, 200)
                self.assertNotIn('password', client.get('/api/me').get_json())
                self.assertEqual(client.get('/').status_code, 200)
                self.assertEqual(client.post('/api/logout').status_code, 200)
                self.assertEqual(client.get('/api/me').status_code, 401)

if __name__ == '__main__':
    unittest.main()
