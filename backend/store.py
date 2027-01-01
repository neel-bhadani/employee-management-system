import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / 'employees.sqlite3'


def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    return db


def initialize():
    db = connect()
    try:
        fresh = not db.execute("SELECT 1 FROM sqlite_master WHERE name='employees'").fetchone()
        scripts = ['schema'] + (['seed_data'] if fresh else [])
        sql = ''.join((ROOT / 'database' / (name + '.sql')).read_text() for name in scripts)
        db.executescript('BEGIN;\n' + sql + 'COMMIT;')
    finally:
        db.close()
