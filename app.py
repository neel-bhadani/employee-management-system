import json
import re
import sqlite3
from contextlib import closing
from http import HTTPStatus
from wsgiref.simple_server import make_server

from backend import employees, store


def dispatch(env):
    path, method = env['PATH_INFO'], env['REQUEST_METHOD']
    assets = {'/': ('index.html', 'text/html'), '/style.css': ('style.css', 'text/css'),
              '/query.js': ('query.js', 'text/javascript'), '/ui.js': ('ui.js', 'text/javascript')}
    if path in assets and method == 'GET':
        name, mime = assets[path]
        return 200, (store.ROOT / 'frontend' / name).read_bytes(), mime
    with closing(store.connect()) as db, db:
        if path == '/api/employees.csv' and method == 'GET':
            return 200, employees.export(db).encode(), 'text/csv'
        match = re.fullmatch(r'/api/employees(?:/([0-9]{1,18}))?', path)
        if not match:
            raise LookupError('Unknown endpoint')
        key = int(match[1]) if match[1] else None
        if method in ('POST', 'PUT'):
            if env.get('CONTENT_TYPE', '').split(';')[0] != 'application/json':
                raise ValueError('Expected application/json')
            length = int(env.get('CONTENT_LENGTH') or 0)
            if not 0 < length <= 16384:
                raise ValueError('Expected 1–16384 bytes')
            try:
                data = json.loads(env['wsgi.input'].read(length))
            except (ValueError, RecursionError):
                raise ValueError('Malformed JSON') from None
        if method == 'GET':
            return 200, employees.listing(db) if key is None else employees.details(db, key)
        if key is None and method == 'POST':
            return 201, employees.create(db, data)
        if key is not None and method == 'PUT':
            return 200, employees.update(db, key, data)
        if key is not None and method == 'DELETE':
            return 200, employees.delete(db, key)
        return 405, {'error': 'Unsupported method'}


def application(env, respond):
    try:
        result = dispatch(env)
    except sqlite3.IntegrityError as exc:
        result = (409, {'error': 'Email already registered'}) if 'employees.email' in str(exc) else (
            400, {'error': 'Invalid employee data'})
    except (ValueError, LookupError) as exc:
        result = (404 if isinstance(exc, LookupError) else 400, {'error': str(exc)})
    except (sqlite3.Error, OSError):
        result = 500, {'error': 'Storage unavailable'}
    status, body, *types = result
    mime = types[0] if types else 'application/json'
    headers = [('Content-Type', mime + '; charset=utf-8'), ('Cache-Control', 'no-store')]
    if mime == 'text/csv':
        headers.append(('Content-Disposition', 'attachment; filename="employees.csv"'))
    respond(f'{status} {HTTPStatus(status).phrase}', headers)
    return [body if types else json.dumps(body).encode()]


if __name__ == '__main__':
    store.initialize()
    with make_server('127.0.0.1', 8000, application) as server:
        print('Open http://127.0.0.1:8000', flush=True)
        server.serve_forever()
