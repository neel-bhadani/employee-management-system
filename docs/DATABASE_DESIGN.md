# Employee storage

One STRICT SQLite table models the directory. The integer AUTOINCREMENT primary key drives a stored, unique EMP- code with at least three digits. Deletion leaves gaps. The API ignores client-supplied identifiers and timestamps.

All columns are required. Text fields include full_name, email (case-insensitive unique), phone_number (optional plus, 7–15 digits), department, designation, joining_date (ISO calendar date) and employment_status (Active or Inactive). The API trims and limits editable strings to 150 characters, normalizes email and checks dates before binding SQL values. Salary is REAL in USD from zero to 999999999.99 with at most two decimals at input. Floating point is unsuitable for payroll accounting.

created_at and updated_at default to UTC text with second precision. API updates refresh updated_at. Each API request opens a connection, commits on success and rolls back on exceptions. First startup executes schema and fixtures together. See [schema](../database/schema.sql) and [fixtures](../database/seed_data.sql).
