"""Build one interactive framework page from a kit content file.

Usage:
  python build_page.py --content <kit>.content.json --edition E1 --mode workshop --out <page>.html
Options:
  --mode       workshop | takehome | leadmagnet | client | hub   (default workshop)
  --client     client name (required for --mode client)
  --lens       NAME=URL, repeatable: gives a planned lens a live link for this build
  --analytics  add GA4 and Clarity (automatic in leadmagnet mode; needed for any other page published on Netlify)
  --ai-on      switch the reserved AI helper on (only after ai-switch.md is worked through with Andrew)
  --template   page template (default: page_template.html for the quadrant layout, page_template_sequence.html for sequence)

All content comes from the content file. This script holds no wording except what it copies
verbatim from blocks/ (contact standards and design system), which carries its own source stamp.
"""
import argparse, base64, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MODES = ('workshop', 'takehome', 'leadmagnet', 'client', 'hub')


def block(name):
    return open(os.path.join(HERE, 'blocks', name), encoding='utf8').read()


def cta_parts():
    txt = block('cta-general.txt')
    get = lambda label: re.search(label + r':\s+(.*?)(?=\n\S|\Z)', txt, re.S).group(1)
    heading = get('Heading').strip()
    body = ' '.join(get('Body').split())
    primary = get('Primary').split('[')[0].strip()
    email = get('Email').split('[')[0].strip()
    subject = re.search(r'subject:\s*([^\]]+)\]', txt).group(1).strip()
    return heading, body, primary, email, subject


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--content', required=True)
    ap.add_argument('--edition', required=True)
    ap.add_argument('--mode', default='workshop', choices=MODES)
    ap.add_argument('--out', required=True)
    ap.add_argument('--client')
    ap.add_argument('--lens', action='append', default=[])
    ap.add_argument('--ai-on', action='store_true')
    ap.add_argument('--analytics', action='store_true')
    ap.add_argument('--template', help='page template (default: chosen by the content file\'s kit.layout)')
    a = ap.parse_args()

    kit = json.load(open(a.content, encoding='utf8'))
    layout = kit['kit'].get('layout', 'quadrant')
    if not a.template:
        a.template = os.path.join(HERE, {'quadrant': 'page_template.html', 'sequence': 'page_template_sequence.html'}[layout])
    eds = {e['key']: e for e in kit['editions']}
    if a.edition not in eds:
        sys.exit('No edition %s in %s (have: %s)' % (a.edition, a.content, ', '.join(eds)))
    ed = {k: v for k, v in eds[a.edition].items() if k != 'notes'}  # notes are for slides, not the page
    if a.mode == 'client' and not a.client:
        sys.exit('--mode client needs --client "Client name"')

    st = dict(kit.get('settings', {}))
    lenses = [dict(l) for l in st.get('lenses', [])]
    for spec in a.lens:
        name, _, url = spec.partition('=')
        for l in lenses:
            if l['name'].lower() == name.strip().lower():
                l['url'] = url.strip()
    settings = {
        'mode': a.mode,
        'kit': kit['kit']['code'],
        'ai': {'enabled': bool(a.ai_on), 'button_label': st.get('ai', {}).get('button_label', 'Help me draft')},
        'lenses': lenses,
        'next_step': (ed.get('next_step') or st.get('next_step')) if a.mode in ('takehome', 'leadmagnet', 'hub') else None,
        'client': {'name': a.client} if a.mode == 'client' else None,
    }
    if settings['next_step'] and settings['next_step'].get('status') == 'TO CONFIRM':
        print('WARNING: the next-step wording is still marked TO CONFIRM in the content file.')

    data = {'version': ed, 'common': kit['common'], 'industries': kit['industries'], 'settings': settings, 'kit': kit['kit']}
    html = open(a.template, encoding='utf8').read()
    html = html.replace('__TITLE__', ed['page_title'])
    html = html.replace('__DATA__', json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))

    head, before, scripts = [], [], []
    if a.mode in ('client', 'hub'):
        head.append('<meta name="robots" content="noindex, nofollow">')
    if a.analytics and a.mode != 'leadmagnet':
        if a.mode == 'hub':
            sys.exit('Hub pages get analytics from the member hub template, not from this script.')
        head.append(block('analytics.html'))
    if a.mode == 'leadmagnet':
        slug = st.get('cta', {}).get('utm_campaign') or kit['kit']['code'].lower() + '-kit'
        head.append(block('analytics.html'))
        head.append('<style>\n' + block('photo.css') + '\n' + block('block-b.css') + '\n' + block('email-chooser.css') + '\n.kit-cta .actions{margin-top:var(--space-4);display:flex;flex-wrap:wrap;gap:var(--space-3);align-items:center}\n.kit-cta #cta-book{text-decoration:none}\n/* Kit pages: nothing under 14px (house rule); the card block uses 12 and 13px, raised here until the source block is changed */\n.r-andrew-title,.r-andrew-creds,.r-andrew-site{font-size:14px}\n</style>')
        photo = base64.b64encode(open(os.path.join(HERE, 'blocks', 'andrew-cooke-square.jpg'), 'rb').read()).decode()
        card = block('block-b.html').replace('data:image/jpeg;base64,...', 'data:image/jpeg;base64,' + photo)
        heading, body, primary, email, subject = cta_parts()
        # An edition may name its own situation (contact standards Section 5); buttons and links stay the standard ones
        ec = ed.get('cta') or {}
        heading, body = ec.get('heading') or heading, ec.get('body') or body
        before.append('<section class="band" aria-label="About Andrew Cooke">' + card + '</section>')
        before.append(
            '<section class="band kit-cta" aria-labelledby="h-cta"><h2 id="h-cta">%s</h2><p>%s</p>'
            '<div class="actions"><a class="btn primary" id="cta-book" target="_blank" rel="noopener noreferrer" href="#">%s</a>'
            '<button class="btn" type="button" data-action="email" data-subject="%s">%s</button></div></section>'
            % (heading, body, primary, subject, email))
        consts = block('contact-constants.js').replace('utm_campaign=tool-name', 'utm_campaign=' + slug + '&utm_content=' + a.edition.lower())
        scripts.append(consts)
        scripts.append(block('photo.js'))
        scripts.append(block('email-chooser.js'))
        scripts.append("document.addEventListener('DOMContentLoaded', () => { const b = document.getElementById('cta-book'); if (b) b.href = CALENDLY; });")

    # v1.9: every kit PDF is GPS-AI branded (Barlow, the logo band, the opening section); lead magnet PDFs also carry
    # the discovery QR code beside the booking line. Assets and drawing code in assets/pdf/ (see its README).
    pdfdir = os.path.join(HERE, 'assets', 'pdf')
    b64 = lambda f: base64.b64encode(open(os.path.join(pdfdir, f), 'rb').read()).decode('ascii')
    pdfb = {'r': b64('Barlow-Regular-latin1.ttf'), 'b': b64('Barlow-Bold-latin1.ttf'),
            'logo': 'data:image/png;base64,' + b64('gpsai-logo-reverse.png'),
            'qr': ('data:image/png;base64,' + b64('discovery-qr.png')) if a.mode == 'leadmagnet' else ''}
    scripts.append('const PDFB = ' + json.dumps(pdfb) + ';')
    scripts.append(open(os.path.join(pdfdir, 'pdf-brand.js'), encoding='utf8').read())
    html = html.replace('<!--KIT:HEAD-->', '\n'.join(head))
    html = html.replace('<!--KIT:BEFORE_FOOTER-->', '\n'.join(before))
    html = html.replace('/*KIT:SCRIPTS*/', '\n'.join(scripts))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, 'w', encoding='utf8').write(html)
    print('built', a.out, a.mode, len(html), 'bytes')


if __name__ == '__main__':
    main()
