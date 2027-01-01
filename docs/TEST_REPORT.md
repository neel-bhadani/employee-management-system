# Verification report

Ubuntu, Python 3.14 and Node 26. Commands are in README. Python uses a temporary DB per case and invokes WSGI directly. JavaScript runs without DOM. Each row records the tested expectation and observed assertion result.

|Case|Expected|Actual|Status|
|---|---|---|---|
|Registration|201 generated code|EMP-021, 201|Pass|
|Listing|20 newest first|IDs 20 through 1|Pass|
|Details|First seeded name|Asha Patel|Pass|
|Update|Email persists|new@example.org on read|Pass|
|Deletion|Record disappears|404 on read|Pass|
|Duplicate|Reject case variant|409 create and edit|Pass|
|Email|Reject bad@|400|Pass|
|Required|Reject blank editable fields|400 for each|Pass|
|Salary|Reject negative, NaN, extra decimals and boolean|400 each|Pass|
|Phone|Reject letters|400|Pass|
|Date and status|Reject invalid leap date and unknown status|400 each|Pass|
|Persistence|Survive reinitialization|ID 21 retained|Pass|
|Missing ID|404|404 GET, PUT, DELETE|Pass|
|CSV|20 rows and guarded formula|20 and apostrophe prefix|Pass|
|API errors|Malformed, unsupported, unknown|400, 405, 404|Pass|
|Assets|Four nonempty responses|Four 200 responses|Pass|
|Search|Case insensitive matches|IDs 0,2|Pass|
|Department|Sales only|IDs 1,2|Pass|
|Status|Active only|IDs 0,1|Pass|
|Combined filters|One match|ID 2|Pass|
|Sorting|Descending salary|IDs 2,0,1|Pass|
|Pagination|Last partial page|One last record|Pass|
|Dashboard|3 total, 2 active, 1 inactive, 2 departments|All four matched|Pass|
|Decimal ordering|10.11 before 10.2|10.11 first|Pass|
|Live startup|Listen on localhost|Socket creation denied|Blocked|
|Browser, controls, console and four layouts|Clean interactive run|Playwright unavailable and Chrome failed socket setup|Pending|
|Remote clone and PR|Accessible merged code|DNS failed|Blocked|

Code review identified a risk of treating fractional salaries as strings. Numeric comparison replaced string sorting for numbers and the added regression passed. No browser result is inferred from syntax checks.
