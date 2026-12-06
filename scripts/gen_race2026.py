import html, json, sys, datetime, re
from stories2026 import STORIES
from season2026_data import RACES as SEASON
E = html.escape
OUT = '/mnt/user-data/outputs/artifacts/dd3fceac-de2c-4d5c-8fae-5b86cff61e2e/project/'
TEAM = {'McLaren':'#FF8A1F','Ferrari':'#DC2B31','Red Bull':'#3B5BBF','Mercedes':'#1FC7B0','Williams':'#2B6BE3','RB F1 Team':'#6E8EF2','Sauber':'#2FBF5B','Audi':'#3D3D3D','Cadillac F1 Team':'#6B6B70','Alpine F1 Team':'#1E86C8','Haas F1 Team':'#A3A8AD','Aston Martin':'#1F7A5C'}
TEAMNAME = {'RB F1 Team':'Racing Bulls','Alpine F1 Team':'Alpine','Haas F1 Team':'Haas','Cadillac F1 Team':'Cadillac'}
TYRE = {'SOFT':'#E8202A','MEDIUM':'#FFD12E','HARD':'#FFFFFF','INTERMEDIATE':'#3FB24A','WET':'#1F6FD1'}
TYRENAME = {'SOFT':'Soft','MEDIUM':'Medium','HARD':'Hard','INTERMEDIATE':'Intermediate','WET':'Wet'}
GREY = '#C7C7CC'
# notes under the race result, e.g. for post-race penalties we applied ourselves (corrections2026.py)
FINAL = 23  # last round of the season: the standings are final
RESNOTE = {23: 'Includes Lando Norris’s five-second post-race penalty, which moved him from fourth to fifth behind George Russell. The lap-by-lap chart shows the order on track.'}
REDFLAG = {6, 12, 13, 19}
# per-round UTC offset where the country default is wrong (US daylight time ends in early November; Austin is Central time)
TZR = {18: -5, 21: -8}
# extra labels for individual stops: (round, driver, stop) -> label; these are also left out of the fastest time
TAGS = {(19, c, s): 'at the restart' for c, s in [('LAW', 4), ('SAI', 3), ('HIR', 4), ('PER', 4), ('ALB', 4)]}
# stops made behind the Safety Car whose pit lane times are far below any green-flag stop: listed, but kept out of the fastest time
SCSTOPS = {15: {36}}
# drive-through penalties: Jolpica lists them as pit stops (checked against race reports)
DRIVETHROUGH = {(4, 'BOT', 30), (12, 'LIN', 5), (12, 'COL', 8)}
GARAGE = {(22,'STR',24):'', (19,'LAW',45):'at the restart', (16,'PIA',2):'', (16,'BOR',2):'', (16,'HUL',2):'', (16,'STR',2):'', (1,'ALO',13):'garage, then rejoined', (1,'STR',34):'garage, then rejoined', (1,'STR',11):'', (1,'STR',26):''}
PITNOTE = {1: 'Aston Martin really did park both cars in the garage for checks and adjustments, then sent them back out: Alonso spent about 16 minutes inside before rejoining (he retired for good after 21 laps), and Stroll about 18 minutes before going back out to finish 15 laps down.',
           6: 'They include the time cars sat in the pit lane while the race was red-flagged, plus the restart procedure.',
           19: 'They include the time cars sat in the pit lane while the race was red-flagged after Valtteri Bottas’s crash. The stops marked “at the restart”, all at 15:44, came as the race restarted and are not comparable with normal stops either.',
           22: 'Lance Stroll’s stop of 1 min 19 s on lap 24 came a lap before he retired.',
           16: 'On lap 2 Piastri, Bortoleto, Stroll and Hülkenberg changed to intermediates while the race was being restarted after a lap behind the Safety Car, so their times are not comparable with normal stops.'}
def fmt_long(sv): return f'{int(sv//60)} min'
START_OVERRIDE = {4: '17:00:00Z', 16: '08:33:00Z'}  # Miami 2026 started 3 hours early because of storms; Jolpica still has the planned time
TZ = {'Australia':11,'Monaco':2,'UK':1,'China':8,'Japan':9,'USA':-4,'Canada':-4,'Spain':2,'Austria':2,'Belgium':2,'Hungary':2,'Netherlands':2,'Italy':2,'Azerbaijan':4,'Malaysia':8,'Singapore':8,'Mexico':-6,'Brazil':-3,'Qatar':3,'UAE':4}
SPRINTS = [int(l.split('|')[0]) for l in SEASON.splitlines() if l.split('|')[8] == 'S']
NROUNDS = len(SEASON.splitlines())

def lum(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    c = [x/12.92 if x <= 0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def ink(h):
    L = lum(h); return '#ffffff' if 1.05/(L+0.05) >= (L+0.05)/(lum('#1d1d1f')+0.05) else '#1d1d1f'
def tname(t): return TEAMNAME.get(t, t)
def secs(d):
    p = d.split(':'); v = 0
    for x in p: v = v*60+float(x)
    return v

def load(r):
    sec = {}; cur = None
    for line in open(f'/home/claude/d2026/r{r}.txt', encoding='utf-8').read().splitlines():
        if line.startswith('INFO='): sec['INFO'] = line[5:].split('|'); continue
        if line.startswith('L '): sec['L'] = line[2:].split(); continue
        if line in ('RES', 'Q', 'P', 'S', 'DS', 'CS', 'SPR'): cur = line; sec[cur] = []; continue
        sec[cur].append(line.split('|'))
    return sec

TROPHY = {1:('#E3B53C','#9A7413','Gold trophy'), 2:('#C3C8CE','#7C838B','Silver trophy'), 3:('#C98B55','#86522A','Bronze trophy')}
ORD = {1:'1st', 2:'2nd', 3:'3rd'}
def trophy(fill, stroke, size=28, label=''):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" role="img" aria-label="{label}" fill="none" stroke="{stroke}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M7 4h10v4a5 5 0 0 1-10 0V4z" fill="{fill}"></path><path d="M7 6H4.5v1a3 3 0 0 0 3 3M17 6h2.5v1a3 3 0 0 1-3 3"></path>'
            f'<path d="M12 13v3"></path><path d="M8.5 20.5h7l-1-4.5h-5z" fill="{fill}"></path></svg>')
TH = 'style="text-align: left; font-size: 12px; font-weight: 600; color: #6e6e73; padding: 10px 12px; border-bottom: 1px solid #d2d2d7; white-space: nowrap"'
THR = 'style="text-align: right; font-size: 12px; font-weight: 600; color: #6e6e73; padding: 10px 12px; border-bottom: 1px solid #d2d2d7; white-space: nowrap"'
TD = 'padding: 10px 12px; border-bottom: 1px solid #f0f0f2; font-size: 15px; white-space: nowrap'
SEC = 'max-width: 1100px; margin: 0 auto; padding: 0 22px'
SUB = 'margin: 4px 0 16px; font-size: 15px; color: #6e6e73'
CARD = 'background: #ffffff; border-radius: 24px; padding: 12px 8px; box-shadow: 0 2px 12px rgba(0,0,0,0.04)'
def tile(label, big, sub):
    return f'<div style="flex: 1 1 200px; background: #ffffff; border-radius: 18px; padding: 20px 22px; box-shadow: 0 2px 12px rgba(0,0,0,0.04)"><p style="margin: 0; font-size: 13px; color: #6e6e73">{label}</p><p style="margin: 6px 0 2px; font-size: 24px; font-weight: 700">{big}</p><p style="margin: 0; font-size: 14px; color: #424245">{sub}</p></div>'
def acc(key, title, summary, body):
    return f"""<div style="display: flex; flex-direction: column; gap: 12px">
<button type="button" onClick="{{{{tog_{key}}}}}" aria-expanded="{{{{exp_{key}}}}}" style="width: 100%; min-height: 88px; display: flex; align-items: center; justify-content: space-between; gap: 16px; background: #ffffff; border: 0; border-radius: 20px; padding: 20px 24px; text-align: left; font-family: inherit; cursor: pointer; box-shadow: 0 2px 12px rgba(0,0,0,0.05)">
<span style="display: flex; flex-direction: column; gap: 4px"><span style="font-size: 24px; font-weight: 700; letter-spacing: -0.02em; color: #1d1d1f">{title}</span><span style="font-size: 15px; color: #6e6e73">{summary}</span></span>
<span style="{{{{chev_{key}}}}}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#1d1d1f" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg></span>
</button>
<sc-if value="{{{{open_{key}}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="padding: 4px 0 12px">
{body}
</div>
</sc-if>
</div>"""
def vbtn(url, label, meta):
    return (f'<a href="{url}" style="display: inline-flex; align-items: center; gap: 10px; min-height: 44px; padding: 0 18px 0 7px; border-radius: 22px; background: #ffffff; box-shadow: 0 2px 12px rgba(0,0,0,0.06); color: #1d1d1f; font-size: 15px; font-weight: 500; text-decoration: none"><span style="width: 30px; height: 30px; border-radius: 50%; background: #1d1d1f; display: inline-flex; align-items: center; justify-content: center; flex: none"><svg width="11" height="11" viewBox="0 0 24 24" fill="#ffffff" aria-hidden="true"><path d="M7 4l14 8-14 8z"></path></svg></span>{E(label)}<span style="color: #6e6e73; font-weight: 400">{E(meta)}</span></a>')

def build(r, videos=None):
    videos = videos or {}
    d = load(r)
    gp, circ, loc, country, date, tz = d['INFO']
    tz = START_OVERRIDE.get(r, tz)
    D = {}
    for x in d['RES']:
        pos, code, did, gn, fn, team, grid, laps, status, pts, t, flr, fll, flt = x
        D[code] = dict(pos=int(pos), code=code, name=f'{gn} {fn}', fn=fn, team=team, col=TEAM[team], grid=int(grid), laps=int(laps), status=status, pts=pts, time=t, flr=flr, fll=fll, flt=flt)
    order = [x[1] for x in d['RES']]
    A = 'abcdefghijklmnopqrstuvwxyz'
    LAP = {i+1: [order[A.index(ch)] for ch in s] for i, s in enumerate(d['L'])}
    nl = max(LAP); N = len(order)
    winner = [v for v in D.values() if v['pos'] == 1][0]
    def badge(code, size=32, fs=11):
        v = D[code] if code in D else None
        col = v['col'] if v else '#c7c7cc'
        return f'<span style="width: {size}px; height: {size}px; border-radius: 50%; background: {col}; color: {ink(col)}; display: inline-flex; align-items: center; justify-content: center; font-size: {fs}px; font-weight: 700; letter-spacing: 0.02em; flex: none">{code}</span>'
    # ---- header
    off = TZR.get(r, TZ[country])
    dt = datetime.date.fromisoformat(date) + datetime.timedelta(days=(int(tz[:2]) + off) // 24)  # local race day (Las Vegas runs on Saturday night)
    start_local = (int(tz[:2]) + off) % 24
    head = (f'<p style="margin: 0; font-size: 13px; color: #6e6e73"><a href="Main.dc.html">Grand Prix</a> › {E(gp)} › 2026</p>\n'
            f'<p style="margin: 28px 0 0; font-size: 15px; font-weight: 600; color: #bf4800">Round {r} · <a href="Season2026.dc.html" style="color: #bf4800; text-decoration: underline">Season 2026</a>{" · Sprint weekend" if r in SPRINTS else ""}</p>\n'
            f'<h1 style="margin: 6px 0 10px; font-size: 56px; line-height: 1.05; letter-spacing: -0.03em">{E(gp)}</h1>\n'
            f'<p style="margin: 0; font-size: 17px; color: #6e6e73">{dt.day} {dt.strftime("%B")} 2026 · {E(circ)}, {E(loc)}, {E({"UK": "United Kingdom", "USA": "United States"}.get(country, country))} · Start {start_local:02d}:{tz[3:5]} local · {nl} laps</p>')
    def podcard(p, lift):
        v = [x for x in D.values() if x['pos'] == p][0]; f, s, lab = TROPHY[p]
        gap = 'Winner · '+v['time'] if p == 1 else v['time']
        return f'''<div class="pod pod-{p}" style="flex: 1 1 200px; max-width: 260px; margin-top: {lift}px; background: #ffffff; border-radius: 24px; padding: 28px 20px 24px; display: flex; flex-direction: column; align-items: center; gap: 10px; box-shadow: 0 2px 12px rgba(0,0,0,0.05)">
<div style="display: flex; align-items: center; gap: 6px">{trophy(f,s,26,lab)}<span style="font-size: 15px; font-weight: 700; color: {s}">{ORD[p]}</span></div>
{badge(v["code"],80 if p==1 else 68,24 if p==1 else 20)}
<p style="margin: 4px 0 0; font-size: 19px; font-weight: 600; text-align: center">{E(v["name"])}</p>
<p style="margin: 0; font-size: 14px; color: #6e6e73">{tname(v["team"])}</p>
<p style="margin: 4px 0 0; font-size: 15px; font-variant-numeric: tabular-nums; color: #1d1d1f">{gap}</p>
</div>'''
    pod = podcard(2, 40)+podcard(1, 0)+podcard(3, 64)
    # ---- tiles
    led = {}
    for n in LAP: led[LAP[n][0]] = led.get(LAP[n][0], 0)+1
    ledl = sorted(led.items(), key=lambda x: -x[1])
    ledtxt = ' · '.join(f'{k} {v}' for k, v in ledl)
    starters = [v for v in D.values() if v['laps'] > 0]
    gain = max(starters, key=lambda v: (v['grid'] or N)-v['pos'])
    fl = min([v for v in D.values() if v['flr']], key=lambda v: int(v['flr']))
    pits = d['P']
    normal = [p for p in pits if secs(p[4]) < 60]
    odd = {(p[0], p[1]) for p in normal if (r, p[0], int(p[2])) in DRIVETHROUGH}  # no tyre change: not a pit stop
    scs = {(p[0], p[1]) for p in normal if int(p[2]) in SCSTOPS.get(r, ())}
    tagged = {(p[0], p[1]) for p in pits if (r, p[0], int(p[1])) in TAGS}
    normal = [p for p in normal if (p[0], p[1]) not in odd | scs | tagged]
    fp = min(normal, key=lambda p: secs(p[4]))
    tiles = (tile('Laps led', f'{ledl[0][0]} {ledl[0][1]}', ledtxt if len(ledl) > 1 else 'Led every lap')
             + tile('Biggest gain', f'{gain["code"]} +{(gain["grid"] or N)-gain["pos"]}', f'P{gain["grid"] or N} on the grid to P{gain["pos"]}')
             + tile('Fastest lap', fl['flt'], f'{fl["code"]} on lap {fl["fll"]}')
             + tile('Fastest pit lane time', f'{secs(fp[4]):.3f} s', f'{fp[0]} on lap {fp[2]}'))
    # ---- story
    st = STORIES[r]
    vb = ''
    if 'highlights' in videos:
        u, m = videos['highlights']; vb = f'<div style="display: flex; gap: 12px; flex-wrap: wrap; margin: 0 0 16px">{vbtn(u, "Race highlights", m)}</div>\n'
    story_body = (vb + '<div style="background: #ffffff; border-radius: 24px; padding: 32px; box-shadow: 0 2px 12px rgba(0,0,0,0.04); max-width: 760px; display: flex; flex-direction: column; gap: 16px">\n'
                  + ''.join(f'<p style="margin: 0; font-size: 19px; line-height: 1.55; color: #1d1d1f">{E(p)}</p>\n' for p in st['paras'])
                  + f'<p style="margin: 4px 0 0; font-size: 15px"><a href="{st["wiki"]}">Read the full story on Wikipedia ›</a></p>\n</div>')
    # ---- results
    rows = ''
    for v in sorted(D.values(), key=lambda v: v['pos']):
        grid = v['grid'] if v['grid'] else 'PL'
        if v['laps'] == 0 and v['status'] != 'Retired':
            chs = '<span style="color: #6e6e73">–</span>'
        else:
            ch = (v['grid'] or N)-v['pos']
            chs = (f'<span style="color: #1a7f37">▲ {ch}</span>' if ch > 0 else f'<span style="color: #b42318">▼ {-ch}</span>' if ch < 0 else '<span style="color: #6e6e73">–</span>')
        if v['status'] == 'Finished': t = v['time']
        elif v['status'] == 'Lapped':
            k = winner['laps']-v['laps']; t = f'+{k} lap' + ('s' if k > 1 else '')
        elif v['status'] == 'Did not start': t = '<span style="color: #6e6e73">Did not start</span>'
        else: t = '<span style="color: #b42318">DNF</span>'
        flc = (f'<span style="background: #6b2bd9; color: #ffffff; border-radius: 8px; padding: 2px 8px; font-weight: 600">{v["flt"]}</span>' if v['flr'] == '1' else (v['flt'] or '<span style="color: #c7c7cc">—</span>'))
        pos = v['pos']
        ptxt = (f'<span style="display: inline-flex; align-items: center; gap: 4px">{trophy(*TROPHY[pos][:2],18,TROPHY[pos][2])}{pos}</span>' if pos <= 3 else str(pos))
        dim = '; color: #8e8e93' if v['status'] in ('Retired', 'Did not start') else ''
        rows += f'<tr><td style="{TD}; font-weight: 600{dim}">{ptxt}</td><td style="{TD}"><span style="display: inline-flex; align-items: center; gap: 10px">{badge(v["code"])}<span style="font-weight: 500">{E(v["name"])}</span></span></td><td style="{TD}; color: #424245">{tname(v["team"])}</td><td style="{TD}; text-align: center">{grid}</td><td style="{TD}; text-align: center; font-size: 13px">{chs}</td><td style="{TD}; text-align: center">{v["laps"]}</td><td style="{TD}; font-variant-numeric: tabular-nums">{t}</td><td style="{TD}; font-variant-numeric: tabular-nums">{flc}</td><td style="{TD}; text-align: right; font-weight: 600">{v["pts"]}</td></tr>\n'
    rvb = ''
    if 'fastestlap' in videos:
        u, lab, m = videos['fastestlap']; rvb = f'<div style="display: flex; gap: 12px; flex-wrap: wrap; margin: 0 0 16px">{vbtn(u, lab, m)}</div>\n'
    res_body = f"""<p style="{SUB}">Fastest lap of the race in purple. ▲▼ shows places gained or lost from the grid. PL = started from the pit lane.</p>
{(f'<p style="{SUB}; color: #bf4800">{E(RESNOTE[r])}</p>' + chr(10)) if r in RESNOTE else ''}{rvb}<div style="{CARD}; overflow-x: auto"><table>
<thead><tr><th {TH}>Pos</th><th {TH}>Driver</th><th {TH}>Team</th><th style="text-align: center; font-size: 12px; font-weight: 600; color: #6e6e73; padding: 10px 12px; border-bottom: 1px solid #d2d2d7">Grid</th><th {TH}>+/–</th><th {TH}>Laps</th><th {TH}>Time / gap</th><th {TH}>Fastest lap</th><th {TH}>Pts</th></tr></thead>
<tbody>
{rows}</tbody></table></div>"""
    # ---- chart
    W, H = 960, 560; L, R, T, B = 44, 64, 16, 52
    X = lambda lap: L+(W-L-R)*lap/nl
    pitstart = any(v['grid'] == 0 and v['laps'] > 0 for v in D.values())
    NR = N+1 if pitstart else N
    Y = lambda p: T+(H-T-B)*(p-1)/(NR-1)
    gl = ''.join(f'<line x1="{L}" x2="{W-R}" y1="{Y(p):.1f}" y2="{Y(p):.1f}" stroke="#f0f0f2"></line><text x="{L-10}" y="{Y(p)+4:.1f}" text-anchor="end" font-size="11" fill="#6e6e73">{p}</text>' for p in range(1, N+1))
    if pitstart: gl += f'<line x1="{L}" x2="{W-R}" y1="{Y(NR):.1f}" y2="{Y(NR):.1f}" stroke="#f0f0f2" stroke-dasharray="4 4"></line><text x="{L-10}" y="{Y(NR)+4:.1f}" text-anchor="end" font-size="10" font-weight="600" fill="#bf4800">PIT</text>'
    ticks = [1]+list(range(5, nl, 5))
    if nl-ticks[-1] < 3: ticks.pop()
    ticks.append(nl)
    # red flag: the lap on which the field came into the pit lane (the lap of the long red-flag stops)
    rfl = [int(p[2]) for p in d['P'] if r in REDFLAG and secs(p[4]) > 600]
    rf = max(set(rfl), key=rfl.count) if rfl else None
    if rf: ticks = [n for n in ticks if abs(X(n)-X(rf)) > 34]
    xt = ''.join(f'<text x="{X(n):.1f}" y="{H-30}" text-anchor="middle" font-size="11" fill="#6e6e73">{n}</text>' for n in ticks)
    if rf:
        xt += (f'<g><title>Red flag on lap {rf}</title><line x1="{X(rf):.1f}" x2="{X(rf):.1f}" y1="{T-6}" y2="{H-B+6}" stroke="#E10600" stroke-width="2"></line>'
               f'<text x="{X(rf):.1f}" y="{H-30}" text-anchor="middle" font-size="11" font-weight="700" fill="#E10600">{rf} (RF)</text></g>')
    xt += f'<text x="{(L+W-R)/2:.1f}" y="{H-8}" text-anchor="middle" font-size="12" font-weight="600" fill="#424245">Lap</text>'
    LINES = {}; bg = ''; fg = ''; labels = ''; hits = ''
    POS = {}  # (code, lap) -> pos
    for n in LAP:
        for i, c in enumerate(LAP[n]): POS[(c, n)] = i+1
    for v in sorted(D.values(), key=lambda v: -v['pos']):
        c = v['code']
        pts = [(0, v['grid'] or NR)]+[(n, POS[(c, n)]) for n in sorted(LAP) if (c, n) in POS]
        if len(pts) < 2: continue
        finished = v['status'] in ('Finished', 'Lapped')
        if finished and pts[-1][0] < nl: pts.append((nl, v['pos']))
        if finished: pts[-1] = (pts[-1][0], v['pos'])
        p = ' '.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in pts)
        top = v['pos'] <= 3
        el = f'<polyline points="{p}" fill="none" stroke="{v["col"]}" stroke-width="{3 if top else 1.6}" stroke-linejoin="round" style="{{{{{"opTop" if top else "opRest"}}}}}"></polyline>'
        if top: fg += el
        else: bg += el
        la, lb = pts[-1]
        lx = X(la)+8; ly = Y(lb)+4
        t = c if finished else c+' ✕'
        labels += f'<text x="{lx:.0f}" y="{ly:.1f}" font-size="{11 if finished else 10}" font-weight="{700 if top else 500}" fill="{"#1d1d1f" if top else ("#6e6e73" if finished else "#aeaeb2")}" style="{{{{lab_{c}}}}}">{E(t)}</text>'
        hits += f'<polyline points="{p}" fill="none" stroke="transparent" stroke-width="12" stroke-linejoin="round" pointer-events="stroke" onMouseEnter="{{{{hv_{c}}}}}" onMouseLeave="{{{{hvOff}}}}"></polyline>'
        LINES[c] = dict(c=v['col'], p=p, lx=round(lx), ly=round(ly, 1), t=t, name=v['name'], ink=ink(v['col']), w=36)
    retired_note = ' A ✕ marks where a driver retired.' if any(v['status'] == 'Retired' and v['laps'] > 0 for v in D.values()) else ''
    chart = (f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Position chart: each driver\'s position from the grid to lap {nl}. Hover a line to highlight it." style="display: block; overflow: visible; font-family: Inter, sans-serif">'
             f'{gl}{xt}{bg}{fg}<rect x="{{{{hlRX}}}}" y="{{{{hlRY}}}}" width="{{{{hlRW}}}}" height="20" rx="10" style="{{{{hlRectStyle}}}}"></rect>{labels}'
             f'<polyline points="{{{{hlPoints}}}}" fill="none" stroke-linejoin="round" style="{{{{hlStyle}}}}"></polyline>{hits}</svg>')
    # pit markers
    stints = {}
    for c, sn, comp, ls, le in d['S']:
        if not ls: continue  # OpenF1 leaves laps empty for a set that never ran
        le = le or ls  # a one-lap stint can come without an end lap
        stints.setdefault(c, []).append((int(sn), comp, int(ls), int(le)))
    PITS = []; seen = set()
    for c, stop, lap, tod, dur in pits:
        lap = int(lap); stop = int(stop)
        if (c, lap) not in POS or c not in LINES: continue
        sl = sorted(stints.get(c, []))
        after = next((s for s in sl if s[0] > 1 and s[2] in (lap, lap+1) and (c, s[0]) not in seen), None)
        if after: seen.add((c, after[0]))
        before = next((s for s in sl if after and s[0] == after[0]-1), None)
        bc = before[1] if before else None; ac = after[1] if after else None
        sv = secs(dur)
        g = GARAGE.get((r, c, lap))
        if sv > 600 and r in REDFLAG: why = ' (under the red flag)'
        elif sv < 60 or g == '': why = ''
        elif g and not g.startswith('garage'): why = f' ({g})'
        else: why = f' (in the garage for {fmt_long(sv)})'
        txt = f'{c} pit stop {stop}, lap {lap}: {TYRENAME.get(bc, "unknown")} → {TYRENAME.get(ac, "unknown")}' + why
        PITS.append(dict(t=txt, x=round(X(lap)/W*100, 3), y=round(Y(POS[(c, lap)])/H*100, 3), s=14 if D[c]['pos'] <= 3 else 12,
                         l=TYRE.get(bc, GREY), r=TYRE.get(ac, GREY), d=c))
    legend = ('<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; margin: -6px 0 16px; font-size: 14px; color: #424245"><span style="display: inline-flex; align-items: center; gap: 6px; white-space: nowrap"><svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M8,2 A6,6 0 0 0 8,14 Z" fill="#FFD12E"></path><path d="M8,2 A6,6 0 0 1 8,14 Z" fill="#FFFFFF"></path><circle cx="8" cy="8" r="6" fill="none" stroke="#1d1d1f" stroke-width="1.2"></circle></svg>Pit stop: tyre before (left) and after (right)</span>'
              + ''.join(f'<span style="display: inline-flex; align-items: center; gap: 5px; white-space: nowrap"><span style="width: 12px; height: 12px; border-radius: 50%; background: {col}; border: 1px solid #1d1d1f; box-sizing: border-box"></span>{nm}</span>' for nm, col in [('Soft','#E8202A'),('Medium','#FFD12E'),('Hard','#FFFFFF'),('Inter','#3FB24A'),('Wet','#1F6FD1'),('Not in data',GREY)])
              + (f'<span style="display: inline-flex; align-items: center; gap: 6px; white-space: nowrap"><span style="width: 2px; height: 14px; background: #E10600"></span><strong style="color: #E10600; font-weight: 700">RF</strong> Red flag on lap {rf}</span>' if rf else '')
              + '</div>')
    overlay = ('<sc-for list="{{pitMarks}}" as="pm" hint-placeholder-count="%d"><button type="button" aria-label="{{pm.label}}" onMouseEnter="{{pm.show}}" onMouseLeave="{{hideTip}}" onFocus="{{pm.show}}" onBlur="{{hideTip}}" onClick="{{pm.show}}" style="{{pm.style}}"><span style="{{pm.dot}}"></span></button></sc-for>\n'
               '<sc-if value="{{tipOn}}" hint-placeholder-val="{{ false }}"><div role="status" style="{{tipStyle}}">{{tipText}}</div></sc-if>') % len(PITS)
    changes = sum(1 for n in range(2, nl+1) if LAP[n][0] != LAP[n-1][0])
    chart_body = f"""<p style="{SUB}">Position of every driver from the grid to the flag. Podium finishers in bold lines. Hover a line to follow one driver.{retired_note}</p>
{legend}
<div style="{CARD}; padding: 24px"><div style="position: relative">{chart}
{overlay}
</div></div>"""
    # ---- quali
    qrows = ''
    for p, c, q1, q2, q3 in d['Q']:
        cell = lambda x, best=False: (f'<td style="{TD}; font-variant-numeric: tabular-nums{"; font-weight: 700" if best else ""}">{x}</td>' if x else f'<td style="{TD}; color: #c7c7cc">—</td>')
        qrows += f'<tr><td style="{TD}; font-weight: 600">{p}</td><td style="{TD}"><span style="display: inline-flex; align-items: center; gap: 8px">{badge(c,28,10)}{E(D[c]["fn"])}</span></td>{cell(q1)}{cell(q2)}{cell(q3,p=="1")}</tr>\n'
    missing = sorted([c for c in order if c not in [q[1] for q in d['Q']]], key=lambda c: D[c]['grid'] or 99)
    for i, c in enumerate(missing):
        qrows += f'<tr style="background: #fafafa"><td style="{TD}; font-weight: 600; color: #8e8e93">{len(d["Q"])+i+1}</td><td style="{TD}"><span style="display: inline-flex; align-items: center; gap: 8px">{badge(c,28,10)}{E(D[c]["fn"])}</span></td><td colspan="3" style="{TD}; color: #6e6e73">No time set · allowed to start by the stewards from P{D[c]["grid"]}</td></tr>\n'
    qnote = (' Drivers at the bottom set no lap time; the stewards let them start from the back of the grid.') if missing else ''
    q_body = f"""<p style="{SUB}">Drivers knocked out in Q1 and Q2 show — for the later sessions.{qnote}</p>
<div style="{CARD}; overflow-x: auto"><table>
<thead><tr><th {TH}>Pos</th><th {TH}>Driver</th><th {TH}>Q1</th><th {TH}>Q2</th><th {TH}>Q3</th></tr></thead>
<tbody>
{qrows}</tbody></table></div>"""
    pole = d['Q'][0]
    # ---- championship
    G = NROUNDS - r; S = len([s for s in SPRINTS if s > r])
    maxd = 25*G+8*S; maxt = 43*G+15*S
    def table(kind, rows_, maxp):
        lead = int(rows_[0][3] if kind == 'd' else rows_[0][2])
        second = int(rows_[1][3] if kind == 'd' else rows_[1][2])
        decided = lead-second > maxp
        out = []; body = ''; divider = False
        for i, x in enumerate(rows_):
            if kind == 'd':
                p, c, nm, pts, w, team = x; pts = int(pts)
                who = f'<span style="font-weight: 600">{E(nm)}</span> <span style="color: #6e6e73">({c})</span>'
                tcell = f'<span style="display: inline-flex; align-items: center; gap: 8px"><span style="width: 10px; height: 10px; border-radius: 50%; background: {TEAM[team]}; display: inline-block; flex: none"></span>{tname(team)}</span>'
            else:
                p, team, pts, w = x; pts = int(pts)
                who = f'<span style="display: inline-flex; align-items: center; gap: 8px"><span style="width: 10px; height: 10px; border-radius: 50%; background: {TEAM[team]}; display: inline-block; flex: none"></span><span style="font-weight: 600">{tname(team)}</span></span>'
                tcell = None
            gone = i > 0 and lead-pts > maxp
            if gone: out.append(x)
            if gone and not divider and not decided:
                ncol = 6 if kind == 'd' else 5
                body += f'<tr><td colspan="{ncol}" style="padding: 10px 12px; border-bottom: 1px solid #f0f0f2"><span style="display: flex; align-items: center; gap: 12px; font-size: 12px; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; color: #8e8e93"><span style="flex: 1; height: 1px; background: #c7c7cc"></span>No chance for championship<span style="flex: 1; height: 1px; background: #c7c7cc"></span></span></td></tr>\n'
                divider = True
            rs = 'background: #FBF3DC' if (decided and i == 0) else ('opacity: 0.45' if gone and not decided else '')
            gap = '–' if i == 0 else f'−{lead-pts}'
            pc = p if p != '-' else '–'
            body += (f'<tr style="{rs}"><td style="{TD}; font-weight: 600">{pc}</td><td style="{TD}">{who}</td>'
                     + (f'<td style="{TD}">{tcell}</td>' if tcell else '')
                     + f'<td style="{TD}; text-align: right">{w}</td><td style="{TD}; text-align: right; font-weight: 700; font-variant-numeric: tabular-nums">{pts}</td><td style="{TD}; text-align: right; color: #6e6e73; font-variant-numeric: tabular-nums">{gap}</td></tr>\n')
        head_ = f'<thead><tr><th {TH}>Pos</th><th {TH}>{"Driver" if kind=="d" else "Team"}</th>' + (f'<th {TH}>Team</th>' if kind == 'd' else '') + f'<th {THR}>Wins</th><th {THR}>Pts</th><th {THR}>Gap</th></tr></thead>'
        return f'<div style="{CARD}; overflow-x: auto"><table>\n{head_}\n<tbody>\n{body}</tbody></table></div>', len(out)
    dtab, dout = table('d', d['DS'], maxd)
    ctab, cout = table('c', d['CS'], maxt)
    def plural(n, a, b): return a if n == 1 else b
    status = []
    if dout: status.append(f'{dout} {plural(dout,"driver","drivers")} can no longer win the drivers’ title')
    if cout: status.append(f'{cout} {plural(cout,"team","teams")} can no longer win the constructors’ title')
    stxt = ('; '.join(status) + '.') if status else 'Everyone can still mathematically win both titles.'
    stxt = stxt[0].upper()+stxt[1:]
    ch_body = f"""<p style="{SUB}">Standings after round {r} of {NROUNDS}{", including the points from Saturday’s Sprint" if d.get("SPR") else ""}.</p>
<p style="margin: 0 0 20px; font-size: 14px; color: #424245"><strong style="font-weight: 600">{maxd}</strong> points still available per driver and <strong style="font-weight: 600">{maxt}</strong> per team ({G} Grands Prix and {S} {plural(S,"Sprint","Sprints")} left). {stxt} Once a driver or team can no longer catch the leader, they drop below a grey “No chance for championship” line; the champion is shown in gold.</p><div style="display: flex; gap: 32px; flex-wrap: wrap">
<div style="flex: 3 1 520px; min-width: 0"><h3 style="margin: 0 0 10px; font-size: 21px; font-weight: 700">Drivers</h3>{dtab}</div>
<div style="flex: 2 1 340px; min-width: 0"><h3 style="margin: 0 0 10px; font-size: 21px; font-weight: 700">Constructors</h3>{ctab}</div>
</div>"""
    ds = d['DS']
    # ---- pits
    tot = {}; prow = ''
    for c, stop, lap, tod, dur in sorted(pits, key=lambda p: p[3]):
        sv = secs(dur); tot[c] = tot.get(c, 0)+sv; v = D[c]
        best = (c, stop) == (fp[0], fp[1])
        long_ = sv >= 60
        tag = ('red flag' if sv > 600 and r in REDFLAG else (GARAGE.get((r, c, int(lap)), 'in the garage') if long_ else ('drive-through penalty' if (c, stop) in odd else ('behind the Safety Car' if (c, stop) in scs else TAGS.get((r, c, int(stop)), '')))))
        dshow = dur + (f' <span style="font-size: 12px; color: #6e6e73; background: #f5f5f7; border-radius: 6px; padding: 2px 6px; margin-left: 4px">{tag}</span>' if tag else '')
        tt = tot[c]; ttxt = f'{tt:.3f}' if tt < 60 else f'{int(tt//60)}:{tt%60:06.3f}'
        prow += f'<tr><td style="{TD}">{stop}</td><td style="{TD}"><span style="display: inline-flex; align-items: center; gap: 10px">{badge(c,28,10)}<span style="font-weight: 500">{E(v["name"])}</span></span></td><td style="{TD}; color: #424245">{tname(v["team"])}</td><td style="{TD}; text-align: center">{lap}</td><td style="{TD}; font-variant-numeric: tabular-nums; color: #424245">{tod}</td><td style="{TD}; font-variant-numeric: tabular-nums{"; font-weight: 700; color: #6b2bd9" if best else ""}">{dshow}</td><td style="{TD}; text-align: right; font-variant-numeric: tabular-nums">{ttxt}</td></tr>\n'
    pnote = ''
    if any(secs(p[4]) >= 60 for p in pits):
        pnote = f'<p style="margin: -4px 0 16px; font-size: 14px; color: #6e6e73">Times over a minute are not normal stops. {PITNOTE.get(r, "They include the time cars sat in the pit lane while the race was red-flagged." if r in REDFLAG else "They include time in the garage.")} They are left out of the fastest pit lane time.</p>\n'
    if scs:
        pnote += f'<p style="margin: -4px 0 16px; font-size: 14px; color: #6e6e73">Stops marked “behind the Safety Car” were all made on lap{"s" if len(SCSTOPS[r]) > 1 else ""} {", ".join(map(str, sorted(SCSTOPS[r])))} and show pit lane times several seconds shorter than any stop at racing speed, which looks like a quirk of the timing data. They are left out of the fastest pit lane time.</p>\n'
    if odd:
        pnote += f'<p style="margin: -4px 0 16px; font-size: 14px; color: #6e6e73">A drive-through penalty is a pass through the pit lane without stopping, so it is listed here but left out of the fastest pit lane time.</p>\n'
    pvb = ''
    if 'pitstop' in videos:
        u, lab, m = videos['pitstop']; pvb = f'<div style="display: flex; gap: 12px; flex-wrap: wrap; margin: 0 0 16px">{vbtn(u, lab, m)}</div>\n'
    pit_body = f"""<p style="{SUB}">Time is measured from pit entry to pit exit, not the tyre change itself. Total adds up each driver's stops. Times of day are local.</p>
{pvb}{pnote}<div style="{CARD}; overflow-x: auto"><table>
<thead><tr><th {TH}>Stop</th><th {TH}>Driver</th><th {TH}>Team</th><th {TH}>Lap</th><th {TH}>Time of day</th><th {TH}>Time (s)</th><th {TH}>Total (s)</th></tr></thead>
<tbody>
{prow}</tbody></table></div>"""
    # ---- journalists
    jb = ''
    keys = ['story'] + (['sprint'] if d.get('SPR') else []) + ['result', 'chart', 'quali', 'champ', 'pits']
    J = videos.get('journal', [])
    if J:
        groups = {}
        for g, ini, who, title, meta, url in J: groups.setdefault(g, []).append((ini, who, title, meta, url))
        items = ''
        for g, lst in groups.items():
            items += f'<p style="margin: 8px 0 0; font-size: 13px; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; color: #6e6e73">{E(g)}</p>\n'
            for ini, who, title, meta, url in lst:
                items += f'''<a href="{url}" style="display: flex; align-items: center; gap: 16px; background: #ffffff; border-radius: 18px; padding: 16px 20px; box-shadow: 0 2px 12px rgba(0,0,0,0.04); text-decoration: none; color: #1d1d1f">
<span style="width: 52px; height: 52px; border-radius: 50%; background: #e8e8ed; color: #1d1d1f; display: inline-flex; align-items: center; justify-content: center; font-size: 17px; font-weight: 700; flex: none">{ini}</span>
<span style="display: flex; flex-direction: column; gap: 2px; flex: 1; min-width: 0"><span style="font-size: 13px; color: #6e6e73">{E(who)}</span><span style="font-size: 17px; font-weight: 600">{E(title)}</span><span style="font-size: 13px; color: #6e6e73">{E(meta)}</span></span>
<span style="width: 36px; height: 36px; border-radius: 50%; background: #1d1d1f; display: inline-flex; align-items: center; justify-content: center; flex: none"><svg width="12" height="12" viewBox="0 0 24 24" fill="#ffffff" aria-hidden="true"><path d="M7 4l14 8-14 8z"></path></svg></span>
</a>\n'''
        npl = len(groups.get('Poland', []))
        jsum = (f'{npl} Polish {plural(npl,"journalist","journalists")}' + (' and one animated take on the weekend' if 'Animated summary' in groups else '')) if npl else 'One animated take on the weekend · Polish journalists’ videos coming later'
        jb = acc('journal', 'Journalists’ view', jsum, f'<p style="{SUB}">What the journalists made of the weekend, in their post-race videos on YouTube.</p>\n<div style="display: flex; flex-direction: column; gap: 12px; max-width: 760px">\n{items}</div>')
        keys.append('journal')
    st0 = ds[0]; st1 = ds[1]
    gapc = int(st0[3])-int(st1[3])
    spr_sec = ''
    if d.get('SPR'):
        scorers = [x for x in d['SPR'] if float(x[3]) > 0]
        srows = ''
        for pos, c, team, pts, t, status, grid in scorers:
            pi = int(pos)
            ptxt = (f'<span style="display: inline-flex; align-items: center; gap: 4px">{trophy(*TROPHY[pi][:2],18,TROPHY[pi][2])}{pi}</span>' if pi <= 3 else pos)
            srows += f'<tr><td style="{TD}; font-weight: 600">{ptxt}</td><td style="{TD}"><span style="display: inline-flex; align-items: center; gap: 10px">{badge(c)}<span style="font-weight: 500">{E(D[c]["name"])}</span></span></td><td style="{TD}; color: #424245">{tname(team)}</td><td style="{TD}; font-variant-numeric: tabular-nums">{t}</td><td style="{TD}; text-align: right; font-weight: 600">{pts}</td></tr>\n'
        sbody = (f'<p style="{SUB}">The Saturday Sprint. Only the drivers who scored points are shown.</p>\n'
                 f'<div style="{CARD}; overflow-x: auto; max-width: 760px"><table>\n<thead><tr><th {TH}>Pos</th><th {TH}>Driver</th><th {TH}>Team</th><th {TH}>Time / gap</th><th {THR}>Pts</th></tr></thead>\n<tbody>\n{srows}</tbody></table></div>')
        w = scorers[0]
        spr_sec = acc('sprint', 'Sprint results', f'{E(D[w[1]]["name"])} wins · {len(scorers)} drivers score points', sbody)
    sections = (acc('story', 'The story', E(st['sub']), story_body)
                + spr_sec
                + acc('result', 'Race result', f'All {N} drivers · {winner["fn"]} wins from {"pole position" if winner["grid"]==1 else "P"+str(winner["grid"])+" on the grid"}', res_body)
                + acc('chart', 'How the race unfolded', f'Lap-by-lap positions · ' + (f'the lead changed {changes} {plural(changes,"time","times")}' if changes else 'the leader never changed'), chart_body)
                + acc('quali', 'Qualifying', f'Pole position: {E(D[pole[1]]["name"])}, {pole[4]}', q_body)
                + acc('champ', 'Final championship standings' if r == FINAL else 'Championship after the weekend', (f'{E(st0[2])} is champion, {gapc} points clear of {E(st1[2].split()[-1])}' if r == FINAL else f'{E(st0[2].split()[-1])} leads {E(st1[2].split()[-1])} by {gapc} {plural(gapc,"point","points")}'), ch_body)
                + acc('pits', 'Pit stops', f'{len(pits)} stops · fastest {secs(fp[4]):.3f} s by {fp[0]}', pit_body)
                + jb)
    js = JS.replace('__KEYS__', json.dumps(keys)).replace('__PITS__', json.dumps(PITS, ensure_ascii=False)).replace('__LINES__', json.dumps(LINES, ensure_ascii=False))
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{E(gp)} 2026 — Race page</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#fbfbfd}}
a{{color:#0066cc;text-decoration:none}}a:hover{{color:#004499;text-decoration:underline}}
table{{border-collapse:collapse;width:100%}}
@media (max-width: 700px){{.pod{{margin-top:0!important}}.pod-1{{order:-1}}}}
</style>
</helmet>
<div style="font-family: Inter, -apple-system, system-ui, sans-serif; color: #1d1d1f; background: #fbfbfd; padding-bottom: 80px">
<header style="background: rgba(251,251,253,0.92); border-bottom: 1px solid #e5e5ea">
<nav aria-label="Main" style="max-width: 1100px; margin: 0 auto; padding: 0 22px; min-height: 52px; display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap">
<a href="Main.dc.html" style="font-weight: 700; font-size: 17px; color: #1d1d1f; letter-spacing: -0.02em">Pit Lane Archive</a>
<div style="display: flex; gap: 24px; font-size: 14px; flex-wrap: wrap"><a href="Main.dc.html" style="color: #424245">Seasons</a><a href="Main.dc.html" style="color: #1d1d1f; font-weight: 600">Grand Prix</a><a href="Main.dc.html" style="color: #424245">Drivers</a><a href="Main.dc.html" style="color: #424245">Teams</a></div>
</nav>
</header>

<section style="max-width: 1100px; margin: 0 auto; padding: 32px 22px 0">
{head}
<div style="display: flex; justify-content: center; align-items: flex-start; gap: 20px; flex-wrap: wrap; margin-top: 40px">
{pod}
</div>
</section>

<section style="{SEC}; padding-top: 56px">
<div style="display: flex; gap: 16px; flex-wrap: wrap">{tiles}</div>
</section>

<section style="{SEC}; padding-top: 56px">
<div style="display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; margin-bottom: 16px">
<h2 style="margin: 0; font-size: 32px; letter-spacing: -0.02em">Explore the race</h2>
<button type="button" onClick="{{{{toggleAll}}}}" style="height: 44px; padding: 0 20px; border-radius: 22px; border: 1px solid #d2d2d7; background: #ffffff; font-family: inherit; font-size: 15px; color: #0066cc; cursor: pointer">{{{{allLabel}}}}</button>
</div>
<div style="display: flex; flex-direction: column; gap: 12px">
{sections}
</div>
</section>

<footer style="max-width: 1100px; margin: 64px auto 0; padding: 20px 22px 0; border-top: 1px solid #e5e5ea; font-size: 12px; color: #6e6e73">Data: Jolpica F1 (results, qualifying, laps, pit stops, standings) and OpenF1 (tyre stints). Race story written by us from published race reports. Team colours are our own approximations. Not affiliated with Formula 1.</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1820}}}}'>
{js}
</script>
</body>
</html>
"""
    return page

JS = r"""class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { open: {}, tip: null, hl: null };
  }
  renderVals() {
    const keys = __KEYS__;
    const open = this.state.open;
    const vals = {};
    keys.forEach((k) => {
      const isOpen = !!open[k];
      vals['open_' + k] = isOpen;
      vals['exp_' + k] = isOpen ? 'true' : 'false';
      vals['chev_' + k] = 'display:flex;width:44px;height:44px;border-radius:22px;background:#f5f5f7;align-items:center;justify-content:center;flex:none;transition:transform 0.2s;transform:rotate(' + (isOpen ? '180deg' : '0deg') + ')';
      vals['tog_' + k] = () => this.setState({ open: { ...this.state.open, [k]: !this.state.open[k] } });
    });
    const PITS = __PITS__;
    const tip = this.state.tip;
    vals.pitMarks = PITS.map((p, i) => ({
      label: p.t,
      style: 'position:absolute;left:' + p.x + '%;top:' + p.y + '%;width:' + (p.s + 10) + 'px;height:' + (p.s + 10) + 'px;transform:translate(-50%,-50%);border:0;padding:0;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center',
      dot: 'display:block;width:' + p.s + 'px;height:' + p.s + 'px;border-radius:50%;background:linear-gradient(90deg,' + p.l + ' 50%,' + p.r + ' 50%);box-shadow:0 0 0 1.2px #1d1d1f' + (tip === i ? ',0 0 0 4px rgba(0,102,204,0.35)' : ''),
      show: () => this.setState({ tip: i, hl: p.d }),
    }));
    vals.hideTip = () => this.setState({ tip: null, hl: null });
    vals.tipOn = tip !== null && tip !== undefined;
    const tp = vals.tipOn ? PITS[tip] : null;
    vals.tipText = tp ? tp.t : '';
    vals.tipStyle = tp ? 'position:absolute;left:' + tp.x + '%;top:' + tp.y + '%;transform:translate(' + (tp.x > 70 ? '-100%' : '0') + ',-130%);margin-left:' + (tp.x > 70 ? '-10px' : '10px') + ';background:#1d1d1f;color:#ffffff;font-size:13px;font-weight:500;padding:8px 12px;border-radius:10px;white-space:nowrap;pointer-events:none;box-shadow:0 4px 16px rgba(0,0,0,0.18);z-index:3' : 'display:none';
    const LINES = __LINES__;
    const hl = this.state.hl;
    Object.keys(LINES).forEach((c) => {
      vals['hv_' + c] = () => this.setState({ hl: c });
    });
    vals.hvOff = () => this.setState({ hl: null });
    const L = hl ? LINES[hl] : null;
    vals.opTop = L ? 'opacity:0.15' : 'opacity:1';
    vals.opRest = L ? 'opacity:0.12' : 'opacity:0.45';
    Object.keys(LINES).forEach((c) => {
      vals['lab_' + c] = !L ? 'opacity:1' : (c === hl ? 'opacity:1;fill:' + LINES[c].ink + ';font-weight:800' : 'opacity:0.25');
    });
    vals.hlPoints = L ? L.p : '0,0';
    vals.hlStyle = L ? 'stroke:' + L.c + ';stroke-width:4.5;pointer-events:none' : 'display:none';
    vals.hlRX = L ? L.lx - 7 : 0;
    vals.hlRY = L ? L.ly - 14 : 0;
    vals.hlRW = L ? (L.t.length > 3 ? 50 : 38) : 0;
    vals.hlRectStyle = L ? 'fill:' + L.c + ';pointer-events:none' : 'display:none';
    const allOpen = keys.every((k) => open[k]);
    vals.allLabel = allOpen ? 'Collapse all' : 'Expand all';
    vals.toggleAll = () => {
      const next = {};
      keys.forEach((k) => { next[k] = !allOpen; });
      this.setState({ open: next });
    };
    return vals;
  }
}"""

if __name__ == '__main__':
    NAMES = {1: 'Race2026_01_Australia', 2: 'Race2026_02_China', 3: 'Race2026_03_Japan', 4: 'Race2026_04_Miami', 5: 'Race2026_05_Canada', 6: 'Race2026_06_Monaco', 7: 'Race2026_07_Barcelona', 8: 'Race2026_08_Austria', 9: 'Race2026_09_Britain', 10: 'Race2026_10_Belgium', 11: 'Race2026_11_Hungary', 12: 'Race2026_12_Netherlands', 13: 'Race2026_13_Italy', 14: 'Race2026_14_Madrid', 15: 'Race2026_15_Azerbaijan', 16: 'Race2026_16_Malaysia', 17: 'Race2026_17_Singapore', 18: 'Race2026_18_USA', 19: 'Race2026_19_Mexico', 20: 'Race2026_20_Brazil', 21: 'Race2026_21_LasVegas', 22: 'Race2026_22_Qatar', 23: 'Race2026_23_AbuDhabi'}
    try:
        from videos2026 import VIDEOS
    except ImportError:
        VIDEOS = {}
    for r in [int(a) for a in sys.argv[1:]] or sorted(NAMES):
        pg = build(r, VIDEOS.get(r))
        open(OUT+NAMES[r]+'.dc.html', 'w', encoding='utf-8').write(pg)
        print(r, NAMES[r], len(pg))
