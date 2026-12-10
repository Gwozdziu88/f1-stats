"""Build a circuit page (TrackX.dc.html): Jolpica history (tracks/<id>.json) + hand-written spec (track_specs.py).
Live weather (Open-Meteo) and the map (OpenStreetMap) only run on the website; the canvas shows placeholders."""
import html, json, sys
from collections import Counter
sys.path.insert(0, '/home/claude/drivers'); sys.path.insert(0, '/home/claude/teams'); sys.path.insert(0, '/home/claude/tracks')
from gen_driver import CARD, H2, row, tile, tl, OUT
from gen_team import ranked
from track_specs import SPECS
E = lambda s: html.escape(str(s), quote=False)
nm = lambda d: f"{d['givenName']} {d['familyName']}"


def tstats(cid):
    D = json.load(open(f'/home/claude/tracks/{cid}.json'))
    races = sorted(D['races'], key=lambda r: int(r['season']))
    allr = {r['season']: r for r in D['all']}
    W = Counter(nm(r['Results'][0]['Driver']) for r in races)
    T = Counter(r['Results'][0]['Constructor']['name'] for r in races)
    P = Counter(nm(x['Driver']) for r in allr.values() for x in r['Results'] if x['grid'] == '1')
    top = lambda c: [(k, v) for k, v in c.most_common() if v >= c.most_common(8)[-1][1]][:8]
    return dict(info=D['info'], n=len(races), first=races[0]['season'], last=races[-1]['season'], winners=len(W),
                topw=top(W), topt=top(T), topp=top(P),
                recent=[(r['season'], nm(r['Results'][0]['Driver']), r['Results'][0]['Constructor']['name']) for r in reversed(races[-10:])])


def build(key):
    sp = SPECS[key]; t = tstats(sp['id']); lat, lon = t['info']['Location']['lat'], t['info']['Location']['long']
    if sp.get('map'):
        src, alt, cred = sp['map']
        mapbox = (f'<div style="border-radius: 14px; background: #f5f5f7; padding: 10px"><img src="{src}" alt="{E(alt)}" style="display: block; width: 100%; height: auto"></div>'
                  f'<p style="margin: 6px 4px 0; font-size: 12px; color: #6e6e73">{cred}</p>')
    else:
        mapbox = '<div style="aspect-ratio: 2 / 1; border-radius: 14px; background: #f5f5f7; display: flex; align-items: center; justify-content: center; color: #86868b; font-size: 15px">Track map to come</div>'
    left = f'''<aside style="flex: 1 1 340px; max-width: 420px; display: flex; flex-direction: column; gap: 16px">
<div style="{CARD}; padding: 16px">
{mapbox}
<h1 style="margin: 16px 4px 2px; font-size: 30px; line-height: 1.1; letter-spacing: -0.03em">{E(sp["name"])}</h1>
<p style="margin: 0 4px; font-size: 15px; color: #6e6e73">{sp["sub"]}</p>
<div style="margin: 12px 4px 0">{''.join(row(k, v) for k, v in sp['facts'])}</div>
<p style="margin: 14px 4px 0"><a href="{sp["site"]}" style="display: inline-block; padding: 9px 14px; border-radius: 10px; background: {sp["color"]}; color: #ffffff; font-weight: 600; font-size: 14px">Official website ›</a></p>
</div>
</aside>'''
    (w1, wn) = t['topw'][0]; (tm, tn) = t['topt'][0]; (p1, pn) = t['topp'][0]
    lead = lambda lst: ' & '.join(n.split()[-1] for n, v in lst if v == lst[0][1])
    nums = [(t['n'], 'Grands Prix', False), (t['winners'], 'Different winners', False), (t['first'], 'First Grand Prix', False),
            (wn, f'Most wins: {lead(t["topw"])}', False), (tn, f'Most wins: {tm}', False), (pn, f'Most poles: {lead(t["topp"])}', False)]
    numbers = ''.join(tile(n, l, g) for n, l, g in nums)
    W = 'font-size: 13px; color: #6e6e73'
    if sp.get('webcam'):
        wf, wcap = sp['webcam']
        webcam = (f'<div style="flex: 2 1 320px; border-radius: 14px; overflow: hidden; background: #f5f5f7; display: flex; flex-direction: column">'
                  f'<div data-webcam="{wf}" style="flex: 1; min-height: 220px; display: flex; align-items: center; justify-content: center; color: #86868b; font-size: 15px; text-align: center; padding: 20px">'
                  f'Webcam timelapse of today<br>(loads on the website)</div>'
                  f'<p style="margin: 0; padding: 8px 12px; font-size: 12px; color: #6e6e73">Webcam: {wcap} · today’s timelapse</p></div>')
    else:
        webcam = ''
    now = f'''<section style="{CARD}">
<h2 style="{H2}">Right now at {E(sp["short"])}</h2>
<div style="display: flex; gap: 16px; flex-wrap: wrap">
<div style="flex: 1 1 220px; border-radius: 14px; background: #f5f5f7; padding: 16px; box-sizing: border-box" data-weather="{lat},{lon}" data-tz="{sp["tz"]}">
<p style="margin: 0; {W}">Weather at the circuit</p>
<p data-w="temp" style="margin: 6px 0 0; font-size: 40px; font-weight: 700; letter-spacing: -0.02em">–</p>
<p data-w="sky" style="margin: 2px 0 0; font-size: 16px; font-weight: 600">Live weather loads on the website</p>
<p data-w="more" style="margin: 8px 0 0; {W}"></p>
<p data-w="time" style="margin: 2px 0 0; {W}"></p>
<p style="margin: 10px 0 0; font-size: 11px; color: #86868b">Weather: <a href="https://open-meteo.com/">Open-Meteo</a></p>
</div>
{webcam}
</div>
<div style="margin-top: 16px; min-height: 260px; border-radius: 14px; overflow: hidden; background: #f5f5f7" data-osm="{lat},{lon}" data-bbox="{sp["bbox"]}">
<div style="height: 100%; min-height: 260px; display: flex; align-items: center; justify-content: center; color: #86868b; font-size: 15px; text-align: center; padding: 20px">Live map of the circuit<br>(loads on the website)</div>
</div>
<p style="margin: 10px 0 0; {W}">{sp["webcam_note"]}</p>
</section>'''
    main = f'''<main style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 20px">
<section style="{CARD}">
<h2 style="{H2}">Profile</h2>
<p style="margin: 0; font-size: 17px; line-height: 1.55">{sp["profile"]}</p>
<p style="margin: 12px 0 0; font-size: 14px"><a href="{sp["wiki"]}">Read more on Wikipedia ›</a></p>
</section>
{now}
<section style="{CARD}">
<h2 style="{H2}">{E(sp["short"])} in numbers</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px">{numbers}</div>
<p style="margin: 10px 0 0; {W}">World Championship Grands Prix {t["first"]}–{t["last"]}, from Jolpica F1. {sp.get("numbers_note", "")}</p>
</section>
</main>'''
    recent = ''.join(f'<li style="display: grid; grid-template-columns: 48px minmax(0, 1fr); gap: 10px; padding: 8px 0; border-bottom: 1px solid #f0f0f2; font-size: 15px">'
                     f'<span style="color: #6e6e73; font-variant-numeric: tabular-nums">{y}</span><span>{E(d)} <span style="color: #6e6e73; font-size: 13px">{E(c)}</span></span></li>' for y, d, c in t['recent'])
    bottom = f'''<div style="display: flex; gap: 20px; flex-wrap: wrap; align-items: stretch; margin-top: 20px">
<section style="{CARD}; flex: 1 1 300px"><h2 style="{H2}">Recent winners</h2><ul style="list-style: none; margin: 0; padding: 0">{recent}</ul></section>
<section style="{CARD}; flex: 1 1 300px"><h2 style="{H2}">Most wins</h2>{ranked(t["topw"][:6], "wins")}<h2 style="{H2}; margin-top: 18px">Most wins by team</h2>{ranked(t["topt"][:5], "wins")}</section>
<section style="{CARD}; flex: 1 1 300px"><h2 style="{H2}">Records</h2>{tl(sp["records"])}<h2 style="{H2}; margin-top: 18px">Most pole positions</h2>{ranked(t["topp"][:5], "poles")}</section>
</div>
<section style="{CARD}; margin-top: 20px"><h2 style="{H2}">History</h2>{tl(sp["history"])}</section>'''
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{E(sp["name"])} — Track profile</title>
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
</style>
</helmet>
<div style="font-family: Inter, -apple-system, system-ui, sans-serif; color: #1d1d1f; background: #fbfbfd; padding-bottom: 56px">
<header style="background: rgba(251,251,253,0.92); border-bottom: 1px solid #e5e5ea">
<nav aria-label="Main" style="max-width: 1100px; margin: 0 auto; padding: 0 22px; min-height: 52px; display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap">
<a href="Main.dc.html" style="font-weight: 700; font-size: 17px; color: #1d1d1f; letter-spacing: -0.02em">Pit Lane Archive</a>
<div style="display: flex; gap: 24px; font-size: 14px; flex-wrap: wrap"><a href="Main.dc.html" style="color: #424245">Seasons</a><a href="Main.dc.html" style="color: #424245">Grand Prix</a><a href="Main.dc.html" style="color: #424245">Drivers</a><a href="Main.dc.html" style="color: #424245">Teams</a><a href="Main.dc.html" style="color: #1d1d1f; font-weight: 600">Tracks</a></div>
</nav>
</header>
<div style="max-width: 1100px; margin: 0 auto; padding: 28px 22px 0">
<p style="margin: 0 0 20px; font-size: 13px; color: #6e6e73"><a href="Main.dc.html">Tracks</a> › {E(sp["country"])} › {E(sp["short"])}</p>
<div style="display: flex; gap: 24px; flex-wrap: wrap; align-items: flex-start">
{left}
{main}
</div>
{bottom}
</div>
<footer style="max-width: 1100px; margin: 40px auto 0; padding: 20px 22px 0; border-top: 1px solid #e5e5ea; font-size: 12px; color: #6e6e73">{sp["footer"]} Not affiliated with Formula 1 or the circuit.</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{sp.get("height", 2200)}}}}}'>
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
    print(sp['file'], len(page), t['n'], t['winners'], t['topw'][:2], t['topt'][0], t['topp'][0])


if __name__ == '__main__':
    for k in sys.argv[1:] or SPECS: build(k)
