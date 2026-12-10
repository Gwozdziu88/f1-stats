"""Build a team profile page (TeamX.dc.html) from Jolpica data (teams/<id>.json) + hand-written spec (team_specs.py)."""
import html, json, sys
from collections import Counter
sys.path.insert(0, '/home/claude/drivers'); sys.path.insert(0, '/home/claude/teams')
from gen_driver import CARD, H2, TH, TD, GOLD, GOLDBG, TROPHY, ordinal, row, tile, tl, fmtpts, OUT
from team_specs import SPECS
E = lambda s: html.escape(str(s), quote=False)
NOSTART = {'Did not start', 'Did not qualify', 'Did not prequalify', 'Withdrew'}

def tstats(cid):
    D = json.load(open(f'/home/claude/teams/{cid}.json'))
    # Indianapolis 500 (1950-60) counted for the drivers' title only: left out of team totals
    races = sorted((r for r in D['results'] if 'Indianapolis' not in r['raceName']), key=lambda r: (int(r['season']), int(r['round'])))
    started = [r for r in races if any(x['positionText'] not in ('W', 'F', 'E') and x['status'] not in NOSTART for x in r['Results'])]
    win = lambda r: any(x['position'] == '1' for x in r['Results'])
    # podium places held by the team's cars; a shared drive (two drivers, one car) counts once
    podn = lambda rs: sum(len({x['position'] for x in r['Results'] if x['position'] in ('1', '2', '3')}) for r in rs)
    champs = {sl['season']: sl['DriverStandings'][0] for sl in D['champions']
              if any(c['constructorId'] == cid for c in sl['DriverStandings'][0]['Constructors'])}
    nm = lambda d: f"{d['givenName']} {d['familyName']}"
    wins_by, starts_by, names = Counter(), Counter(), {}
    for r in races:
        for x in r['Results']:
            k = x['Driver']['driverId']; names[k] = nm(x['Driver']); starts_by[k] += 1
            if x['position'] == '1': wins_by[k] += 1
    seasons = []
    for y in sorted({r['season'] for r in races}, key=int):
        rs = [r for r in races if r['season'] == y]; st = D['standings'].get(y)
        cnt = Counter(x['Driver']['driverId'] for r in rs for x in r['Results'])
        seasons.append(dict(y=y, races=len(rs), pos=st['positionText'] if st else None, pts=st['points'] if st else None,
                            wins=sum(map(win, rs)), pods=podn(rs), drivers=[names[k] for k, _ in cnt.most_common()],
                            champ=nm(champs[y]['Driver']) if y in champs else None))
    return dict(info=D['info'], starts=len(started), wins=sum(map(win, races)), pods=podn(races),
                poles=sum(1 for r in races if any(x['grid'] == '1' for x in r['Results'])),
                onetwo=sum(1 for r in races if {'1', '2'} <= {x['position'] for x in r['Results']}),
                ndrivers=len(starts_by), seasons=seasons,
                ctitles=[s['y'] for s in seasons if s['pos'] == '1'], dtitles=[(y, nm(c['Driver'])) for y, c in sorted(champs.items())],
                topwins=[(names[k], n) for k, n in wins_by.most_common(10)], topstarts=[(names[k], n) for k, n in starts_by.most_common(10)])

def chips(years):
    return ''.join(f'<span style="display: inline-block; padding: 3px 8px; border-radius: 8px; background: #ffffff; border: 1px solid #EBD38A; font-size: 12px; font-weight: 700; color: {GOLD}; font-variant-numeric: tabular-nums">{y}</span>' for y in years)

def banner(n, label, years):
    return (f'<div style="margin: 14px 4px 0; padding: 12px 14px; border-radius: 14px; background: linear-gradient(135deg, #FFF4CC, #FFE8A3)">'
            f'<p style="margin: 0; display: flex; align-items: center; gap: 8px; font-size: 17px; font-weight: 800; color: #7A5A00; letter-spacing: -0.01em">'
            f'<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h10v3h3v2a4 4 0 0 1-4 4h-.3A5 5 0 0 1 13 14.9V18h3v3H8v-3h3v-3.1A5 5 0 0 1 8.3 12H8a4 4 0 0 1-4-4V6h3V3zm0 5H6a2 2 0 0 0 1 1.7V8zm10 0v1.7A2 2 0 0 0 18 8h-1z" fill="#C9930A"/></svg>'
            f'{n}× {label}</p><div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px">{chips(years)}</div></div>')

def ranked(items, unit):
    li = ''.join(f'<li style="display: grid; grid-template-columns: 28px minmax(0, 1fr) auto; gap: 10px; padding: 8px 0; border-bottom: 1px solid #f0f0f2; font-size: 15px">'
                 f'<span style="color: #6e6e73; font-variant-numeric: tabular-nums">{i}</span><span>{E(n)}</span><span style="font-weight: 700; font-variant-numeric: tabular-nums">{v} <span style="font-weight: 400; color: #6e6e73; font-size: 13px">{unit}</span></span></li>'
                 for i, (n, v) in enumerate(items, 1))
    return f'<ul style="list-style: none; margin: 0; padding: 0">{li}</ul>'

def build(key):
    sp = SPECS[key]; t = tstats(sp['id']); col = sp['color']
    ct, dt = t['ctitles'], t['dtitles']
    rows = ''.join(row(k, v) for k, v in sp['facts'])
    if sp.get('logo'):
        lsrc, lalt, _ = sp['logo']
        logo_box = f'<div style="aspect-ratio: 4 / 3; border-radius: 14px; background: #f5f5f7; display: flex; align-items: center; justify-content: center"><img src="{lsrc}" alt="{E(lalt)}" style="height: 78%; width: auto; display: block"></div>'
    else:
        logo_box = f'<div style="aspect-ratio: 4 / 3; border-radius: 14px; background: {col}; display: flex; align-items: center; justify-content: center"><span style="font-size: 44px; font-weight: 800; letter-spacing: -0.03em; color: #ffffff">{sp["badge"]}</span></div>'
    left = f'''<aside style="flex: 1 1 300px; max-width: 340px; display: flex; flex-direction: column; gap: 16px">
<div style="{CARD}; padding: 16px">
{logo_box}
<h1 style="margin: 16px 4px 2px; font-size: 32px; line-height: 1.1; letter-spacing: -0.03em">{E(sp["name"])}</h1>
<p style="margin: 0 4px; font-size: 15px; color: #6e6e73">{sp["sub"]}</p>
{banner(len(ct), "Constructors’ Champion", ct) if ct else ""}
{banner(len(dt), "Drivers’ Champion", [y for y, _ in dt]) if dt else ""}
<div style="margin: 12px 4px 0">{rows}</div>
</div>
</aside>'''
    nums = [(len(ct), 'Constructors’ titles', True), (len(dt), 'Drivers’ titles', True), (f"{t['starts']:,}", 'Grands Prix', False),
            (t['wins'], 'Wins', False), (t['pods'], 'Podiums', False), (t['poles'], 'Pole positions', False),
            (t['onetwo'], '1-2 finishes', False), (len(t['seasons']), 'Seasons', False), (t['ndrivers'], 'Drivers', False)]
    numbers = ''.join(tile(n, l, g) for n, l, g in nums)
    trs = ''
    for s in reversed(t['seasons']):
        cch = s['pos'] == '1'
        if cch: pos = f'<span style="display: inline-flex; align-items: center; gap: 5px; font-weight: 700; color: {GOLD}">{TROPHY}Champion</span>'
        elif s['pos'] is None: pos = '<span style="color: #aeaeb2">—</span>'
        else: pos = ordinal(s['pos'])
        ds = s['drivers'][:3]
        dr = ', '.join((f'<span style="font-weight: 700; color: {GOLD}">{E(d)}</span>' if d == s['champ'] else E(d)) for d in ds)
        if len(s['drivers']) > 3: dr += f' <span style="color: #6e6e73">+{len(s["drivers"]) - 3}</span>'
        bg = f'background: {GOLDBG}' if cch or s['champ'] else ''
        trs += (f'<tr style="{bg}"><td style="{TD}; font-weight: 600">{s["y"]}</td><td style="{TD}; text-align: right; white-space: nowrap">{pos}</td>'
                f'<td style="{TD}; text-align: right; font-weight: 700; font-variant-numeric: tabular-nums">{fmtpts(s["pts"]) if s["pts"] else "—"}</td>'
                f'<td style="{TD}; text-align: right">{s["wins"]}</td><td style="{TD}; text-align: right">{s["pods"]}</td><td style="{TD}; font-size: 14px">{dr}</td></tr>')
    th = lambda x, a='right': f'<th style="text-align: {a}; {TH}; position: sticky; top: 0; background: #ffffff">{x}</th>'
    seasons = f'''<section style="{CARD}">
<h2 style="{H2}">Formula 1 seasons</h2>
<div style="overflow: auto; max-height: 620px"><table>
<thead><tr>{th("Season","left")}{th("Pos")}{th("Pts")}{th("Wins")}{th("Podiums")}{th("Drivers","left")}</tr></thead>
<tbody>{trs}</tbody></table></div>
<p style="margin: 10px 0 0; font-size: 13px; color: #6e6e73">Pos and Pts are the constructors’ championship, which began in 1958. Drivers: up to three with the most races that year; a name in gold won the drivers’ title.</p>
</section>'''
    main = f'''<main style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 20px">
<section style="{CARD}">
<h2 style="{H2}">Profile</h2>
<p style="margin: 0; font-size: 17px; line-height: 1.55">{sp["profile"]}</p>
<p style="margin: 12px 0 0; font-size: 14px"><a href="{sp["wiki"]}">Read more on Wikipedia ›</a></p>
</section>
<section style="{CARD}">
<h2 style="{H2}">History in numbers</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px">{numbers}</div>
{''.join(f'<p style="margin: 10px 0 0; font-size: 13px; color: #6e6e73">{n}</p>' for n in sp.get('number_notes', []))}
</section>
{seasons}
</main>'''
    cars = sp.get('cars', [])
    slides = ''
    for i, (y, car, note, img, credit) in enumerate(cars):
        if img and img.startswith('getty:'):
            box = (f'<div class="carframe" style="border-radius: 16px; background: #f5f5f7; overflow: hidden; display: flex; align-items: center; justify-content: center">'
                   f'<div data-getty="{img[6:]}" style="text-align: center; color: #86868b; font-size: 15px; padding: 20px">'
                   f'Photo: Getty Images embed<br>(loads on the live site, with photographer credit)</div></div>')
        elif img:
            pic = f'<img src="{img}" alt="Ferrari {E(car)} ({y})" style="display: block; width: 100%; height: 100%; object-fit: cover">'
        else:
            pic = (f'<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; color: #86868b">'
                   f'<svg width="64" height="64" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2v8.6l3.5-3.5 3 3 4-4.5L19 14V7H5zm3 3a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3z" fill="#c7c7cc"/></svg>'
                   f'<span style="font-size: 15px">Photo to come</span></div>')
        cap = f'<span style="display: block; margin-top: 2px; font-size: 12px; color: #86868b">{credit}</span>' if credit else ''
        if not (img and img.startswith('getty:')):
            box = f'<div class="carframe" style="border-radius: 16px; background: #f5f5f7; overflow: hidden">{pic}</div>'
        slides += (f'<sc-if value="{{{{car_{i}}}}}" hint-placeholder-val="{{{{ {"true" if i == len(cars) - 1 else "false"} }}}}">'
                   f'{box}'
                   f'<div class="carcap" style="overflow: hidden"><p style="margin: 14px 0 0; font-size: 22px; font-weight: 700; letter-spacing: -0.02em">{y} · Ferrari {E(car)}</p>'
                   f'<p style="margin: 2px 0 0; font-size: 15px; color: #6e6e73">{note}{cap}</p></div></sc-if>')
    arrow = lambda d, h: (f'<button type="button" onClick="{{{{{h}}}}}" aria-label="{"Previous" if d < 0 else "Next"} car" style="flex: none; width: 40px; height: 40px; border-radius: 50%; border: 1px solid #d2d2d7; background: #ffffff; cursor: pointer; display: flex; align-items: center; justify-content: center; font-family: inherit">'
                          f'<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="{"M15 5l-7 7 7 7" if d < 0 else "M9 5l7 7-7 7"}" fill="none" stroke="#1d1d1f" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>')
    chips_y = ''.join(f'<button type="button" onClick="{{{{pick_{i}}}}}" style="{{{{chip_{i}}}}}">{y}</button>' for i, (y, *_ ) in enumerate(cars))
    specs, rows_l = sp.get('specs', {}), sp.get('spec_rows', [])
    cards = ''
    for i, (y, car, *_ ) in enumerate(cars):
        if y not in specs: continue
        li = ''
        for r, (lab, v) in enumerate(zip(rows_l, specs[y])):
            txt, score = (v if isinstance(v, tuple) else (v, None))
            vstyle = f'{{{{cv_{i}_{r}}}}}' if score is not None else 'font-weight: 600; text-align: right'
            li += (f'<li style="display: grid; grid-template-columns: 96px minmax(0, 1fr); gap: 10px; padding: 7px 0; border-bottom: 1px solid #f0f0f2; font-size: 14px">'
                   f'<span style="color: #6e6e73">{lab}</span><span style="{vstyle}">{txt}</span></li>')
        cards += (f'<sc-if value="{{{{cmp_{i}}}}}" hint-placeholder-val="{{{{ false }}}}"><section style="{CARD}; flex: 1 1 280px; min-width: 0; background: #fbfbfd">'
                  f'<h2 style="{H2}">{y} · {E(car)}</h2><ul style="list-style: none; margin: 0; padding: 0">{li}</ul></section></sc-if>')
    notes_c = ''.join(f'<p style="margin: 6px 0 0; font-size: 13px; color: #6e6e73">{n}</p>' for n in sp.get('spec_notes', []))
    compare = (f'<sc-if value="{{{{cmp_on}}}}" hint-placeholder-val="{{{{ false }}}}"><p style="margin: 16px 0 0; font-size: 14px; color: #6e6e73; text-align: center">'
               f'Pick up to three cars in the years above. Only cars with data can be picked.</p>'
               f'<div style="display: flex; gap: 16px; flex-wrap: wrap; margin-top: 14px">{cards}</div>{notes_c}</sc-if>') if specs else ''
    cbtn = ('<button type="button" onClick="{{cmp_toggle}}" style="{{cmp_btn}}">'
            '<sc-if value="{{cmp_off}}" hint-placeholder-val="{{ true }}">Compare cars</sc-if>'
            '<sc-if value="{{cmp_on}}" hint-placeholder-val="{{ false }}">Done comparing</sc-if></button>') if specs else ''
    gallery = f'''<section style="{CARD}; margin-top: 20px">
<div style="display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 12px"><h2 style="{H2}; margin: 0">Cars through the eras</h2>{cbtn}</div>
{slides}
<div style="display: flex; align-items: center; gap: 12px; margin-top: 16px">
{arrow(-1, "prev")}
<div style="flex: 1; min-width: 0; display: flex; gap: 6px; overflow-x: auto; justify-content: center; flex-wrap: wrap">{chips_y}</div>
{arrow(1, "next")}
</div>
{compare}
</section>''' if cars else ''
    champs = tl([(y, n, '') for y, n in dt])
    bottom = gallery + f'''<div style="display: flex; gap: 20px; flex-wrap: wrap; align-items: stretch; margin-top: 20px">
<section style="{CARD}; flex: 1 1 300px"><h2 style="{H2}">Drivers’ champions</h2>{champs}</section>
<section style="{CARD}; flex: 1 1 300px"><h2 style="{H2}">Most wins</h2>{ranked(t["topwins"], "wins")}</section>
<section style="{CARD}; flex: 1 1 300px"><h2 style="{H2}">Most races</h2>{ranked(t["topstarts"], "races")}</section>
</div>
<section style="{CARD}; margin-top: 20px"><h2 style="{H2}">Highlights</h2>{tl(sp["highlights"])}</section>'''
    ncars = len(cars)
    has = [i for i, c in enumerate(cars) if c[0] in specs]
    scores = {}
    for r in range(len(rows_l)):
        cs = {i: specs[cars[i][0]][r][1] for i in has if isinstance(specs[cars[i][0]][r], tuple)}
        if cs: scores[r] = cs
    sel0, has, scores = json.dumps(has[-3:]), json.dumps(has), json.dumps({str(r): {str(i): v for i, v in d.items()} for r, d in scores.items()})
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{E(sp["name"])} — Team profile</title>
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
.carframe{{aspect-ratio:16/9}}.carcap{{height:92px}}@media (max-width:600px){{.carframe{{aspect-ratio:4/3}}.carcap{{height:136px}}}}
</style>
</helmet>
<div style="font-family: Inter, -apple-system, system-ui, sans-serif; color: #1d1d1f; background: #fbfbfd; padding-bottom: 56px">
<header style="background: rgba(251,251,253,0.92); border-bottom: 1px solid #e5e5ea">
<nav aria-label="Main" style="max-width: 1100px; margin: 0 auto; padding: 0 22px; min-height: 52px; display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap">
<a href="Main.dc.html" style="font-weight: 700; font-size: 17px; color: #1d1d1f; letter-spacing: -0.02em">Pit Lane Archive</a>
<div style="display: flex; gap: 24px; font-size: 14px; flex-wrap: wrap"><a href="Main.dc.html" style="color: #424245">Seasons</a><a href="Main.dc.html" style="color: #424245">Grand Prix</a><a href="Main.dc.html" style="color: #424245">Drivers</a><a href="Main.dc.html" style="color: #1d1d1f; font-weight: 600">Teams</a></div>
</nav>
</header>
<div style="max-width: 1100px; margin: 0 auto; padding: 28px 22px 0">
<p style="margin: 0 0 20px; font-size: 13px; color: #6e6e73"><a href="Main.dc.html">Teams</a> › {E(sp["short"])}</p>
<div style="display: flex; gap: 24px; flex-wrap: wrap; align-items: flex-start">
{left}
{main}
</div>
{bottom}
</div>
<footer style="max-width: 1100px; margin: 40px auto 0; padding: 20px 22px 0; border-top: 1px solid #e5e5ea; font-size: 12px; color: #6e6e73">{sp["footer"]} {sp["logo"][2] + "." if sp.get("logo") else ""} Not affiliated with Formula 1 or any team.</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{sp.get("height", 2400)}}}}}'>
class Component extends DCLogic {{
  constructor(props) {{ super(props); this.state = {{ car: {ncars} - 1, cmp: false, sel: {sel0} }}; }}
  renderVals() {{
    const n = {ncars}, c = this.state.car, cmp = this.state.cmp, sel = this.state.sel, HAS = {has}, SCORES = {scores}, COL = '{col}', v = {{}};
    v.prev = () => this.setState({{ car: (c - 1 + n) % n }});
    v.next = () => this.setState({{ car: (c + 1) % n }});
    v.cmp_on = cmp; v.cmp_off = !cmp;
    v.cmp_toggle = () => this.setState({{ cmp: !cmp }});
    v.cmp_btn = 'padding:8px 14px;border-radius:10px;font-family:inherit;font-size:14px;font-weight:600;cursor:pointer;border:1px solid ' + (cmp ? COL : '#d2d2d7') + ';background:' + (cmp ? COL : '#ffffff') + ';color:' + (cmp ? '#ffffff' : '#1d1d1f');
    for (let i = 0; i < n; i++) {{
      const on = cmp ? sel.includes(i) : i === c, off = cmp && !HAS.includes(i);
      v['car_' + i] = i === c;
      v['cmp_' + i] = cmp && sel.includes(i);
      v['pick_' + i] = () => {{
        if (!cmp) return this.setState({{ car: i }});
        if (!HAS.includes(i)) return;
        if (sel.includes(i)) return this.setState({{ sel: sel.filter(x => x !== i) }});
        if (sel.length < 3) this.setState({{ sel: sel.concat([i]).sort((a, b) => a - b) }});
      }};
      v['chip_' + i] = 'padding:6px 12px;border-radius:10px;font-family:inherit;font-size:14px;font-weight:' + (on ? '700' : '500') + ';font-variant-numeric:tabular-nums;cursor:' + (off ? 'default' : 'pointer') + ';opacity:' + (off ? '0.35' : '1') + ';border:1px solid ' + (on ? COL : '#d2d2d7') + ';background:' + (on ? COL : '#ffffff') + ';color:' + (on ? '#ffffff' : '#424245');
    }}
    Object.keys(SCORES).forEach(r => {{
      const vals = sel.filter(i => SCORES[r][i] != null).map(i => SCORES[r][i]), best = Math.max(...vals);
      HAS.forEach(i => {{ const top = vals.length > 1 && SCORES[r][i] === best; v['cv_' + i + '_' + r] = 'text-align:right;font-weight:' + (top ? '800' : '600') + ';color:' + (top ? COL : '#1d1d1f'); }});
    }});
    return v;
  }}
}}
</script>
</body>
</html>
'''
    open(OUT + sp['file'] + '.dc.html', 'w', encoding='utf-8').write(page)
    print(sp['file'], len(page), {k: t[k] for k in ('starts', 'wins', 'pods', 'poles', 'onetwo', 'ndrivers')}, len(ct), len(dt))

if __name__ == '__main__':
    for k in sys.argv[1:] or SPECS: build(k)
