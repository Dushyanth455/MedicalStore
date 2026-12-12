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
                self.assertEqual(client.post('/api/medicines', json={}, headers={'Origin':'https://example.invalid'}).status_code, 403)
                self.assertEqual(client.post('/api/medicines', json={'name':'Demo','expiry_date':'2099-01-01','qty_bought':-1}).status_code, 400)
                med = client.post('/api/medicines', json={'name':'Demo','expiry_date':'2099-01-01','qty_bought':10,'buy_price':2,'sell_price':5})
                self.assertEqual(med.status_code, 201)
                mid = med.get_json()['id']
                self.assertEqual(client.post('/api/bills', json={'items':[{'medicine_id':mid,'quantity':11}]}).status_code, 400)
                bill = client.post('/api/bills', json={'subtotal':1,'items':[{'medicine_id':mid,'quantity':2,'sell_price':1}]})
                self.assertEqual(bill.status_code, 201)
                self.assertEqual(bill.get_json()['total'], 10)
                bid = bill.get_json()['id']
                self.assertEqual(client.post(f'/api/bills/{bid}/cancel', json={}).status_code, 200)
                self.assertEqual(client.post(f'/api/bills/{bid}/cancel', json={}).status_code, 409)
                self.assertEqual(client.post('/api/users', json={'username':'staff','password':'test-staff-password','role':'pharmacist_staff'}).status_code, 201)
                self.assertEqual(client.post('/api/logout').status_code, 200)
                self.assertEqual(client.post('/api/login', json={'username':'staff','password':'test-staff-password'}).status_code, 200)
                self.assertEqual(client.get('/api/users').status_code, 403)
                self.assertEqual(client.post('/api/medicines', json={}).status_code, 403)
                self.assertEqual(client.post('/api/logout').status_code, 200)
                self.assertEqual(client.get('/api/me').status_code, 401)

if __name__ == '__main__':
    unittest.main()
