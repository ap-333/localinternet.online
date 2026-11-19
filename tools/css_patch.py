"""One-off patch applied to assets/style.css for performance and new components."""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
c = open('assets/style.css').read()
if '@view-transition' in c:
    raise SystemExit('already patched')
for a, b in [
    ("backdrop-filter:blur(10px);overflow:hidden;transition:transform .5s var(--ease),border-color", "overflow:hidden;transition:transform .5s var(--ease),border-color"),
    ("transition:opacity 1s var(--ease) calc(var(--d,0)*90ms),transform 1s var(--ease) calc(var(--d,0)*90ms),filter 1s var(--ease) calc(var(--d,0)*90ms)}", "transition:opacity .9s var(--ease) calc(var(--d,0)*80ms),transform .9s var(--ease) calc(var(--d,0)*80ms);will-change:opacity,transform}"),
    ("opacity:1;transform:none;filter:none}\n.js .rv.l", "opacity:1;transform:none;will-change:auto}\n.js .rv.l"),
    ("transform:translateY(34px);filter:blur(6px);", "transform:translateY(30px);"),
    ("animation:pg .8s var(--ease) both}", "}"),
    ("filter:blur(70px);opacity:.55;z-index:-1;animation:drift 14s ease-in-out infinite}", "filter:blur(70px);opacity:.55;z-index:-1;animation:drift 14s ease-in-out infinite;will-change:transform}"),
]:
    if a not in c:
        print('MISSING', a[:60])
    c = c.replace(a, b)
c += '''
@view-transition{navigation:auto}
header.site{view-transition-name:hdr}
::view-transition-old(root){animation:vtout .25s ease both}::view-transition-new(root){animation:vtin .4s cubic-bezier(.2,.7,.2,1) both}
@keyframes vtout{to{opacity:0}}@keyframes vtin{from{opacity:0;transform:translateY(10px)}}
@supports not (view-transition-name:a){body{animation:pg .6s ease both}}
main>section:not(.hero):not(.phero){content-visibility:auto;contain-intrinsic-size:auto 640px}
.off,.off *{animation-play-state:paused!important}
.legal-grid{display:grid;grid-template-columns:270px minmax(0,1fr);gap:36px;align-items:start}
.toc{position:sticky;top:100px;background:var(--glass);border:1px solid var(--line);border-radius:22px;padding:22px;max-height:calc(100vh - 130px);overflow:auto}
.toc h4{font-size:.8rem;text-transform:uppercase;letter-spacing:.12em;color:var(--c);margin-bottom:10px}.toc ol{margin:0;padding-left:20px;font-size:.88rem}.toc li{margin:6px 0}.toc a{color:#b9c2e8}.toc a:hover{color:#fff}
.legal-grid .legal{max-width:none;margin:0}.meta{font-size:.88rem;color:var(--mut)}
.key{background:linear-gradient(135deg,#22d3ee14,#7c5cff14);border:1px solid var(--line);border-radius:20px;padding:20px 24px;margin:18px 0 8px}.key h3{display:flex;gap:8px;align-items:center;font-size:1.1rem;margin-bottom:6px}.key .ticks{margin:8px 0}
.ls{padding:0;content-visibility:auto;contain-intrinsic-size:auto 300px}.ls h2{display:flex;gap:14px;align-items:baseline;font-size:1.4rem;margin:36px 0 10px;padding-top:14px;border-top:1px solid var(--line)}.ls h2 span{font:600 .8rem Inter;color:var(--c);letter-spacing:.1em}
.ls ul{margin:8px 0 14px}.ls strong{color:#fff}
.lg{display:grid;gap:12px;margin:16px 0}.lgd,.lgl{border-radius:16px;padding:20px;display:grid;place-items:center}.lgd{background:#0b0d1f;border:1px solid var(--line)}.lgl{background:#fff}
.lgi{display:flex;gap:12px;align-items:center;flex-wrap:wrap}.ib{display:grid;place-items:center;width:84px;height:84px;border-radius:22px;border:1px solid var(--line)}.ib.sm{width:44px;height:44px;border-radius:12px}
code{background:#ffffff14;padding:2px 6px;border-radius:6px;font-size:.82rem}
@media(max-width:900px){.legal-grid{grid-template-columns:1fr}.toc{position:static;max-height:none}}
@media print{body:before,body:after,.topbar,header.site,.callbar,.cookie,.toc,footer .cols{display:none}body{background:#fff;color:#000}.panel,.key{background:none;border-color:#999}.ls strong,.ls h2,p,li{color:#000!important}}
'''
open('assets/style.css', 'w').write(c)
print('patched')
