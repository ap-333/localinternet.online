"""Site-wide SEO / Google Ads crawler / parameter checks.

Usage:
  python3 tools/check.py          # static checks on the built files
  python3 tools/check.py --live   # also fetch the live site as AdsBot/Googlebot, with ad URL parameters
"""
import os, re, sys, json, glob, urllib.request, urllib.error
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SITE = 'https://localinternet.online'
GTAG = 'AW-18475082926'
errors, warns = [], []
def err(f, m): errors.append(f'{f}: {m}')
def warn(f, m): warns.append(f'{f}: {m}')

pages = sorted(glob.glob('*.html'))
titles, descs = {}, {}
for f in pages:
    t = open(f).read()
    low = t.lower()
    m = re.findall(r'<title>(.*?)</title>', t, re.S)
    if len(m) != 1: err(f, f'{len(m)} <title> tags')
    else:
        ti = m[0]; titles.setdefault(ti, []).append(f)
        if len(ti) > 65: warn(f, f'title is {len(ti)} chars (aim for 60 or fewer)')
        if len(ti) < 15: err(f, 'title too short')
    d = re.findall(r'<meta name="description" content="(.*?)"', t, re.S)
    if len(d) != 1: err(f, f'{len(d)} meta descriptions')
    else:
        descs.setdefault(d[0], []).append(f)
        if not 50 <= len(d[0]) <= 165: warn(f, f'description is {len(d[0])} chars (aim for 50-160)')
    h1 = len(re.findall(r'<h1[ >]', t))
    if h1 != 1: err(f, f'{h1} <h1> tags')
    if '<html lang="en"' not in t: err(f, 'missing html lang')
    if 'name="viewport"' not in t: err(f, 'missing viewport')
    can = re.findall(r'<link rel="canonical" href="(.*?)"', t)
    want = SITE + '/' if f == 'index.html' else f'{SITE}/{f}'
    if can != [want]: err(f, f'canonical {can} != {want}')
    rb = re.findall(r'<meta name="robots" content="(.*?)"', t)
    if f == '404.html':
        if not rb or 'noindex' not in rb[0]: err(f, '404 should be noindex')
    elif not rb or 'noindex' in rb[0] or 'nofollow' in rb[0]: err(f, f'robots meta blocks indexing: {rb}')
    for og in ('og:title', 'og:description', 'og:image', 'og:url', 'twitter:card'):
        if og not in t: err(f, f'missing {og}')
    # google tag
    if t.count(f'id={GTAG}') != 1 or f"gtag('config','{GTAG}')" not in t: err(f, 'Google tag missing or duplicated')
    elif t.index("gtag('consent','default'") > t.index("gtag('config'"): err(f, 'consent default must come before config')
    # structured data
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try: json.loads(blk)
        except Exception as e: err(f, f'invalid JSON-LD: {e}')
    # content signals Google Ads reviewers look for
    if 'tel:+18889086801' not in t: err(f, 'no click-to-call link')
    if 'privacy.html' not in t or 'terms.html' not in t: err(f, 'footer missing privacy/terms links')
    if 'STREAMLINX LLC' not in t or '534 Mono St' not in t: err(f, 'business name/address missing')
    if re.search(r'lorem ipsum|\bTODO\b|\[CONFIRM|\[ADDRESS|\bundefined\b|\bNaN\b', t): err(f, 'placeholder text found')
    # images and links
    for img in re.findall(r'<img\b[^>]*>', t):
        if 'alt=' not in img: err(f, 'img without alt')
    for ext in re.findall(r'<a\b[^>]*href="https?://[^"]*"[^>]*>', t):
        if 'noopener' not in ext and SITE not in ext: warn(f, 'external link without rel=noopener')
    for h in re.findall(r'(?:href|src)="([^"#?]+?)(?:[#?][^"]*)?"', t):
        if re.match(r'(https?:|mailto:|tel:|data:|//)', h): continue
        h = h.lstrip('/')
        if f == '404.html' and h == '': continue
        if h and not os.path.exists(h): err(f, f'broken reference {h}')
    # URL-parameter safety: no redirects or content switching on ad parameters
    if re.search(r'location\.(href|replace|assign)\s*=\s*[^;]*(search|param|gclid|utm)', t, re.I): err(f, 'script redirects based on URL parameters')
for ti, fs in titles.items():
    if len(fs) > 1: err(','.join(fs), 'duplicate title')
for d, fs in descs.items():
    if len(fs) > 1: err(','.join(fs), 'duplicate description')

# app.js: only mailto navigation allowed; parameters sanitised
js = open('assets/app.js').read()
if 'replace(/\\D/g' not in js: err('assets/app.js', 'zip parameter is not sanitised')

# robots.txt
rob = open('robots.txt').read()
for ua in ('AdsBot-Google', 'AdsBot-Google-Mobile', 'Mediapartners-Google', 'Googlebot'):
    if not re.search(rf'User-agent: {ua}\nAllow: /', rob): err('robots.txt', f'{ua} not explicitly allowed')
if re.search(r'^Disallow:\s*/\s*$', rob, re.M): err('robots.txt', 'blocks the whole site')
if f'Sitemap: {SITE}/sitemap.xml' not in rob: err('robots.txt', 'sitemap line missing')
# sitemap
sm = open('sitemap.xml').read()
locs = re.findall(r'<loc>(.*?)</loc>', sm)
for f in pages:
    if f == '404.html': continue
    u = SITE + '/' if f == 'index.html' else f'{SITE}/{f}'
    if u not in locs: err('sitemap.xml', f'{u} missing')
if SITE + '/404.html' in locs: err('sitemap.xml', '404 listed')
for fn in ('site.webmanifest', 'humans.txt', '.well-known/security.txt', 'assets/og-image.png', 'assets/apple-touch-icon.png', 'assets/icon-192.png', 'assets/icon-512.png', 'assets/favicon.svg'):
    if not os.path.exists(fn): err(fn, 'missing')
json.load(open('site.webmanifest'))

# live checks
if '--live' in sys.argv:
    UAS = {'AdsBot-Google': 'AdsBot-Google (+http://www.google.com/adsbot.html)',
           'AdsBot-Google-Mobile': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_7_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.2 Mobile/15E148 Safari/604.1 (compatible; AdsBot-Google-Mobile; +http://www.google.com/mobile/adsbot.html)',
           'Googlebot': 'Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)',
           'Mediapartners-Google': 'Mediapartners-Google'}
    params = ['', '?gclid=test123&utm_source=google&utm_medium=cpc&utm_campaign=x', '?gad_source=1&gbraid=abc&wbraid=def&zip=95337', '?utm_term=%E2%9C%93&fbclid=1']
    def get(u, ua):
        req = urllib.request.Request(u, headers={'User-Agent': ua})
        try:
            with urllib.request.urlopen(req, timeout=15) as r: return r.status, r.read().decode('utf-8', 'replace'), r.geturl()
        except urllib.error.HTTPError as e: return e.code, '', u
        except Exception as e: return 0, str(e), u
    for f in pages:
        if f == '404.html': continue
        path = '/' if f == 'index.html' else '/' + f
        for name, ua in UAS.items():
            for q in params:
                if name != 'AdsBot-Google' and q not in ('', params[1]): continue
                code, body, final = get(SITE + path + q, ua)
                if code != 200: err(f'LIVE {name} {path}{q}', f'HTTP {code}')
                elif q and f'<link rel="canonical" href="{SITE}{path}">' not in body: err(f'LIVE {name} {path}{q}', 'canonical changed with parameters')
    for r in ('/robots.txt', '/sitemap.xml', '/site.webmanifest', '/assets/og-image.png', '/humans.txt', '/.well-known/security.txt'):
        code, _, _ = get(SITE + r, UAS['Googlebot'])
        if code != 200: err('LIVE ' + r, f'HTTP {code}')

print(f'{len(pages)} pages checked')
for w in warns: print('WARN ', w)
for e in errors: print('ERROR', e)
print(f'{len(errors)} errors, {len(warns)} warnings')
sys.exit(1 if errors else 0)
