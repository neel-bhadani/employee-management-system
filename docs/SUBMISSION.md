I used OpenAI Codex to develop a local Employee Management System and document its Git workflow. Codex wrote the application, prepared the tests, executed local checks and created the Git commits. The project uses a Python standard-library server, SQLite and a browser interface built with HTML, CSS and JavaScript.

The directory supports employee registration, listing, details, editing and deletion with confirmation. It also provides dashboard counts, recent registrations, combined filters, sorting, pagination and CSV export. The database generates employee codes and enforces email uniqueness. A new database starts with twenty fictional employees across eight departments.

Development took place on separate local feature branches. Descriptive commits and explicit merge commits preserve each stage of development. The GitHub repository was configured as the remote, but network restrictions prevented inspection, cloning and publication. No GitHub pull request, remote merge or independent review has been verified.

Sixteen Python tests passed using temporary databases and direct application requests. Eight JavaScript tests passed for filtering, ordering, pagination and dashboard calculations. A regression test covers fractional salary ordering. The environment blocked local server sockets and Chrome startup, so browser interaction, responsive layouts and execution screenshots remain unverified. A Playwright script is included for those checks.

The application is intended for local demonstrations with fictional data. It lacks authentication and production deployment controls. GitHub publication, pull request verification and visual evidence remain outstanding before final submission.
