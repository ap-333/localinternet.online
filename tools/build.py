import os, sys, glob, hashlib, re, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal as L
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
for f in glob.glob('*.html'): os.remove(f)
OWNER = 'STREAMLINX LLC'
ADDRESS = '534 Mono St, Manteca, CA 95337-9051'
PH = '(888) 231-6756'; TEL = 'tel:+18882316756'; EM = 'info@localinternet.online'

# ---------- icon sprite (original line icons) ----------
ICONS = {
'phone': '<path d="M5 4h4l2 5-2.500 1.500a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>',
'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
'check': '<path d="M5 12.500l4.500 4.500L19 7.500"/>',
'shield': '<path d="M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6z"/><path d="M8.500 12l2.500 2.500 4.500-5"/>',
'fiber': '<path d="M3 7c6 0 6 10 12 10h6M3 12h18M3 17c6 0 6-10 12-10h6"/><circle cx="21" cy="7" r="0.8"/><circle cx="21" cy="17" r="0.8"/>',
'cable': '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 1v3M12 20v3"/>',
'wifi': '<path d="M2 9a15 15 0 0120 0M5 12.500a10.500 10.500 0 0114 0M8.500 16a5.500 5.500 0 017 0"/><circle cx="12" cy="19.500" r="1"/>',
'tower': '<path d="M12 9v12M8 21h8M9.500 21L12 12l2.500 9"/><circle cx="12" cy="7" r="1.600"/><path d="M7.500 4.500a6 6 0 000 5M16.500 4.500a6 6 0 010 5"/>',
'dsl': '<path d="M9 3v5M15 3v5M7 8h10v4a5 5 0 01-10 0z"/><path d="M12 17v4"/>',
'sat': '<path d="M13 7l4 4-6 6-4-4z"/><path d="M16 4l4 4M4 20l3-3M14.500 15.500a5 5 0 01-5 5M17 17a8 8 0 01-8 8"/>',
'home': '<path d="M3 11l9-8 9 8M5 10v10h14V10M10 20v-6h4v6"/>',
'building': '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M10 21v-3h4v3"/>',
'compass': '<circle cx="12" cy="12" r="9"/><path d="M15.500 8.500l-2 5-5 2 2-5z"/>',
'ban': '<circle cx="12" cy="12" r="9"/><path d="M5.600 5.600l12.800 12.800"/>',
'id': '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16c.5-2 5.500-2 6 0M14 10h4M14 14h3"/>',
'pin': '<path d="M12 21s7-6 7-11a7 7 0 10-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.500"/>',
'spark': '<path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>',
'users': '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6"/><circle cx="17" cy="9" r="2.500"/><path d="M16 14c3 0 5 2 5 5"/>',
'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
'linkoff': '<path d="M10 14a4 4 0 005.500 0l3-3a4 4 0 00-5.500-5.500l-1 1M14 10a4 4 0 00-5.500 0l-3 3a4 4 0 005.500 5.500l1-1M4 4l16 16"/>',
'monitoroff': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M4 3l16 16"/>',
'menu': '<path d="M4 8h16M4 16h16"/>', 'close': '<path d="M6 6l12 12M18 6L6 18"/>', 'plus': '<path d="M12 5v14M5 12h14"/>',
'headset': '<path d="M4 14v-2a8 8 0 0116 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.500"/><rect x="17" y="14" width="4" height="6" rx="1.500"/><path d="M19 20c0 1.500-2 2-5 2"/>',
'speed': '<path d="M4 17a9 9 0 1116 0"/><path d="M12 13l4-4"/>',
'doc': '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
'bolt': '<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>',
'cookie': '<path d="M12 3a9 9 0 109 9 4 4 0 01-4-4 4 4 0 01-5-5z"/><circle cx="9" cy="11" r=".8"/><circle cx="14" cy="15" r=".8"/>',
'access': '<circle cx="12" cy="5" r="2"/><path d="M4 9l8 1 8-1M12 10v5l-3 6M12 15l3 6"/>',
'handshake': '<path d="M3 12l4-4 4 2 3-2 4 4-5 5a2 2 0 01-3 0l-3-3"/><path d="M3 12v4M21 12v4"/>',
}
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()) + \
    '<linearGradient id="gg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c5cff"/><stop offset=".55" stop-color="#22d3ee"/><stop offset="1" stop-color="#5dffb0"/></linearGradient></defs></svg>'
def I(n, c=''): return f'<svg class="ic {c}" aria-hidden="true"><use href="#i-{n}"/></svg>'

# ---------- badges ----------
IND_BADGE = f'<span class="badge"><span class="bi">{I("shield")}</span>Independent Support<i></i></span>'
def emblem(icon, a, b):
    return f'''<svg class="em" viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="e{icon}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>
<g class="rot"><circle cx="60" cy="60" r="56" fill="none" stroke="url(#e{icon})" stroke-width="2" stroke-dasharray="4 8"/></g>
<circle cx="60" cy="60" r="42" fill="#0b0d1f" stroke="url(#e{icon})" stroke-width="2.500"/><circle cx="60" cy="60" r="42" fill="url(#e{icon})" opacity=".14"/>
<g transform="translate(36 36)" color="{b}"><svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="url(#e{icon})" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round"><use href="#i-{icon}"/></svg></g></svg>'''

# ---------- nav / links ----------
NAV = [('index.html#plans', 'Internet Plans'), ('index.html#how', 'How It Works'), ('index.html#independent', 'Independent Support'), ('about.html', 'About'), ('faq.html', 'FAQ'), ('contact.html', 'Contact')]
LEGAL = [('privacy.html', 'Privacy Policy'), ('terms.html', 'Terms & Conditions'), ('customer-disclosure.html', 'Customer Disclosure'), ('independence-disclosure.html', 'Independence Disclosure'), ('cookie-notice.html', 'Cookie & Tracking Notice'), ('telephone-sms-consent.html', 'Telephone & SMS Consent'), ('accessibility.html', 'Accessibility Statement')]
IND = f'LocalInternet.online is owned and operated by {OWNER} as an independent support and referral service. We are not an internet service provider (ISP), we have no brand affiliations, and we are not endorsed or sponsored by any provider.'
MARKS = {
1: ('signal-pin', 'Signal Pin', '<path d="M20 3C12.3 3 6.5 8.8 6.5 16c0 9.5 13.5 21 13.5 21S33.5 25.5 33.5 16C33.5 8.8 27.7 3 20 3z" fill="url(#G)"/><path d="M13 15.5a10 10 0 0114 0M16 19a5.500 5.500 0 018 0" stroke="#05060f" stroke-width="2.600" fill="none" stroke-linecap="round"/><circle cx="20" cy="23" r="2.200" fill="#05060f"/>'),
2: ('local-node', 'Local Node', '<path d="M20 2.500l15 8.700v17.600L20 37.500 5 28.800V11.200z" fill="none" stroke="url(#G)" stroke-width="2.600" stroke-linejoin="round"/><path d="M20 12v8M20 20l-7 4.500M20 20l7 4.500" stroke="url(#G)" stroke-width="2.400" stroke-linecap="round"/><circle cx="20" cy="11.500" r="3" fill="url(#G)"/><circle cx="12.500" cy="25" r="3" fill="url(#G)"/><circle cx="27.500" cy="25" r="3" fill="url(#G)"/><circle cx="20" cy="20" r="2.200" fill="#fff"/>'),
3: ('orbit-l', 'Orbit L', '<circle cx="20" cy="20" r="16" fill="none" stroke="url(#G)" stroke-width="2.600" stroke-dasharray="72 29" stroke-linecap="round" transform="rotate(-40 20 20)"/><circle cx="33" cy="11" r="3.400" fill="url(#G)"/><path d="M14 27V13.500M14 27h9" stroke="#fff" stroke-width="3.600" stroke-linecap="round" stroke-linejoin="round"/><circle cx="24.500" cy="16.500" r="2.400" fill="url(#G)"/>'),
}
LOGO_N = 1  # final logo: Concept 1 (Signal Pin)
def mark(n, g='gg', size=40):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 40 40" aria-hidden="true">' + MARKS[n][2].replace('#G', '#' + g) + '</svg>'
LOGO = mark(LOGO_N)

ADDR_HTML = f'<br>{ADDRESS}' if ADDRESS else ''
def DISC(): return f'<div class="disc">{I("shield")}<div><strong>Independent service notice:</strong> LocalInternet.online, operated by {OWNER}, is not an internet service provider and is not affiliated with, endorsed by, or sponsored by any provider. This is not the official website of any provider.</div></div>'

def rv(d=0, extra=''): return f'class="rv {extra}" style="--d:{d}"'

FONTS = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap'
CSSV = hashlib.md5(open('assets/style.css','rb').read() + open('assets/responsive.css','rb').read() + open('assets/app.js','rb').read()).hexdigest()[:8]
SITE_URL = 'https://localinternet.online'
GTAG_ID = 'AW-18475082926'
TODAY = datetime.date.today().isoformat()
GTAG = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
        "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});"
        "try{if(localStorage.getItem('li_cookie')==='y')gtag('consent','update',{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'})}catch(e){}"
        "gtag('js',new Date());gtag('config','" + GTAG_ID + "');</script>"
        '<script async src="https://www.googletagmanager.com/gtag/js?id=' + GTAG_ID + '"></script>')
def canon(fn): return SITE_URL + '/' if fn == 'index.html' else f'{SITE_URL}/{fn}'
def strip_tags(t): return re.sub(r'<[^>]+>', '', t).replace('&amp;', '&')
def ld_json(fn, title, desc):
    org = {'@type': 'Organization', '@id': SITE_URL + '/#org', 'name': 'LocalInternet.online', 'legalName': OWNER, 'url': SITE_URL + '/',
           'logo': SITE_URL + '/assets/icon-512.png', 'telephone': '+1-888-231-6756', 'email': EM,
           'description': 'Independent internet advisory service. Not an ISP; no provider affiliations.',
           'address': {'@type': 'PostalAddress', 'streetAddress': '534 Mono St', 'addressLocality': 'Manteca', 'addressRegion': 'CA', 'postalCode': '95337-9051', 'addressCountry': 'US'},
           'contactPoint': {'@type': 'ContactPoint', 'telephone': '+1-888-231-6756', 'contactType': 'customer service', 'areaServed': 'US', 'availableLanguage': 'English'}}
    site = {'@type': 'WebSite', '@id': SITE_URL + '/#website', 'url': SITE_URL + '/', 'name': 'LocalInternet.online', 'publisher': {'@id': SITE_URL + '/#org'}, 'inLanguage': 'en-US'}
    g = [org, site, {'@type': 'WebPage', '@id': canon(fn) + '#page', 'url': canon(fn), 'name': title, 'description': desc, 'isPartOf': {'@id': SITE_URL + '/#website'}, 'about': {'@id': SITE_URL + '/#org'}, 'inLanguage': 'en-US'}]
    if fn != 'index.html':
        g.append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE_URL + '/'}, {'@type': 'ListItem', 'position': 2, 'name': title.split(' | ')[0], 'item': canon(fn)}]})
    if fn in ('index.html', 'faq.html'):
        g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in FAQ]})
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False, separators=(',', ':'))
def head(fn, title, desc):
    robots = 'noindex,follow' if fn == '404.html' else 'index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1'
    base = '<base href="/">' if fn == '404.html' else ''
    return f'''<meta charset="utf-8">{base}<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{GTAG}
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon(fn)}"><meta name="robots" content="{robots}">
<link rel="alternate" hreflang="en-us" href="{canon(fn)}"><meta name="author" content="{OWNER}"><meta name="theme-color" content="#05060f"><meta name="color-scheme" content="dark">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon(fn)}"><meta property="og:site_name" content="LocalInternet.online"><meta property="og:locale" content="en_US">
<meta property="og:image" content="{SITE_URL}/assets/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="LocalInternet.online: independent internet advisory">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{SITE_URL}/assets/og-image.png">
<script type="application/ld+json">{ld_json(fn, title, desc)}</script>
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/icon-192.png" sizes="192x192" type="image/png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png"><link rel="manifest" href="site.webmanifest">'''
def page(fn, title, desc, body, nav_on=''):
    if len(desc) < 70: desc = desc.rstrip('.') + '. Independent advice from LocalInternet.online, operated by STREAMLINX LLC.'
    desc = desc.replace('"', '&quot;')
    nav = ''.join(f'<li><a href="{h}"{" class=on" if h==nav_on else ""}>{t}</a></li>' for h, t in NAV)
    leg = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in LEGAL)
    open(fn, 'w').write(f'''<!doctype html><html lang="en"><head>{head(fn, title, desc)}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="{FONTS}" onload="this.onload=null;this.rel='stylesheet'"><noscript><link rel="stylesheet" href="{FONTS}"></noscript>
<link rel="stylesheet" href="assets/style.min.css?v={CSSV}"><script>document.documentElement.classList.add('js')</script></head><body>
{SPRITE}<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">{IND_BADGE}<span class="t2">Independent internet advisory. Call <a href="{TEL}">{PH}</a> · Daily 6:30 AM – 11 PM EST</span></div></div>
<header class="site"><div class="in"><a class="logo" href="index.html">{LOGO}<span>LocalInternet<small>Independent advisory</small></span></a>
<nav aria-label="Main"><ul>{nav}</ul></nav><span style="display:flex;gap:10px;align-items:center"><a class="btn sm hdr" href="{TEL}">{I("phone")} {PH}</a><button class="menu" aria-label="Menu" aria-expanded="false">{I("menu")}</button></span></div></header>
<main id="main">{body}</main>
<footer class="site"><div class="wrap"><div class="cols"><div><a class="logo" href="index.html">{LOGO}<span>LocalInternet<small>Independent advisory</small></span></a>
<p style="margin:16px 0;max-width:340px">An independent internet advisory service helping people compare the internet options available at their address.</p><p style="margin:0 0 16px;max-width:340px">Owned and operated by <strong style="color:#fff">{OWNER}</strong>{ADDR_HTML}</p>
<div class="ct">{I("phone")}<a href="{TEL}">{PH}</a></div><div class="ct">{I("mail")}<a href="mailto:{EM}">{EM}</a></div><div class="ct">{I("clock")}Daily 6:30 AM – 11 PM EST</div></div>
<div><h4>Explore</h4><ul>{nav}</ul></div>
<div><h4>Services</h4><ul><li><a href="residential.html">Home Internet</a></li><li><a href="business.html">Business Internet</a></li><li><a href="fiber-internet.html">Fiber</a></li><li><a href="cable-internet.html">Cable</a></li><li><a href="5g-home-internet.html">5G Home Internet</a></li><li><a href="fixed-wireless-internet.html">Fixed Wireless</a></li><li><a href="dsl-internet.html">DSL</a></li><li><a href="satellite-internet.html">Satellite</a></li></ul></div>
<div><h4>Support</h4><ul><li><a href="faq.html">FAQ</a></li><li><a href="customer-assistance.html">Customer Assistance</a></li><li><a href="enrollment-guidance.html">Enrollment Guidance</a></li></ul><h4 style="margin-top:22px">Legal</h4><ul>{leg}</ul></div></div>
<div class="strip">{IND_BADGE}<p class="fine"><strong>Disclosure:</strong> LocalInternet.online is owned and operated by {OWNER} as an independent third-party support and referral service. We are not an ISP, are not affiliated with, endorsed by, or sponsored by any internet provider, and this is not the official website of any provider. All provider names and trademarks, where mentioned, belong to their respective owners and are used for identification only. Availability is confirmed address by address. <a href="independence-disclosure.html">Read our Independence Disclosure</a>.</p><p class="fine">© 2026 {OWNER}. All rights reserved. LocalInternet.online is a service of {OWNER}.</p></div></div></footer>
<div class="callbar"><a class="btn" href="{TEL}">{I("phone")} Call {PH}</a></div>
<div class="cookie" id="cookie" hidden><p style="margin:0 0 4px">We use essential cookies and, with your consent, analytics. <a href="cookie-notice.html">Cookie &amp; Tracking Notice</a></p><button class="btn sm" data-c="y">Accept</button><button class="btn sm ghost" data-c="n">Decline non-essential</button></div>
<script src="assets/app.js?v={CSSV}" defer></script></body></html>''')

# ---------- shared pieces ----------
TECHS = [('fiber', 'Fiber', 'fiber-internet.html', 'Symmetrical speeds and very low latency over fiber-optic lines.', 'Streaming, gaming, remote work, busy households'),
         ('cable', 'Cable', 'cable-internet.html', 'Widely available high-speed service over existing coaxial lines.', 'Everyday households and apartments'),
         ('wifi', '5G Home Internet', '5g-home-internet.html', 'Wireless home broadband delivered over cellular 5G networks.', 'Easy setup and flexibility'),
         ('tower', 'Fixed Wireless', 'fixed-wireless-internet.html', 'Radio-based service from a nearby tower, common outside city centers.', 'Suburban and semi-rural areas'),
         ('dsl', 'DSL', 'dsl-internet.html', 'Internet over telephone lines, often available where others are not.', 'Light use, budget-minded users'),
         ('sat', 'Satellite', 'satellite-internet.html', 'Coverage nearly everywhere, including remote locations.', 'Rural and remote addresses')]
FAQ = [('Are you an internet provider?', 'No. LocalInternet.online is an independent advisory service. We do not own networks, install equipment, or bill you for internet.'), ('Are you affiliated with any provider?', "No. We have no brand affiliations. We are not endorsed or sponsored by any internet provider, and this is not any provider's official site."), ('Does it cost anything to use your service?', 'Checking availability and speaking with a specialist is free. Any pricing is set by the provider and should be disclosed to you before you enroll.'), ('Do you show prices or promotions?', 'We do not publish prices on this site because they are set by providers and vary by address. Ask your specialist for the details before you decide.'), ('How do you check availability?', 'A specialist confirms options for your specific address, so results are not instant.'), ('Will I be locked into a contract?', "Contract terms are set by each provider. We will tell you what is disclosed to us, and you should review the provider's terms before enrolling."), ('Can you help me switch providers?', 'Yes. We can talk through your options and guide you through enrollment if you decide to switch.'), ('What speed do I need?', 'It depends on how many people and devices you have and what you do online. A specialist can help you match speed to usage.'), ('Do you help businesses?', 'Yes. See our <a href="business.html">business internet</a> page.'), ('Do you need my consent to contact me?', 'Yes. Calls and submissions create no obligation, and promotional calls or texts require your separate opt-in. See our <a href="telephone-sms-consent.html">Telephone &amp; SMS Consent</a> page.'), ('How do I stop calls or texts?', 'Tell us to stop on any call, reply STOP to any text, or email us at ' + EM + '. We will honor your request.'), ('Are calls recorded?', 'Please ask the specialist at the start of any call. Any recording or monitoring is disclosed in our <a href="privacy.html">Privacy Policy</a>.')]
def faq_html(): return ''.join(f'<details {rv(i%4)}><summary>{q}{I("plus")}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQ))

def form_html():
    return f'''<form class="check" id="avail"><h3 style="font-size:1.5rem;margin-bottom:6px">Check availability</h3><p class="note" style="margin:0 0 6px">A specialist confirms your options. Results are not instant.</p>
<label for="addr">Street address</label><input id="addr" name="addr" required autocomplete="street-address" placeholder="123 Main Street">
<div class="row"><div><label for="unit">Apt / Unit (optional)</label><input id="unit" name="unit"></div><div><label for="zip">ZIP code</label><input id="zip" name="zip" required pattern="[0-9]{{5}}" inputmode="numeric" placeholder="30117"></div></div>
<div class="row"><div><label for="name">Name</label><input id="name" name="name" required autocomplete="name"></div><div><label for="phone">Phone</label><input id="phone" name="phone" type="tel" required autocomplete="tel"></div></div>
<label for="type">Service type</label><select id="type" name="type"><option>Residential</option><option>Business</option></select>
<label class="chk" style="margin-top:18px"><input type="checkbox" required>I agree to be contacted about this request by LocalInternet.online, an independent service not affiliated with any provider. See <a href="telephone-sms-consent.html">consent terms</a>.</label>
<p style="margin:18px 0 0"><button class="btn lg" type="submit">Continue {I("arrow")}</button></p><div class="ok">Your email app should open with your request. You can also call <a href="{TEL}">{PH}</a>.</div><p class="note">By submitting you accept our <a href="privacy.html">Privacy Policy</a>. Promotional texts require separate opt-in.</p></form>'''

def art(icon):
    return f'''<div class="art"><svg viewBox="0 0 300 300"><defs><radialGradient id="ag"><stop offset="0" stop-color="#7c5cff" stop-opacity=".55"/><stop offset="1" stop-color="#7c5cff" stop-opacity="0"/></radialGradient></defs>
<circle cx="150" cy="150" r="140" fill="url(#ag)"/><circle class="r1" cx="150" cy="150" r="120" fill="none" stroke="#7c5cff" stroke-opacity=".6" stroke-dasharray="3 9"/>
<g class="r1"><circle cx="150" cy="30" r="7" fill="#22d3ee"/><circle cx="270" cy="150" r="4" fill="#ff4fd8"/></g><g class="r2"><circle cx="150" cy="150" r="90" fill="none" stroke="#22d3ee" stroke-opacity=".45"/><circle cx="60" cy="150" r="6" fill="#5dffb0"/></g>
<circle cx="150" cy="150" r="56" fill="#0b0d1f" stroke="url(#gg)" stroke-width="2.500"/><svg x="114" y="114" width="72" height="72" viewBox="0 0 24 24" fill="none" stroke="url(#gg)" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round"><use href="#i-{icon}"/></svg></svg></div>'''

CALLS = f'<div class="cta"><a class="btn pulse" href="{TEL}">{I("phone")} Call {PH}</a><a class="btn ghost" href="contact.html">Check availability {I("arrow")}</a></div>'

def phero(t, sub, icon, crumb=None):
    return f'''<section class="phero"><div class="wrap grid2"><div><div class="crumbs rv"><a href="index.html">Home</a> / {crumb or t}</div><h1 class="rv" style="--d:1">{t}</h1><p class="rv" style="--d:2">{sub}</p><div class="rv" style="--d:3;margin-top:24px">{CALLS}</div></div><div class="rv r" style="--d:2">{art(icon)}</div></div></section>'''

def inner(fn, t, sub, icon, body, on=''):
    page(fn, f'{t} | LocalInternet.online', sub, phero(t, sub, icon) + f'<section style="padding-top:30px"><div class="wrap legal" style="max-width:{"1100px" if on=="wide" else "880px"}">{DISC()}{body}</div></section>')

# ---------- HOME ----------
net = '<svg class="main" viewBox="0 0 520 520"><defs><radialGradient id="cg"><stop offset="0" stop-color="#7c5cff" stop-opacity=".7"/><stop offset="1" stop-color="#7c5cff" stop-opacity="0"/></radialGradient></defs><circle cx="260" cy="260" r="250" fill="url(#cg)" opacity=".5"/>'
net += '<circle class="pulse-ring" cx="260" cy="260" r="120" fill="none" stroke="#22d3ee" stroke-width="2"/><circle class="pulse-ring" style="animation-delay:1.7s" cx="260" cy="260" r="120" fill="none" stroke="#7c5cff" stroke-width="2"/>'
net += '<circle class="ring-dash" cx="260" cy="260" r="95" fill="none" stroke="#22d3ee" stroke-opacity=".5"/><circle class="ring-dash" cx="260" cy="260" r="165" fill="none" stroke="#7c5cff" stroke-opacity=".6"/><circle cx="260" cy="260" r="228" fill="none" stroke="#fff" stroke-opacity=".08"/>'
def node(ic, x, y, col): return f'<g transform="translate({x} {y})"><g class="ccw"><circle r="26" fill="#0b0d1f" stroke="{col}" stroke-width="2"/><svg x="-13" y="-13" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"><use href="#i-{ic}"/></svg></g></g>'
net += '<g class="orbit">' + node('fiber', 260, 95, '#22d3ee') + node('sat', 425, 260, '#ff4fd8') + node('dsl', 260, 425, '#5dffb0') + node('cable', 95, 260, '#7c5cff') + '</g>'
net += '<g class="orbit r2">' + node('wifi', 260, 32, '#22d3ee') + node('tower', 488, 260, '#5dffb0') + node('home', 32, 260, '#ff4fd8') + '</g>'
net += '<circle cx="260" cy="260" r="58" fill="#0b0d1f" stroke="url(#gg)" stroke-width="3"/><svg x="228" y="228" width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="url(#gg)" stroke-width="1.600" stroke-linecap="round" stroke-linejoin="round"><use href="#i-pin"/></svg></svg>'
def flt(c, ic, a, b): return f'<div class="float {c}">{I(ic)}<div><b>{a}</b><span>{b}</span></div></div>'
hero = f'''<section class="hero"><div class="orb a"></div><div class="orb b"></div><div class="wrap grid2"><div>
<div class="rv">{IND_BADGE}</div>
<h1 class="rv" style="--d:1">Better internet <span class="grad">starts closer.</span></h1>
<p class="lead rv" style="--d:2">Find the right internet for your address without the guesswork. Independent help comparing fiber, cable, 5G, wireless and more.</p>
<div class="cta-line rv" style="--d:3">{I("spark")} Talk to a real specialist today. It is free and there is no obligation.</div>
<div class="cta rv" style="--d:4"><a class="btn lg pulse" href="{TEL}">{I("phone")} Call {PH}</a><a class="btn lg ghost" href="#contact">Check availability {I("arrow")}</a></div>
<div class="hours rv" style="--d:5">{I("clock")} Open daily 6:30 AM – 11 PM EST</div>
<p class="mini rv" style="--d:5">LocalInternet.online is an independent service. We are not an ISP and have no affiliation with any internet provider.</p></div>
<div class="net rv r" style="--d:2">{net}{flt("f1","fiber","Fiber","Checked at your address")}{flt("f2","wifi","5G Home","Compare your options")}{flt("f3","headset","Live specialists","Call {} today".format(PH))}</div></div></section>'''

marq = ''.join(f'<span>{I(ic)}{n}</span>' for ic, n, *_ in TECHS) + ''.join(f'<span>{I(ic)}{n}</span>' for ic, n in [('home', 'Homes'), ('building', 'Businesses'), ('users', 'Apartments')])
marquee = f'<div class="marq"><div class="tr">{marq}{marq}</div></div>'

stats = f'''<section style="padding:70px 0 0"><div class="wrap"><div class="stats rv"><div><b data-count="6">0</b><span>internet technologies explained</span></div><div><b data-count="16.5" data-suf="h">0</b><span>of phone support every day</span></div><div><b data-count="100" data-suf="%">0</b><span>independent, never provider-owned</span></div><div><b data-pre="$" data-count="0">$0</b><span>to check availability</span></div></div></div></section>'''

indep = f'''<section class="indep" id="independent"><div class="wrap grid2"><div class="rv l"><span class="eyebrow">Independent Support</span><h2>Clear about who we are. <span class="grad">Always.</span></h2>
<p class="sub" style="margin-bottom:0">We believe you should know exactly who you are talking to. LocalInternet.online is an independent advisory service. We work for the people who call us, not for any internet company.</p>
<ul class="ul"><li>{I("check")}We identify ourselves at the start of every call</li><li>{I("check")}Provider pricing is disclosed before you enroll</li><li>{I("check")}No obligation to buy anything from anyone</li></ul>
<div class="cta"><a class="btn" href="{TEL}">{I("phone")} Call {PH}</a><a class="btn ghost" href="independence-disclosure.html">Independence Disclosure {I("arrow")}</a></div></div>
<div class="bigbadges">
<div class="bb rv r" style="--d:1">{emblem("ban","#ff9f1c","#ff4fd8")}<div><h3>Not an ISP</h3><p>We do not sell, install or bill for internet service. We help you compare the options.</p></div></div>
<div class="bb rv r" style="--d:2">{emblem("linkoff","#22d3ee","#5dffb0")}<div><h3>No Brand Affiliations</h3><p>We are not endorsed by, sponsored by or affiliated with any internet provider.</p></div></div>
<div class="bb rv r" style="--d:3">{emblem("monitoroff","#7c5cff","#22d3ee")}<div><h3>Not an Official Site</h3><p>This is not the official website of any internet service provider.</p></div></div></div></div></section>'''
indep = indep.replace('<div class="wrap grid2">', '<div class="wrap grid2" style="display:grid">', 1)

how_work = f'''<section><div class="wrap"><div class="center rv"><span class="eyebrow">How we work</span><h2>Honest guidance, <span class="grad">simple rules.</span></h2><p class="sub">Four promises behind every conversation.</p></div><div class="bento">
<div class="card rv" style="--d:0"><div class="icb">{I("compass")}</div><h3>Independent</h3><p>We are not tied to any provider, so we can talk through your options openly and compare them side by side.</p></div>
<div class="card rv" style="--d:1"><div class="icb">{I("ban")}</div><h3>No made-up promises</h3><p>No invented prices or guarantees. Provider pricing is disclosed before you enroll.</p></div>
<div class="card rv" style="--d:2"><div class="icb">{I("id")}</div><h3>We identify ourselves</h3><p>Every call starts with who we are and that we are an independent service.</p></div>
<div class="card rv" style="--d:3"><div class="icb">{I("shield")}</div><h3>Consent first</h3><p>We contact you only with your permission, and you can opt out at any time by telling us to stop.</p></div></div></div></section>'''

steps = f'''<section id="how"><div class="wrap"><div class="center rv"><span class="eyebrow">How it works</span><h2>From address to <span class="grad">connected.</span></h2><p class="sub">Three simple steps.</p></div>
<div class="grid steps">
<div class="card rv" style="--d:0"><div class="num">1</div><h3>Share your location</h3><p>Call us or send your address so we can see what serves your area.</p></div>
<div class="card rv" style="--d:1"><div class="num">2</div><h3>Explore your options</h3><p>A specialist walks you through the providers and technologies available at your address.</p></div>
<div class="card rv" style="--d:2"><div class="num">3</div><h3>Get connected</h3><p>If you choose to move ahead, we guide you through enrollment with your chosen provider.</p></div></div></div></section>'''

plans = f'''<section id="plans"><div class="wrap"><div class="center rv"><span class="eyebrow">Internet plans</span><h2>Six ways to get <span class="grad">online.</span></h2><p class="sub">What is available depends on your address. Here is how the main types compare.</p></div><div class="grid">''' + ''.join(
    f'<a class="card rv" style="--d:{i%3};color:inherit" href="{u}"><div class="icb">{I(ic)}</div><h3>{n}</h3><p>{d}</p><p class="best"><strong>Best for:</strong> {b}</p><span class="more">Learn more {I("arrow")}</span></a>' for i, (ic, n, u, d, b) in enumerate(TECHS)) + '</div></div></section>'

radar = '''<div class="radar"><svg viewBox="0 0 300 300"><defs><linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22d3ee" stop-opacity="0"/><stop offset="1" stop-color="#22d3ee" stop-opacity=".7"/></linearGradient></defs>
<circle cx="150" cy="150" r="140" fill="#22d3ee" fill-opacity=".05" stroke="#22d3ee" stroke-opacity=".4"/><circle cx="150" cy="150" r="95" fill="none" stroke="#22d3ee" stroke-opacity=".3"/><circle cx="150" cy="150" r="50" fill="none" stroke="#22d3ee" stroke-opacity=".3"/><path d="M10 150h280M150 10v280" stroke="#22d3ee" stroke-opacity=".2"/>
<path class="sweep" d="M150 150L290 150A140 140 0 0 0 250 51z" fill="url(#sw)"/>
<g fill="#5dffb0"><circle cx="205" cy="100" r="5"/><circle cx="95" cy="190" r="5"/><circle cx="215" cy="205" r="5"/></g>
<svg x="130" y="126" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round"><use href="#i-pin"/></svg></svg></div>'''
why = f'''<section><div class="wrap why"><div class="rv l">{radar}</div><div class="rv r"><span class="eyebrow">Why LocalInternet</span><h2>Options that match <span class="grad">your address.</span></h2>
<p class="sub">Internet availability changes street by street. We check what actually serves you instead of showing one company's offer.</p>
<ul class="ul"><li>{I("check")}Compare more than one provider and technology</li><li>{I("check")}Personal help in plain language from a real person</li><li>{I("check")}Location-based availability, confirmed address by address</li><li>{I("check")}Support from first question through enrollment</li></ul></div></div></section>'''

form = f'''<section id="contact"><div class="wrap formwrap"><div class="rv l"><span class="eyebrow">Check availability</span><h2>See what is <span class="grad">available near you.</span></h2><p class="sub">Send your address and a specialist will confirm your options. Prefer to talk? Call us now.</p><a class="btn lg" href="{TEL}">{I("phone")} {PH}</a></div><div class="rv r">{form_html()}</div></div></section>'''

aud = f'''<section><div class="wrap"><div class="grid"><div class="card rv"><div class="icb">{I("home")}</div><h3>Residential</h3><ul class="ticks"><li>New connections and moves</li><li>Switching providers</li><li>Apartments and houses</li></ul><a class="more" href="residential.html">Home internet {I("arrow")}</a></div><div class="card rv" style="--d:1"><div class="icb">{I("building")}</div><h3>Business</h3><ul class="ticks"><li>Small and growing businesses</li><li>Dedicated and shared options</li><li>Multi-location guidance</li></ul><a class="more" href="business.html">Business internet {I("arrow")}</a></div></div></div></section>'''

band = f'''<section style="padding-block:40px"><div class="wrap"><div class="band rv"><h2>Not sure which internet plan is right for you?</h2><p class="sub">Talk to an independent specialist. Free, friendly and no obligation.</p><div class="cta"><a class="btn lg pulse" style="background:#fff" href="{TEL}">{I("phone")} Call {PH}</a><a class="btn lg ghost" href="#contact">Or check online {I("arrow")}</a></div></div></div></section>'''
faqs = f'''<section id="faq"><div class="wrap" style="max-width:880px"><div class="center rv"><span class="eyebrow">FAQ</span><h2>Questions, <span class="grad">answered.</span></h2><p class="sub">&nbsp;</p></div>{faq_html()}</div></section>'''
page('index.html', 'LocalInternet.online | Independent Internet Advisory', 'Independent help finding internet options at your address. Call (888) 231-6756.', hero + marquee + stats + indep + how_work + steps + plans + why + form + aud + band + faqs)

# ---------- service pages ----------
def svc(fn, t, sub, icon, pts):
    li = ''.join(f'<li>{p}</li>' for p in pts)
    inner(fn, t, sub, icon, f'<h2>What we help with</h2><ul class="ticks">{li}</ul>')
svc('residential.html', 'Residential Internet', 'Independent help choosing home internet at your address.', 'home', ['Compare fiber, cable, 5G home, fixed wireless, DSL and satellite where available', 'Help moving or setting up service at a new address', 'Switching providers with guidance through enrollment', 'Apartments, condos and single-family homes', "Matching speed to your household's streaming, gaming and work-from-home needs"])
svc('business.html', 'Business Internet', 'Independent guidance for small and growing businesses.', 'building', ['Options for offices, retail, restaurants and home-based businesses', 'Dedicated and shared connection types where available', 'Support comparing speed, reliability and provider terms', 'Guidance for multi-location businesses', 'Help through enrollment with your chosen provider'])

T = {'fiber-internet.html': ('Fiber Internet', 'fiber', 'Internet delivered over fiber-optic cable using pulses of light.', ['Very high speeds, often symmetrical (upload matches download)', 'Low latency, great for gaming, video calls and cloud work', 'Reliable performance during busy evening hours'], ['Availability is limited to areas where fiber has been built', 'Installation may require a technician visit'], 'Streaming, gaming, remote work and busy households'),
     'cable-internet.html': ('Cable Internet', 'cable', 'High-speed internet delivered over the same coaxial lines used for cable TV.', ['Widely available in cities and suburbs', 'Strong download speeds for streaming and browsing', 'Often easy to bundle with TV or phone'], ['Upload speeds are usually lower than download', 'Speeds can dip when neighbors share the line at peak times'], 'Everyday households, apartments and families'),
     '5g-home-internet.html': ('5G Home Internet', 'wifi', "Home broadband delivered wirelessly over a provider's 5G cellular network.", ['Simple setup with a gateway you plug in yourself', 'No cable or telephone line needed', 'Growing coverage in many areas'], ['Speeds depend on signal strength at your address', 'Performance can vary with network congestion'], 'Easy setup, renters and those wanting flexibility'),
     'fixed-wireless-internet.html': ('Fixed Wireless Internet', 'tower', 'Broadband delivered by radio signal from a nearby tower to an antenna at your home.', ['Reaches many suburban and semi-rural areas', 'Faster than DSL or satellite in many locations', 'Typically needs a small roof or wall antenna'], ['Needs a clear line of sight to the tower', 'Weather and trees can affect the signal'], 'Suburban and semi-rural addresses'),
     'dsl-internet.html': ('DSL Internet', 'dsl', 'Internet delivered over existing telephone lines.', ['Available in many places without other options', 'Dedicated line to your home, not shared with neighbors', 'Often a lower-cost choice'], ["Speed drops with distance from the provider's equipment", 'Lower top speeds than fiber or cable'], 'Light to moderate use and budget-minded users'),
     'satellite-internet.html': ('Satellite Internet', 'sat', 'Internet delivered through satellites, available almost anywhere with a view of the sky.', ['Coverage in rural and remote locations', 'Useful where no wired option exists', 'Newer low-orbit services offer improved speed and latency'], ['Latency can be higher than wired service', 'Heavy rain or snow can affect the signal', 'Some plans have data limits'], 'Rural, remote and off-grid addresses')}
for fn, (t, ic, d, pros, cons, best) in T.items():
    pl = ''.join(f'<li>{x}</li>' for x in pros); cl = ''.join(f'<li>{x}</li>' for x in cons)
    others = ''.join(f'<li><a href="{k}">{v[0]}</a></li>' for k, v in T.items() if k != fn)
    body = f'<div class="two"><div><h2 style="margin-top:0">About {t}</h2><p>{d} Whether it is available depends on your exact address. We are an independent service, so we walk you through every option we find, not just one provider\'s offer.</p><h2>Advantages</h2><ul class="ticks">{pl}</ul><h2>Things to consider</h2><ul class="ticks">{cl}</ul></div><aside class="facts"><dl><dt>Best for</dt><dd>{best}</dd><dt>Availability</dt><dd>Confirmed address by address</dd><dt>Cost to check</dt><dd>Free</dd></dl><h4 style="margin-top:22px">Other types</h4><ul>{others}</ul></aside></div>'
    inner(fn, t, d, ic, body, 'wide')

inner('about.html', 'About Us', 'An independent advisory service focused on honest, simple internet guidance.', 'compass', f'<h2>Who we are</h2><p>LocalInternet.online is owned and operated by <strong>{OWNER}</strong>. We help people understand and compare the internet options available at their address. {IND}</p><h2>What we do</h2><ul class="ticks"><li>Explain the differences between fiber, cable, 5G, fixed wireless, DSL and satellite</li><li>Check which options serve your address</li><li>Guide you through enrollment if you decide to move ahead</li></ul><h2>What we do not do</h2><ul class="ticks"><li>We do not own or operate any internet network</li><li>We do not install equipment or bill you for internet service</li><li>We do not invent prices, promotions or guarantees</li></ul><p>See our <a href="independence-disclosure.html">Independence Disclosure</a> for full details.</p>')
inner('customer-assistance.html', 'Customer Assistance', 'Questions about your request, a call you received, or your information? We can help.', 'headset', f'<h2>How we can help</h2><ul class="ticks"><li>Questions about an availability request you made</li><li>Updating or deleting your contact information</li><li>Opting out of calls or texts</li><li>Accessibility support</li></ul><h2>Important</h2><p>Because we are an independent service, we cannot see or change your account, bill or service with any internet provider. For those issues, contact your provider directly using the details on your bill.</p><h2>Contact us</h2><p>Phone: <a href="{TEL}">{PH}</a> · Daily 6:30 AM – 11 PM EST<br>Email: <a href="mailto:{EM}">{EM}</a></p>')
inner('enrollment-guidance.html', 'Enrollment Guidance', 'What to expect if you decide to sign up with a provider.', 'handshake', '<h2>Step by step</h2><ul class="ticks"><li><strong>Confirm your address.</strong> We verify which providers serve you.</li><li><strong>Compare options.</strong> Review speeds, terms and what the provider discloses.</li><li><strong>Review the terms.</strong> Check price, contract length, fees and equipment before agreeing.</li><li><strong>Enroll and schedule.</strong> Complete sign-up and installation with the provider you chose.</li></ul><h2>Good to know</h2><ul class="ticks"><li>You are never obligated to enroll</li><li>Your agreement is with the provider, not with us</li><li>Ask for prices and fees in writing before you agree</li></ul>')
inner('faq.html', 'Frequently Asked Questions', 'Straight answers about how we work.', 'spark', faq_html())
page('contact.html', 'Contact | LocalInternet.online', 'Call (888) 231-6756 or check availability online.', phero('Contact Us', 'Call us or send your address and a specialist will confirm your options.', 'phone') + f'<section style="padding-top:30px"><div class="wrap formwrap"><div class="rv l">{form_html()}</div><aside class="facts rv r"><h3>Talk to a person</h3><p style="font:700 1.8rem Space Grotesk;margin:8px 0"><a href="{TEL}">{PH}</a></p><dl><dt>Hours</dt><dd>Daily 6:30 AM – 11 PM EST</dd><dt>Email</dt><dd><a href="mailto:{EM}">{EM}</a></dd></dl>{DISC()}</aside></div></section>')
page('404.html', 'Page not found | LocalInternet.online', 'Page not found.', phero('Page not found', 'The page you wanted does not exist.', 'compass'))

# ---------- legal ----------
def legal(fn, t, icon, intro, key, secs):
    toc = ''.join(f'<li><a href="#s{n}">{h}</a></li>' for n, (h, _) in enumerate(secs, 1))
    def blocks(bs):
        out = ''
        for b in bs:
            if isinstance(b, list): out += '<ul class="ticks">' + ''.join(f'<li>{x}</li>' for x in b) + '</ul>'
            else: out += f'<p>{b}</p>'
        return out
    body = ''.join(f'<section class="ls" id="s{n}"><h2><span>{n:02d}</span>{h}</h2>{blocks(bs)}</section>' for n, (h, bs) in enumerate(secs, 1))
    keyp = ''.join(f'<li>{k}</li>' for k in key)
    addr = f'<br>{ADDRESS}' if ADDRESS else ''
    page(fn, f'{t} | LocalInternet.online', intro,
         phero(t, intro, icon) + f'''<section style="padding-top:30px"><div class="wrap legal-grid"><aside class="toc rv"><h4>On this page</h4><ol>{toc}</ol><div style="margin-top:18px">{IND_BADGE}</div></aside>
<article class="panel legal rv" style="--d:1"><p class="meta">Effective and last updated: <strong>{L.UPDATED}</strong> · Published by <strong>{OWNER}</strong>{addr}</p>{DISC()}<div class="key"><h3>{I("spark")} In short</h3><ul class="ticks">{keyp}</ul><p class="note">This summary is for convenience. The full text below controls.</p></div>{body}
<p class="note">Questions? Call <a href="{TEL}">{PH}</a> or email <a href="mailto:{EM}">{EM}</a>.</p></article></div></section>''')
for fn, (t, icon, intro, key, secs) in L.PAGES.items(): legal(fn, t, icon, intro, key, secs)

# ---------- logo concepts ----------
def lockup(n, dark=True):
    fg = '#ffffff' if dark else '#0b0d1f'; sub = '#9aa3c7' if dark else '#51627a'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 64" width="330" height="64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c5cff"/><stop offset=".55" stop-color="#22d3ee"/><stop offset="1" stop-color="#5dffb0"/></linearGradient></defs><g transform="translate(0 8) scale(1.2)">{MARKS[n][2].replace('#G', '#g')}</g><text x="62" y="35" font-family="Space Grotesk, Arial, sans-serif" font-weight="700" font-size="27" fill="{fg}">LocalInternet<tspan fill="#22d3ee" font-weight="500">.online</tspan></text><text x="63" y="53" font-family="Inter, Arial, sans-serif" font-size="9.500" letter-spacing="2.600" fill="{sub}">INDEPENDENT ADVISORY</text></svg>'''
def icon_svg(n): return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="256" height="256"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c5cff"/><stop offset=".55" stop-color="#22d3ee"/><stop offset="1" stop-color="#5dffb0"/></linearGradient></defs>{MARKS[n][2].replace('#G', '#g')}</svg>'''
import shutil
shutil.rmtree('assets/logos', ignore_errors=True)
os.makedirs('assets/logos')
open('assets/logos/localinternet-icon.svg', 'w').write(icon_svg(1))
open('assets/logos/localinternet-logo-dark.svg', 'w').write(lockup(1, True))
open('assets/logos/localinternet-logo-light.svg', 'w').write(lockup(1, False))

open('assets/favicon.svg', 'w').write(icon_svg(LOGO_N).replace('width="256" height="256"', ''))
PAGES = [p for p in os.listdir('.') if p.endswith('.html') and p != '404.html']
PRIO = {'index.html': ('1.0', 'weekly'), 'contact.html': ('0.9', 'monthly'), 'residential.html': ('0.9', 'monthly'), 'business.html': ('0.9', 'monthly')}
def prio(p):
    if p in PRIO: return PRIO[p]
    if p in LEGAL_FILES: return ('0.3', 'yearly')
    return ('0.7', 'monthly')
LEGAL_FILES = {h for h, _ in LEGAL}
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'<url><loc>{canon(p)}</loc><lastmod>{TODAY}</lastmod><changefreq>{prio(p)[1]}</changefreq><priority>{prio(p)[0]}</priority></url>\n' for p in sorted(PAGES, key=lambda x: (x != 'index.html', x))) + '</urlset>\n')
open('robots.txt', 'w').write("""# robots.txt for https://localinternet.online
# Google Ads crawlers ignore the wildcard group, so they are named explicitly.
User-agent: AdsBot-Google
Allow: /

User-agent: AdsBot-Google-Mobile
Allow: /

User-agent: Mediapartners-Google
Allow: /

User-agent: Googlebot
Allow: /

User-agent: Googlebot-Image
Allow: /

User-agent: Bingbot
Allow: /

User-agent: *
Allow: /
Disallow: /tools/
Disallow: /404.html

Sitemap: https://localinternet.online/sitemap.xml
""")
open('humans.txt', 'w').write(f"/* TEAM */\nOwner: {OWNER}\nSite: LocalInternet.online\nLocation: Manteca, California, USA\n\n/* SITE */\nLast update: {TODAY}\nStandards: HTML5, CSS3, WCAG 2.1 AA (goal)\n")
os.makedirs('.well-known', exist_ok=True)
open('.well-known/security.txt', 'w').write(f"Contact: mailto:{EM}\nExpires: 2027-11-19T00:00:00.000Z\nPreferred-Languages: en\nCanonical: {SITE_URL}/.well-known/security.txt\n")
open('site.webmanifest', 'w').write(json.dumps({'name': 'LocalInternet.online', 'short_name': 'LocalInternet', 'description': 'Independent internet advisory service.', 'start_url': '/', 'scope': '/', 'display': 'standalone', 'background_color': '#05060f', 'theme_color': '#05060f', 'lang': 'en-US',
    'icons': [{'src': '/assets/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/assets/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}, {'src': '/assets/favicon.svg', 'sizes': 'any', 'type': 'image/svg+xml'}]}, indent=1))
def _mk(n, sz): return MARKS[n][2].replace('#G', '#g')
_defs = '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c5cff"/><stop offset=".55" stop-color="#22d3ee"/><stop offset="1" stop-color="#5dffb0"/></linearGradient><radialGradient id="b1"><stop offset="0" stop-color="#7c5cff" stop-opacity=".55"/><stop offset="1" stop-color="#7c5cff" stop-opacity="0"/></radialGradient><radialGradient id="b2"><stop offset="0" stop-color="#22d3ee" stop-opacity=".45"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient></defs>'
open('assets/og-image.svg', 'w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">{_defs}<rect width="1200" height="630" fill="#05060f"/><circle cx="180" cy="80" r="420" fill="url(#b1)"/><circle cx="1080" cy="560" r="440" fill="url(#b2)"/>
<g transform="translate(80 90) scale(3.2)">{_mk(1, 0)}</g><text x="80" y="330" font-family="Helvetica, Arial, sans-serif" font-weight="700" font-size="78" fill="#ffffff">LocalInternet<tspan fill="#22d3ee" font-weight="400">.online</tspan></text>
<text x="80" y="410" font-family="Helvetica, Arial, sans-serif" font-weight="700" font-size="48" fill="#cfd6f7">Better internet starts closer.</text><text x="80" y="480" font-family="Helvetica, Arial, sans-serif" font-size="30" fill="#9aa3c7">Independent support · Not an ISP · No provider affiliations</text>
<rect x="80" y="520" width="440" height="64" rx="32" fill="url(#g)"/><text x="300" y="562" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-weight="700" font-size="30" fill="#05060f">Call (888) 231-6756</text></svg>''')
open('assets/app-icon.svg', 'w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">{_defs}<rect width="512" height="512" fill="#0b0d1f"/><circle cx="256" cy="256" r="230" fill="url(#b1)"/><g transform="translate(96 96) scale(8)">{_mk(1, 0)}</g></svg>''')

def minify_css(t):
    t = re.sub(r'/\*.*?\*/', '', t, flags=re.S)
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r' ?([{};,>]) ?', r'\1', t)
    return t.replace(';}', '}')
open('assets/style.min.css', 'w').write(minify_css(open('assets/style.css').read() + open('assets/responsive.css').read()))
open('.htaccess', 'w').write("""# Compression and caching (Apache)
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/xml
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/css "access plus 1 year"
ExpiresByType application/javascript "access plus 1 year"
ExpiresByType image/svg+xml "access plus 1 year"
ExpiresByType text/html "access plus 10 minutes"
</IfModule>
ErrorDocument 404 /404.html
""")
open('_headers', 'w').write("/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/*.html\n  Cache-Control: public, max-age=600\n")
