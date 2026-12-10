"""Build a driver profile page (DriverX.dc.html) from Jolpica data (stats.py) + hand-written spec (driver_specs.py)."""
import datetime, html, json, sys
sys.path.insert(0, '/home/claude/drivers')
from stats import stats
from driver_specs import SPECS
OUT = '/mnt/user-data/outputs/artifacts/dd3fceac-de2c-4d5c-8fae-5b86cff61e2e/project/'
BLOBS = json.load(open('/home/claude/drivers/blobs.json'))  # image file -> canvas upload path
E = lambda s: html.escape(str(s), quote=False)
TEAMCOL = {'McLaren': '#FF8A1F', 'Mercedes': '#1FC7B0', 'Ferrari': '#DC2B31', 'Benetton': '#39A845', 'Jordan': '#2E8B57', 'March': '#9AA0A6',
           'March-Ford': '#9AA0A6', 'BRM': '#4F7F4F', 'Brabham': '#2B5BA8', 'Brabham-Alfa Romeo': '#2B5BA8', 'Brabham-Ford': '#2B5BA8'}
GOLD, GOLDBG = '#B8860B', '#FFF8E1'
CARD = 'background: #ffffff; border-radius: 20px; padding: 24px; box-shadow: 0 2px 12px rgba(0,0,0,0.04)'
H2 = 'margin: 0 0 12px; font-size: 13px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #6e6e73'
TH = 'font-size: 12px; font-weight: 600; color: #6e6e73; padding: 8px 10px; border-bottom: 1px solid #d2d2d7'
TD = 'padding: 9px 10px; border-bottom: 1px solid #f0f0f2; font-size: 15px'
MONTHS = 'January February March April May June July August September October November December'.split()
TROPHY = '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" style="flex: none"><path d="M7 3h10v3h3v2a4 4 0 0 1-4 4h-.3A5 5 0 0 1 13 14.9V18h3v3H8v-3h3v-3.1A5 5 0 0 1 8.3 12H8a4 4 0 0 1-4-4V6h3V3zm0 5H6a2 2 0 0 0 1 1.7V8zm10 0v1.7A2 2 0 0 0 18 8h-1z" fill="#D4A017"/></svg>'

def ordinal(n):
    n = int(n); return f'{n}{"th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")}'
def fdate(d):
    d = datetime.date.fromisoformat(d); return f'{d.day} {MONTHS[d.month-1]} {d.year}'
def row(k, v):
    return f'<div style="display: flex; justify-content: space-between; gap: 12px; padding: 9px 0; border-bottom: 1px solid #e8e8ed; font-size: 14px"><span style="color: #6e6e73">{k}</span><span style="font-weight: 600; text-align: right">{v}</span></div>'
def tile(n, label, gold=False):
    bg = GOLDBG if gold else '#f5f5f7'
    return f'<div style="background: {bg}; border-radius: 14px; padding: 14px 16px"><p style="margin: 0; font-size: 26px; font-weight: 700; letter-spacing: -0.02em; font-variant-numeric: tabular-nums{"; color: " + GOLD if gold else ""}">{n}</p><p style="margin: 2px 0 0; font-size: 13px; color: #6e6e73">{label}</p></div>'
def tl(items):
    li = ''
    for y, t, sub in items:
        s = f'<span style="display: block; font-size: 13px; color: #6e6e73">{sub}</span>' if sub else ''
        li += f'<li style="display: grid; grid-template-columns: 56px minmax(0, 1fr); gap: 12px; padding: 8px 0; border-bottom: 1px solid #f0f0f2"><span style="font-size: 14px; font-weight: 700; color: #1d1d1f">{y}</span><span style="font-size: 15px">{t}{s}</span></li>'
    return f'<ul style="list-style: none; margin: 0; padding: 0">{li}</ul>'
def fmtpts(p):
    p = float(p); return f'{p:g}'

def build(key):
    sp = SPECS[key]; st = stats(sp['id']); info = st['info']
    name = f"{info['givenName']} {info['familyName']}"
    titles = [s['y'] for s in st['seasons'] if s['pos'] == '1' and s['y'] != sp.get('open_season')]
    col = sp['color']
    # ---- left card
    if titles:
        chips = ''.join(f'<span style="display: inline-block; padding: 3px 8px; border-radius: 8px; background: #ffffff; border: 1px solid #EBD38A; font-size: 12px; font-weight: 700; color: {GOLD}; font-variant-numeric: tabular-nums">{y}</span>' for y in titles)
        banner = (f'<div style="margin: 14px 4px 0; padding: 12px 14px; border-radius: 14px; background: linear-gradient(135deg, #FFF4CC, #FFE8A3)">'
                  f'<p style="margin: 0; display: flex; align-items: center; gap: 8px; font-size: 17px; font-weight: 800; color: #7A5A00; letter-spacing: -0.01em">'
                  f'<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10v3h3v2a4 4 0 0 1-4 4h-.3A5 5 0 0 1 13 14.9V18h3v3H8v-3h3v-3.1A5 5 0 0 1 8.3 12H8a4 4 0 0 1-4-4V6h3V3zm0 5H6a2 2 0 0 0 1 1.7V8zm10 0v1.7A2 2 0 0 0 18 8h-1z" fill="#C9930A"/></svg>'
                  f'{len(titles)}× World Champion</p><div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px">{chips}</div></div>')
    else:
        banner = ''
    rows = ''.join(row(k, v) for k, v in sp['facts'])
    sig = ''
    if sp.get('signature'):
        f, h = sp['signature']
        sig = f'<div style="padding: 14px 0 4px"><span style="display: block; font-size: 14px; color: #6e6e73; margin-bottom: 6px">Signature</span><img src="{BLOBS[f]}" alt="{E(name)}&#39;s signature" style="display: block; height: {h}px; max-width: 100%; object-fit: contain; object-position: left center"></div>'
    left = f'''<aside style="flex: 1 1 300px; max-width: 340px; display: flex; flex-direction: column; gap: 16px">
<div style="{CARD}; padding: 16px">
<div style="aspect-ratio: 4 / 5; border-radius: 14px; background: #f5f5f7; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px; color: #6e6e73">
<span style="width: 96px; height: 96px; border-radius: 50%; background: {col}; color: {sp.get("ink", "#ffffff")}; display: flex; align-items: center; justify-content: center; font-size: 30px; font-weight: 800">{sp["code"]}</span>
</div>
<h1 style="margin: 16px 4px 2px; font-size: 32px; line-height: 1.1; letter-spacing: -0.03em">{E(name)}</h1>
<p style="margin: 0 4px; font-size: 15px; color: #6e6e73">{sp["sub"]}</p>
{banner}
<div style="margin: 12px 4px 0">{rows}{sig}</div>
</div>
</aside>'''
    # ---- numbers
    nums = [(len(titles), 'World titles', True)] if titles else []
    nums += [(st['starts'], 'Grands Prix', False), (st['wins'], 'Wins', False), (st['pods'], 'Podiums', False), (st['poles'], 'Pole positions', False), (fmtpts(st['pts']), 'Points', False)]
    if not titles: nums.append((st['dnf'], 'DNFs', False))
    numbers = ''.join(tile(n, l, g) for n, l, g in nums)
    # ---- seasons table
    trs = ''
    for s in reversed(st['seasons']):
        champ = s['pos'] == '1' and s['y'] in titles
        teams = ''.join(f'<span style="display: inline-flex; align-items: center; gap: 8px; margin-right: 10px"><span style="width: 10px; height: 10px; border-radius: 50%; background: {TEAMCOL.get(t.strip(), "#9AA0A6")}"></span>{E(t.strip())}</span>' for t in s['team'].split(','))
        if champ: pos = f'<span style="display: inline-flex; align-items: center; gap: 5px; font-weight: 700; color: {GOLD}">{TROPHY}Champion</span>'
        elif s['pos'] == 'D': pos = 'DSQ†'
        elif s['pos'] in ('-', None, ''): pos = '—'
        else: pos = ordinal(s['pos']) + ('*' if s['y'] == sp.get('open_season') else '')
        bg = f'; background: {GOLDBG}' if champ else ''
        trs += (f'<tr style="{bg[2:]}"><td style="{TD}; font-weight: 600">{s["y"]}</td><td style="{TD}">{teams}</td><td style="{TD}; text-align: right; white-space: nowrap">{pos}</td>'
                f'<td style="{TD}; text-align: right; font-weight: 700; font-variant-numeric: tabular-nums">{fmtpts(s["pts"])}</td><td style="{TD}; text-align: right">{s["wins"]}</td><td style="{TD}; text-align: right">{s["pods"]}</td></tr>')
    notes = ''.join(f'<p style="margin: 6px 0 0; font-size: 13px; color: #6e6e73">{n}</p>' for n in sp.get('table_notes', []))
    th = lambda t, a='right': f'<th style="text-align: {a}; {TH}">{t}</th>'
    seasons = f'''<section style="{CARD}">
<h2 style="{H2}">Formula 1 seasons</h2>
<div style="overflow-x: auto"><table>
<thead><tr>{th("Season","left")}{th("Team","left")}{th("Pos")}{th("Pts")}{th("Wins")}{th("Podiums")}</tr></thead>
<tbody>{trs}</tbody></table></div>
{notes}
</section>'''
    if sp.get('helmet'):
        hf, halt, hcap = sp['helmet']
        helmet_card = f'''<section style="flex: 1 1 300px; {CARD}; display: flex; flex-direction: column; box-sizing: border-box">
<h2 style="{H2}">Helmet</h2>
<img src="{BLOBS[hf]}" alt="{E(halt)}" style="display: block; width: 100%; aspect-ratio: 1 / 1; object-fit: cover; border-radius: 14px">
<p style="margin: auto 0 0; padding-top: 8px; font-size: 12px; line-height: 1.4; color: #6e6e73">{hcap}</p>
</section>'''
    else:
        helmet_card = ''
    main = f'''<main style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 20px">
<section style="{CARD}">
<h2 style="{H2}">Profile</h2>
<p style="margin: 0; font-size: 17px; line-height: 1.55">{sp["profile"]}</p>
<p style="margin: 12px 0 0; font-size: 14px"><a href="{sp["wiki"]}">Read more on Wikipedia ›</a></p>
</section>

<section style="{CARD}">
<h2 style="{H2}">Career in numbers</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px">{numbers}</div>
{''.join(f'<p style="margin: 10px 0 0; font-size: 13px; color: #6e6e73">{n}</p>' for n in sp.get('number_notes', []))}
</section>

{seasons}
</main>'''
    bottom = f'''<div style="display: flex; gap: 24px; flex-wrap: wrap; align-items: stretch; margin-top: 20px">
{helmet_card}
<div style="flex: 999 1 560px; min-width: 0; display: flex; gap: 20px; flex-wrap: wrap">
<section style="{CARD}; flex: 1 1 300px">
<h2 style="{H2}">{sp.get("junior_title", "Junior career")}</h2>
{tl(sp["junior"])}
</section>
<section style="{CARD}; flex: 1 1 300px">
<h2 style="{H2}">F1 highlights</h2>
{tl(sp["highlights"])}
</section>
</div>
</div>'''
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{E(name)} — Driver profile</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#fbfbfd}}
a{{color:#0066cc;text-decoration:none}}a:hover{{color:#004499}}
table{{border-collapse:collapse;width:100%}}
</style>
</helmet>
<div style="font-family: Inter, -apple-system, system-ui, sans-serif; color: #1d1d1f; background: #fbfbfd; padding-bottom: 56px">
<header style="background: rgba(251,251,253,0.92); border-bottom: 1px solid #e5e5ea">
<nav aria-label="Main" style="max-width: 1100px; margin: 0 auto; padding: 0 22px; min-height: 52px; display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap">
<a href="Main.dc.html" style="font-weight: 700; font-size: 17px; color: #1d1d1f; letter-spacing: -0.02em">Pit Lane Archive</a>
<div style="display: flex; gap: 24px; font-size: 14px; flex-wrap: wrap"><a href="Main.dc.html" style="color: #424245">Seasons</a><a href="Main.dc.html" style="color: #424245">Grand Prix</a><a href="Main.dc.html" style="color: #1d1d1f; font-weight: 600">Drivers</a><a href="Main.dc.html" style="color: #424245">Teams</a></div>
</nav>
</header>
<div style="max-width: 1100px; margin: 0 auto; padding: 28px 22px 0">
<p style="margin: 0 0 20px; font-size: 13px; color: #6e6e73"><a href="Main.dc.html">Drivers</a> › {info["familyName"][0]} › {E(name)}</p>
<div style="display: flex; gap: 24px; flex-wrap: wrap; align-items: flex-start">

{left}

{main}
</div>
{bottom}
</div>
<footer style="max-width: 1100px; margin: 40px auto 0; padding: 20px 22px 0; border-top: 1px solid #e5e5ea; font-size: 12px; color: #6e6e73">{sp["footer"]} Not affiliated with Formula 1.</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{sp.get("height", 1600)}}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''
    open(OUT + sp['file'] + '.dc.html', 'w', encoding='utf-8').write(page)
    print(sp['file'], len(page), {k: st[k] for k in ('starts', 'wins', 'pods', 'poles', 'pts', 'dnf')}, 'titles', titles)

if __name__ == '__main__':
    for k in sys.argv[1:] or SPECS: build(k)
