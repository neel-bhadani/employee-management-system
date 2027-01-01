import re
from datetime import date

FIELDS = 'full_name email phone_number department designation joining_date salary employment_status'.split()


def validate(data):
    if not isinstance(data, dict):
        raise ValueError('Expected a JSON object')
    data = data.copy()
    if type(data.get('salary')) in (int, float):
        data['salary'] = str(data['salary'])
    for key in FIELDS:
        value = data.get(key)
        if not isinstance(value, str) or not 1 <= len(value.strip()) <= 150 or '\0' in value:
            raise ValueError(f"Enter {key.replace('_', ' ')} (1–150 characters)")
        data[key] = value.strip()
    if not re.fullmatch(r'[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+', data['email']):
        raise ValueError('Invalid email')
    data['email'] = data['email'].lower()
    if not re.fullmatch(r'\+?[0-9]{7,15}', data['phone_number']):
        raise ValueError('Enter 7–15 digits with an optional leading +')
    if not re.fullmatch(r'[0-9]{1,9}(?:\.[0-9]{1,2})?', data['salary']):
        raise ValueError('Enter a nonnegative salary with up to two decimals')
    if data['employment_status'] not in ('Active', 'Inactive'):
        raise ValueError('Invalid status')
    try:
        assert_date = date.fromisoformat(data['joining_date']).isoformat()
        if assert_date != data['joining_date']:
            raise ValueError
    except ValueError:
        raise ValueError('Use a valid YYYY-MM-DD date') from None
    return [data[k] for k in FIELDS]


def create(db, data):
    columns = ','.join(FIELDS)
    values = ','.join('?' for _ in FIELDS)
    return dict(db.execute(f'INSERT INTO employees ({columns}) VALUES ({values}) RETURNING *',
                           validate(data)).fetchone())


def listing(db):
    return [dict(row) for row in db.execute('SELECT * FROM employees ORDER BY id DESC')]


def details(db, key):
    row = db.execute('SELECT * FROM employees WHERE id=?', (key,)).fetchone()
    if row is None:
        raise LookupError('Employee not found')
    return dict(row)


def update(db, key, data):
    columns = ','.join(k + '=?' for k in FIELDS)
    result = db.execute(f'UPDATE employees SET {columns},updated_at=CURRENT_TIMESTAMP WHERE id=?',
                        validate(data) + [key])
    if not result.rowcount:
        raise LookupError('Employee not found')
    return details(db, key)


def delete(db, key):
    if not db.execute('DELETE FROM employees WHERE id=?', (key,)).rowcount:
        raise LookupError('Employee not found')
    return {'deleted': key}


def export(db):
    import csv
    import io
    output = io.StringIO()
    writer = csv.writer(output)
    keys = ['id', 'employee_code', *FIELDS, 'created_at', 'updated_at']
    writer.writerow(keys)
    for row in listing(db):
        writer.writerow("'" + v if isinstance(v, str) and v.startswith(('=', '+', '-', '@'))
                        else v for v in (row[k] for k in keys))
    return output.getvalue()
