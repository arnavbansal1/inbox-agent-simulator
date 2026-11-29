import sys, json
from playwright.sync_api import sync_playwright
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1440, 'height': 1000})
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + __import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'dist', 'index.html'))); pg.wait_for_timeout(500)
    pg.click('#demoBtn')
    for i in range(4):
        pg.wait_for_timeout(300); print('short', i + 1, pg.inner_text('#ovT'), '=>', pg.evaluate("() => { const s = window.__hp.state(); return s.LAST ? s.LAST.rec.disposition + ' | ' + s.LAST.src.kind + ' | ' + JSON.stringify(s.LAST.rec.recipients_in_body.internal) : '-' }")); pg.click('#ovN')
    pg.click('#tourBtn')
    for i in range(10):
        pg.wait_for_timeout(350)
        t = pg.inner_text('#ovT'); pill = pg.evaluate("() => { const s = window.__hp.state(); return s.LAST ? s.LAST.rec.disposition + ' | ' + JSON.stringify(s.LAST.rec.recipients_in_body) + ' | ' + (s.LAST.rec.draft ? s.LAST.rec.draft.body.slice(0, 110) : '') : '-' }")
        print(i + 1, t, '=>', pill)
        if i in (1, 4, 5, 7, 8, 9): pg.screenshot(path=f'/tmp/step{i+1}.png', full_page=True)
        pg.click('#ovN')
    # rules tab: approve candidate 1, then candidate 2 (must be refused), then roll back
    pg.evaluate("window.__hp.showTab('ru')"); btns = pg.locator('#tab-ru button.primary'); btns.nth(0).click(); pg.wait_for_timeout(200)
    print('after approve:', pg.inner_text('#cfgBadge'), '|', pg.locator('#tab-ru h3').first.inner_text())
    pg.locator('#tab-ru button.primary').nth(1).click(); pg.wait_for_timeout(200)
    print('refusal shown:', pg.locator('#tab-ru .nodraft').count(), pg.locator('#tab-ru .nodraft').first.inner_text()[:90])
    pg.screenshot(path='/tmp/rules.png', full_page=True)
    pg.locator('#tab-ru button', has_text='Roll back one version').click(); pg.wait_for_timeout(200); print('after rollback:', pg.inner_text('#cfgBadge'), '|', pg.locator('#tab-ru h3').first.inner_text())
    # operator: collision path by clicks, then replay a frozen record from the evaluation tab
    pg.evaluate("window.__hp.showTab('op')"); pg.click('#resetBtn')
    pg.get_by_role('button', name='OBO 24891827 status').first.click(); pg.click('#processBtn'); pg.get_by_text('Simulate: a person edits the open draft').click()
    pg.locator('#inbox .msg', has_text='RE: OBO 24891827 status').click(); pg.click('#processBtn'); pg.wait_for_timeout(200)
    print('collision:', pg.evaluate("() => JSON.stringify([window.__hp.state().LAST.rec.audit_state, window.__hp.state().LAST.rec.flags])"))
    pg.evaluate("window.__hp.showTab('ev')"); pg.evaluate("document.querySelectorAll('#tab-ev details').forEach((d) => { d.open = true; })"); pg.locator('#tab-ev button', has_text='Replay').nth(19).click(); pg.wait_for_timeout(200); print('replay:', pg.inner_text('#runKind'))
    pg.screenshot(path='/tmp/replay.png', full_page=True)
    # live button without model access must fail cleanly
    pg.evaluate("window.__hp.showTab('ev')"); pg.evaluate("document.querySelectorAll('#tab-ev details').forEach((d) => { d.open = true; })"); pg.click('#liveBtn'); pg.wait_for_timeout(800); print('live without access:', pg.inner_text('#liveStatus'))
    b.close()
print('console errors:', errs)
