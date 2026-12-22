"""Browser tests for a built framework page.

Usage:
  python test_page.py <page.html> [<page.html> ...]

Checks at 1280, 900, 768, 390 and 375 pixels wide:
  - no page errors;
  - nothing wider than the screen (no sideways scrolling);
  - no curly quotes, long dashes or the single-character ellipsis in the page text;
  - every "Download PDF" button produces a PDF;
  - "Copy" text is clean (no curly quotes, long dashes or ellipsis character);
  - the use mode shows what it should (Andrew card and booking link, client line, next step, AI button).
jsPDF is loaded from assets/ instead of cdnjs (cdnjs is blocked in the cloud container);
analytics requests are blocked so tests never count as visits.
Exit code 0 when everything passes.
"""
import json, os, re, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
JSPDF = open(os.path.join(HERE, 'assets', 'jspdf.umd.min.js'), encoding='utf8').read()
BAD = re.compile('[\u2018\u2019\u201C\u201D\u2013\u2014\u2026]')
WIDTHS = (1280, 900, 768, 390, 375)  # the engine widths plus the design system post-build checks (768 and 375)


def route(r):
    u = r.request.url
    if 'jspdf' in u:
        return r.fulfill(status=200, content_type='application/javascript', body=JSPDF)
    if u.startswith('file:') or u.startswith('data:'):
        return r.continue_()
    return r.fulfill(status=204, body='')  # analytics, fonts and anything else outside the page


def test(browser, path):
    fails = []
    url = 'file://' + os.path.abspath(path)
    for w in WIDTHS:
        ctx = browser.new_context(viewport={'width': w, 'height': 900}, accept_downloads=True)
        ctx.add_init_script("""window.__copied = [];
          Object.defineProperty(navigator, 'clipboard', {value: {writeText: t => { window.__copied.push(t); return Promise.resolve(); }}});""")
        pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.route('**/*', route)
        pg.goto(url); pg.wait_for_timeout(400)
        tag = '%s @%d' % (os.path.basename(path), w)
        if pg.evaluate('document.documentElement.scrollWidth > window.innerWidth + 1'):
            fails.append(tag + ': page is wider than the screen')
        txt = pg.evaluate('document.body.innerText')
        if BAD.search(txt):
            fails.append(tag + ': curly quote, long dash or ellipsis character in page text: %r' % BAD.findall(txt)[:5])
        if w == WIDTHS[0]:
            mode = pg.evaluate("[...document.body.classList].find(c => c.startsWith('mode-')) || ''")
            st = pg.evaluate('typeof KS === "object" ? KS : {}')
            if mode == 'mode-leadmagnet':
                if not pg.query_selector('.r-andrew'): fails.append(tag + ': lead magnet without the Andrew card')
                href = pg.get_attribute('#cta-book', 'href') or ''
                if 'calendly.com' not in href or 'utm_campaign=' not in href: fails.append(tag + ': booking link missing or untracked: ' + href)
                if not pg.query_selector('[data-action="email"]'): fails.append(tag + ': no email chooser button')
            if mode == 'mode-client' and pg.is_hidden('#client-line'): fails.append(tag + ': client name not shown')
            if mode in ('mode-takehome', 'mode-leadmagnet', 'mode-hub') and pg.is_hidden('#nextstep'): fails.append(tag + ': next step not shown')
            if st.get('ai', {}).get('enabled'):
                if not pg.query_selector('#ai-draft'): fails.append(tag + ': AI switched on but no button')
            elif pg.query_selector('#ai-draft'):
                fails.append(tag + ': AI button showing while switched off')
            # Fill from the worked example where the page offers one, then test PDF and Copy.
            for sel in ('#useeg', '#loadex'):
                b = pg.query_selector(sel)
                if b:
                    try:
                        pg.evaluate('s => { const d = document.querySelector(s).closest("details"); if (d) d.open = true; }', sel)
                        b.click(); pg.wait_for_timeout(200)
                    except Exception as e:
                        fails.append(tag + ': could not use worked example %s (%s)' % (sel, e))
            pdfs = pg.query_selector_all('button:has-text("Download PDF")')
            if not pdfs: fails.append(tag + ': no Download PDF button')
            for b in pdfs:
                try:
                    with pg.expect_download(timeout=8000) as dl:
                        b.scroll_into_view_if_needed(); b.click()
                    if not dl.value.suggested_filename.lower().endswith('.pdf'):
                        fails.append(tag + ': download is not a PDF: ' + dl.value.suggested_filename)
                except Exception as e:
                    fails.append(tag + ': PDF did not download (%s)' % str(e).splitlines()[0])
            for b in pg.query_selector_all('button:has-text("Copy")'):
                try:
                    b.scroll_into_view_if_needed(); b.click(); pg.wait_for_timeout(150)
                except Exception:
                    pass
            copied = pg.evaluate('window.__copied')
            if not copied: fails.append(tag + ': Copy produced no text')
            for t in copied:
                if BAD.search(t): fails.append(tag + ': Copy text not clean: %r' % BAD.findall(t)[:5])
        if errs: fails.append(tag + ': page errors: ' + '; '.join(errs[:3]))
        ctx.close()
    return fails


def main():
    pages = sys.argv[1:]
    if not pages: sys.exit(__doc__)
    with sync_playwright() as p:
        br = p.chromium.launch()
        allf = []
        for path in pages:
            f = test(br, path); allf += f
            print(('PASS ' if not f else 'FAIL ') + path)
            for x in f: print('   - ' + x)
        br.close()
    sys.exit(1 if allf else 0)


if __name__ == '__main__':
    main()
