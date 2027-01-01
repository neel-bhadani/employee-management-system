import csv
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import app


class Directory(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.enterContext(patch.object(app.store, 'DB', Path(temp.name) / 'test.db'))
        app.store.initialize()
        self.data = dict(self.call('/1'), email='new@example.org')

    def call(self, path='', method='GET', data=None, expected=200):
        body = data if isinstance(data, bytes) else json.dumps(data).encode()
        env = {'REQUEST_METHOD': method, 'PATH_INFO': '/api/employees' + path,
               'CONTENT_TYPE': 'application/json', 'CONTENT_LENGTH': str(len(body)),
               'wsgi.input': io.BytesIO(body)}
        status = []
        raw = b''.join(app.application(env, lambda s, h: status.append(int(s[:3]))))
        self.assertEqual(status[0], expected, raw)
        return raw.decode() if path == '.csv' else json.loads(raw)

    def test_lifecycle(self):
        created = self.call("", "POST", self.data, 201)
        path = "/" + str(created["id"])
        self.assertEqual(self.call(path), created)
        self.call(path, "PUT", dict(self.data, full_name="Casey Smith"))
        app.store.initialize()
        self.assertEqual(self.call()[0]["full_name"], "Casey Smith")
        self.call(path, "DELETE")
        app.store.initialize()
        self.call(path, expected=404)
        self.assertEqual(len(self.call()), 20)

    def test_registration(self):
        self.assertEqual(self.call('', 'POST', self.data, 201)['employee_code'], 'EMP-021')

    def test_listing(self):
        self.assertEqual([r['id'] for r in self.call()], list(range(20, 0, -1)))

    def test_details(self):
        self.assertEqual(self.call('/1')['full_name'], 'Asha Patel')

    def test_update(self):
        self.call('/1', 'PUT', self.data)
        self.assertEqual(self.call('/1')['email'], self.data['email'])

    def test_delete(self):
        self.call('/1', 'DELETE')
        self.call('/1', expected=404)

    def test_duplicate(self):
        for path, method in [('', 'POST'), ('/2', 'PUT')]:
            self.call(path, method, dict(self.data, email='ASHA.PATEL@example.com'), 409)

    def invalid(self, **values):
        for method, path in [('POST', ''), ('PUT', '/1')]:
            self.assertIn('error', self.call(path, method, dict(self.data, **values), 400))

    def test_email(self):
        self.invalid(email='bad@')

    def test_required(self):
        for field in app.employees.FIELDS:
            self.invalid(**{field: ' '})

    def test_salary(self):
        for amount in [-1, 'NaN', '1.001', True]:
            self.invalid(salary=amount)

    def test_phone(self):
        self.invalid(phone_number='555-abc')

    def test_date_and_status(self):
        self.invalid(joining_date='2023-02-29')
        self.invalid(employment_status='Unknown')

    def test_persistence(self):
        self.call('', 'POST', self.data, 201)
        app.store.initialize()
        self.assertEqual(self.call('/21')['email'], self.data['email'])

    def test_missing(self):
        for method in ('GET', 'PUT', 'DELETE'):
            self.call('/99', method, self.data, 404)

    def test_csv(self):
        self.call('/1', 'PUT', dict(self.data, full_name='=1+2'))
        rows = list(csv.DictReader(io.StringIO(self.call('.csv'))))
        self.assertEqual(len(rows), 20)
        self.assertEqual(rows[-1]['full_name'], "'=1+2")

    def test_errors(self):
        self.call('', 'POST', b'{', 400)
        self.call('', 'DELETE', expected=405)
        self.call('/bad', expected=404)

    def test_assets(self):
        for path in ('/', '/ui.js', '/query.js', '/style.css'):
            code, content, mime = app.dispatch(dict(PATH_INFO=path, REQUEST_METHOD='GET'))
            self.assertEqual(code, 200)
            self.assertTrue(content)
