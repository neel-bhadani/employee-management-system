# Installation and recovery

From the extracted project root, verify Python and SQLite with
`python3 -c "import sys,sqlite3; print(sys.version,sqlite3.sqlite_version)"`.
Use Python 3.11 or newer with SQLite 3.37 or newer. requirements.txt is intentionally dependency-free.
Run `python3 app.py` and open http://127.0.0.1:8000 on the same machine.
On Windows substitute `py -3` for python3. If port 8000 is occupied, close the conflicting service if appropriate or change the port in app.py and the browser address.

To initialize without serving, run `python3 -c "from backend.store import initialize; initialize()"`.
Restart to check persistence. For a clean demo, stop the server and move employees.sqlite3 to a private backup location before restarting. Emptying the table alone will not reseed it.

For the optional browser suite on Linux or macOS, run from the root

```sh
python3 -m venv .venv
.venv/bin/python -m pip install playwright
.venv/bin/python -m playwright install chromium
PYTHONPATH=. .venv/bin/python tests/browser.py
```

The script starts its own loopback server and temporary database. It requires sockets and browser subprocesses.
