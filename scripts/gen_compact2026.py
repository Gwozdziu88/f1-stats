import datetime, re
ns={}
src=open('gen_season_full.py').read()
exec(src[:src.index("def card(line)")], ns)
from season2025_data import RACES as R25
from season2026_data import RACES, NEWPATHS
PATHS={l.split('|')[2]:l.split('|')[-1] for l in R25.splitlines()}; PATHS.update(NEWPATHS)
TEAM=ns['TEAM']; TEAM.update({'Audi':'#3D3D3D','Cadillac F1 Team':'#6B6B70'}); ink=ns['ink']
FL=ns['FLAGS']; star=ns['star']
FL['Malaysia']=(''.join(f'<rect x="0" y="{i*20/14:.2f}" width="30" height="{20/14+0.02:.2f}" fill="{"#CC0001" if i%2==0 else "#ffffff"}"></rect>' for i in range(14))
  +'<rect width="15" height="11.43" fill="#010066"></rect><circle cx="6" cy="5.7" r="3.6" fill="#FFCC00"></circle><circle cx="7.1" cy="5.7" r="3.1" fill="#010066"></circle>'+star(11.2,5.7,2,'#FFCC00'))
flag=lambda c: f'<svg width="60" height="40" viewBox="0 0 30 20" role="img" aria-label="Flag of {c}" style="border-radius: 4px; box-shadow: 0 0 0 1px #d2d2d7; flex: none; overflow: hidden">{FL[c]}</svg>'
smallflag=lambda c: flag(c).replace('width="60" height="40"','width="30" height="20"').replace('border-radius: 4px','border-radius: 3px')
TITLE={'Miami':'Miami','Austin':'United States','Las Vegas':'Las Vegas','Abu Dhabi':'Abu Dhabi','Mexico City':'Mexico','São Paulo':'Brazil','Silverstone':'Great Britain','Marina Bay':'Singapore','Barcelona':'Barcelona-Catalunya','Madrid':'Spain'}
ISO={'Australia':'AUS','China':'CHN','Japan':'JPN','USA':'USA','Canada':'CAN','Monaco':'MON','Spain':'ESP','Austria':'AUT','UK':'GBR','Belgium':'BEL','Hungary':'HUN','Netherlands':'NED','Italy':'ITA','Azerbaijan':'AZE','Malaysia':'MAS','Singapore':'SGP','Mexico':'MEX','Brazil':'BRA','Qatar':'QAT','UAE':'UAE'}
D=lambda s: datetime.date.fromisoformat(s)
def dates(a,b):
    a,b=D(a),D(b); f=lambda x:x.strftime('%-d %b')
    return f'{a.day} – {f(b)}' if a.month==b.month else f'{f(a)} – {f(b)}'
ORD=['1st','2nd','3rd']
def detail(f):
    r,gp,circ,loc,country,fp1,date,tm,spr,p1,p2,p3=f
    path=PATHS[circ]
    if p1:
        pods=''
        for i,p in enumerate([p1,p2,p3]):
            c,t,t2=p.split(','); col=TEAM[t]
            pods+=(f'<div style="flex: 1 1 0; min-width: 0; display: flex; align-items: center; gap: 8px; background: #f5f5f7; border-radius: 12px; padding: 10px">'
                   f'<span style="font-size: 11px; font-weight: 700; color: #6e6e73; width: 22px">{ORD[i]}</span>'
                   f'<span style="width: 30px; height: 30px; border-radius: 50%; background: {col}; color: {ink(col)}; display: inline-flex; align-items: center; justify-content: center; font-size: 10px; font-weight: 700; flex: none">{c}</span>'
                   f'<span style="display: flex; flex-direction: column; min-width: 0"><span style="font-size: 14px; font-weight: 700">{c}</span><span style="font-size: 12px; color: #6e6e73; font-variant-numeric: tabular-nums; white-space: nowrap">{t2}</span></span></div>')
        body=f'<div style="display: flex; gap: 8px">{pods}</div>'
        RP={'1':'Race2026_01_Australia','2':'Race2026_02_China','3':'Race2026_03_Japan','4':'Race2026_04_Miami','5':'Race2026_05_Canada','7':'Race2026_07_Barcelona','8':'Race2026_08_Austria','10':'Race2026_10_Belgium','11':'Race2026_11_Hungary','12':'Race2026_12_Netherlands','13':'Race2026_13_Italy','14':'Race2026_14_Madrid','15':'Race2026_15_Azerbaijan','16':'Race2026_16_Malaysia','17':'Race2026_17_Singapore','18':'Race2026_18_USA','19':'Race2026_19_Mexico','20':'Race2026_20_Brazil','21':'Race2026_21_LasVegas','22':'Race2026_22_Qatar','6':'Race2026_06_Monaco','9':'Race2026_09_Britain'}
        foot=(f'<a href="{RP[r]}.dc.html" style="font-size: 15px; font-weight: 600">Open race page ›</a>' if r in RP else '<span style="font-size: 14px; color: #8e8e93">Race page coming soon</span>')
    else:
        body=('<div style="display: flex; align-items: center; gap: 14px; background: #EAF3FF; border-radius: 12px; padding: 14px 16px">'
              '<span style="width: 10px; height: 10px; border-radius: 50%; background: #0071e3; flex: none"></span>'
              '<span style="display: flex; flex-direction: column; gap: 2px"><span style="font-size: 15px; font-weight: 700; color: #1d1d1f">Race weekend in progress</span>'
              '<span style="font-size: 14px; color: #424245">Race on Sunday 6 Dec, 17:00 local time (14:00 in Zurich). Results appear here after the chequered flag.</span></span></div>')
        foot='<span style="font-size: 14px; color: #8e8e93">Season finale</span>'
    sprint='<span style="font-size: 12px; font-weight: 600; color: #6e6e73; background: #f5f5f7; border-radius: 6px; padding: 3px 7px">Sprint weekend</span>' if spr else ''
    return f'''<div style="display: flex; flex-direction: column; gap: 16px; background: #ffffff; border-radius: 20px; padding: 20px; box-shadow: 0 2px 12px rgba(0,0,0,0.05)">
<div style="display: flex; justify-content: space-between; gap: 16px">
<div style="display: flex; flex-direction: column; gap: 6px; min-width: 0">
<span style="display: flex; align-items: center; gap: 8px"><span style="font-size: 12px; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; color: #6e6e73">Round {r}</span>{sprint}</span>
<span style="display: flex; align-items: center; gap: 10px">{smallflag(country)}<span style="font-size: 28px; font-weight: 700; letter-spacing: -0.02em">{TITLE.get(loc,country)}</span></span>
<span style="font-size: 14px; color: #6e6e73">{gp} · {circ}</span>
</div>
<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 6px; flex: none">
<span style="font-size: 13px; font-weight: 600; background: #f5f5f7; border-radius: 8px; padding: 5px 10px; white-space: nowrap">{dates(fp1,date)}</span>
<svg width="96" height="64" viewBox="0 0 120 80" role="img" aria-label="{circ} track layout"><path d="{path}" fill="none" stroke="#1d1d1f" stroke-width="2.6" stroke-linejoin="round"></path></svg>
</div>
</div>
{body}
<div style="display: flex; justify-content: flex-end">{foot}</div>
</div>'''
lines=[l.split('|') for l in RACES.splitlines()]
rows=''
for s in range(0,len(lines),3):
    tiles=''; details=''
    for i in range(s,min(s+3,len(lines))):
        f=lines[i]; country=f[4]; loc=f[3]; done=bool(f[9])
        win=(f'<span style="display: inline-flex; align-items: center; gap: 6px; font-size: 13px; color: #424245"><span style="width: 22px; height: 22px; border-radius: 50%; background: {TEAM[f[9].split(",")[1]]}; color: {ink(TEAM[f[9].split(",")[1]])}; display: inline-flex; align-items: center; justify-content: center; font-size: 8px; font-weight: 700">{f[9].split(",")[0]}</span>Winner</span>'
             if done else '<span style="font-size: 12px; font-weight: 700; color: #ffffff; background: #0071e3; border-radius: 6px; padding: 3px 8px">THIS WEEKEND</span>')
        tiles+=(f'<button type="button" onClick="{{{{sel_{i}}}}}" aria-expanded="{{{{exp_{i}}}}}" style="{{{{tile_{i}}}}}">'
                + ('<span style="position: absolute; top: 18px; right: -34px; width: 130px; transform: rotate(45deg); background: #bf4800; color: #ffffff; font-size: 11px; font-weight: 700; letter-spacing: 0.12em; text-align: center; padding: 4px 0; pointer-events: none">SPRINT</span>' if f[8] == 'S' else '') +
                f'<span style="font-size: 12px; font-weight: 600; color: #6e6e73">Round {i+1}</span>'
                f'<span style="font-size: 40px; font-weight: 800; letter-spacing: 0.02em; color: #1d1d1f">{ISO[country]}</span>{flag(country)}'
                f'<span style="font-size: 13px; color: #6e6e73">{TITLE.get(loc,country)}</span>{win}</button>\n')
        details+=f'<sc-if value="{{{{open_{i}}}}}" hint-placeholder-val="{{{{ false }}}}">\n<div style="margin-top: 16px; animation: dIn 220ms ease-out">{detail(f)}</div>\n</sc-if>\n'
    rows+=f'<div style="margin-top: 16px"><div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px">\n{tiles}</div>\n{details}</div>\n'
exec(src[src.index('def trophy(size)'):src.index('def champ(')], ns)
def trophy(size): return ns['trophy'](size)
def champ(title,name,sub):
    return (f'<div style="flex: 1 1 300px; display: flex; align-items: center; gap: 14px; background: #FBF3DC; border: 2px solid #E3B53C; border-radius: 16px; padding: 14px 18px">{trophy(32)}'
            f'<span style="display: flex; flex-direction: column; gap: 2px"><span style="font-size: 12px; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase; color: #9A7413">{title}</span>'
            f'<span style="font-size: 19px; font-weight: 700">{name}</span><span style="font-size: 14px; color: #6e5a1e">{sub}</span></span></div>')
champs=(champ('2026 Drivers’ Champion','Andrea Kimi Antonelli (ANT)','Mercedes · 427 pts, 10 wins · title secured with a round to spare')
        +champ('2026 Constructors’ Champion','Mercedes','709 pts · title secured with a round to spare'))
tpl=re.search(r"page=f'''(.*?)'''\nopen", open('gen_season.py').read(), re.S).group(1)
tpl=tpl.replace('<title>2025 Season</title>','<title>2026 Season</title>')
tpl=tpl.replace('› 2020s › 2025</p>','› 2020s › 2026</p>').replace('>2025 Season</h1>','>2026 Season</h1>')
tpl=tpl.replace("24 rounds · this draft shows rounds 13 to 15","23 rounds · 22 raced · season finale in Abu Dhabi this weekend · points after round 22")
tpl=tpl.replace('a{{color:#0066cc;text-decoration:none}}a:hover{{color:#004499}}','a{{color:#0066cc;text-decoration:none}}a:hover{{color:#004499}}\n@keyframes dIn{{from{{opacity:0;transform:translateY(-6px)}}to{{opacity:1;transform:none}}}}')
tpl=tpl.replace('<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(440px, 1fr)); gap: 20px; margin-top: 40px">\n{cards}\n</div>',
 '<div style="display: flex; gap: 16px; flex-wrap: wrap; margin-top: 28px">{champs}</div>\n<div style="margin-top: 16px">{rows}</div>')
js='''class Component extends DCLogic {{
  constructor(props) {{ super(props); this.state = {{ sel: null }}; }}
  renderVals() {{
    const v = {{}};
    for (let i = 0; i < 23; i++) {{
      const on = this.state.sel === i, live = i === 22;
      v['open_' + i] = on;
      v['exp_' + i] = on ? 'true' : 'false';
      v['sel_' + i] = () => this.setState({{ sel: this.state.sel === i ? null : i }});
      v['tile_' + i] = 'position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:center;gap:10px;padding:22px 16px 22px;border-radius:20px;font-family:inherit;cursor:pointer;background:' + (live ? '#F5F9FF' : '#ffffff') + ';box-shadow:0 2px 12px rgba(0,0,0,0.05);border:2px ' + (live && !on ? 'dashed #7FB2F0' : 'solid ' + (on ? '#1d1d1f' : 'transparent'));
    }}
    return v;
  }}
}}'''
tpl=re.sub(r"class Component extends DCLogic \{\{.*?\n\}\}", js.replace('\\','\\\\'), tpl, flags=re.S)
tpl=tpl.replace('"height":980','"height":2300')
html=eval("f'''"+tpl+"'''")
open('/mnt/user-data/outputs/artifacts/dd3fceac-de2c-4d5c-8fae-5b86cff61e2e/project/Season2026.dc.html','w',encoding='utf-8').write(html)
print(len(html), html.count('Round '))
