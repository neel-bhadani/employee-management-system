CREATE TABLE IF NOT EXISTS employees (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 employee_code TEXT GENERATED ALWAYS AS (printf('EMP-%03d', id)) STORED UNIQUE NOT NULL,
 full_name TEXT NOT NULL CHECK(length(trim(full_name))>0),
 email TEXT COLLATE NOCASE NOT NULL UNIQUE CHECK(email LIKE '%_@_%._%'),
 phone_number TEXT NOT NULL CHECK(length(phone_number) BETWEEN 7 AND 16),
 department TEXT NOT NULL CHECK(trim(department)<>''),
 designation TEXT NOT NULL CHECK(trim(designation)<>''),
 joining_date TEXT NOT NULL CHECK(date(joining_date) IS joining_date),
 salary REAL NOT NULL CHECK(salary BETWEEN 0 AND 999999999.99),
 employment_status TEXT NOT NULL CHECK(employment_status IN ('Active','Inactive')),
 created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
 updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
) STRICT;
