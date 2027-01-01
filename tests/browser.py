"""Optional real-browser checks on an isolated database. Run from project root."""
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from wsgiref.simple_server import make_server

from playwright.sync_api import sync_playwright, expect
import app


def exercise(page, url):
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
    page.on('response', lambda r: errors.append(r.url) if r.status >= 400 else None)
    loc = page.locator
    click = lambda selector: loc(selector).click()
    output = Path('docs/screenshots/application')
    output.mkdir(parents=True, exist_ok=True)

    def shot(name):
        page.screenshot(path=output / (name + '.png'), full_page=True)

    page.goto(url)
    total = loc('article strong').first
    expect(total).to_have_text('20')
    for width, height in [(390,844), (768,1024), (1366,768), (1600,1000)]:
        page.set_viewport_size(dict(width=width, height=height))
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        if width == 390:
            shot('08-mobile-responsive')
    shot('01-dashboard')
    click('#next')
    expect(loc('#pages')).to_contain_text('Page 2')
    click('#prev')
    click('#add')
    click('#save')
    assert loc('input:invalid').count()
    for name, value in dict(full_name='Test Person', email='test@example.org',
                            phone_number='1234567890', department='Design', designation='Lead',
                            joining_date='2024-01-01', salary='50000').items():
        loc(f'[name="{name}"]').fill(value)
    shot('02-employee-registration')
    click('#save')
    expect(total).to_have_text('21')
    page.reload()
    expect(total).to_have_text('21')
    shot('03-employee-listing')
    click('tbody tr:first-child button:text("View")')
    expect(loc('#content')).to_contain_text('Test Person')
    shot('04-employee-details')
    click('#close')
    click('tbody tr:first-child button:text("Edit")')
    loc('[name=full_name]').fill('Test Updated')
    shot('05-employee-update')
    click('#save')
    expect(loc('tbody')).to_contain_text('Test Updated')
    loc('#search').fill('Updated')
    loc('#department').select_option('Design')
    loc('#status').select_option('Active')
    expect(loc('tbody tr')).to_have_count(1)
    shot('07-search-filter')
    click('tbody button:text("Delete")')
    expect(loc('#content')).to_contain_text('Test Updated')
    shot('06-employee-delete')
    click('#cancel')
    expect(total).to_have_text('21')
    click('tbody button:text("Delete")')
    click('#remove')
    expect(total).to_have_text('20')
    expect(loc('#empty')).to_be_visible()
    click('#clear')
    click('#direction')
    click('#recent button:first-child')
    click('#close')
    with page.expect_download():
        click('a')
    assert not errors, errors


with TemporaryDirectory() as tmp, sync_playwright() as pw:
    app.store.DB = Path(tmp) / 'browser.db'
    app.store.initialize()
    with make_server('127.0.0.1', 0, app.application) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            browser = pw.chromium.launch()
            exercise(browser.new_page(), f'http://127.0.0.1:{server.server_port}')
            browser.close()
        finally:
            server.shutdown()
