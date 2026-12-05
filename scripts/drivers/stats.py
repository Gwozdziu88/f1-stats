import json, re
FIN = re.compile(r'^(Finished|\+\d+ Laps?|Lapped)$')
NOSTART = {'Did not start', 'Did not qualify', 'Did not prequalify', 'Withdrew', 'Not classified?'}
def stats(did):
    D = json.load(open(f'/home/claude/drivers/{did}.json'))
    rs = [(r['season'], int(r['round']), r['Results'][0]) for r in D['results']]
    starts = [x for x in rs if x[2]['positionText'] not in ('W', 'F', 'E') and x[2]['status'] not in NOSTART]
    q1 = {(r['season'], int(r['round'])) for r in D['qualifying'] if r['QualifyingResults'][0]['position'] == '1'}
    qseasons = {r['season'] for r in D['qualifying']}
    # pole = started from P1 (in 2021 the Sprint winner was credited with pole); 2022 sprint weekends credited Friday qualifying
    SPR22 = {('2022', 4), ('2022', 11), ('2022', 21)}
    poles = sum(1 for s, rd, x in rs if ((s, rd) in q1 if (s, rd) in SPR22 else x['grid'] == '1'))
    wins = sum(1 for *_, x in rs if x['position'] == '1')
    pods = sum(1 for *_, x in rs if x['position'] in ('1', '2', '3'))
    dnf = sum(1 for *_, x in starts if x['positionText'] in ('R', 'N'))
    dsq = sum(1 for *_, x in rs if x['positionText'] == 'D')
    seasons = []
    for sl in D['standings']:
        st = sl['DriverStandings'][0]
        y = sl['season']
        w = sum(1 for s, _, x in rs if s == y and x['position'] == '1'); p = sum(1 for s, _, x in rs if s == y and x['position'] in ('1','2','3'))
        seasons.append(dict(y=y, pos=st.get('positionText', st.get('position')), pts=st['points'], team=', '.join(c['name'] for c in st['Constructors']), wins=w, pods=p))
    pts = sum(float(s['pts']) for s in seasons)
    return dict(entries=len(rs), starts=len(starts), wins=wins, pods=pods, poles=poles, pts=pts, dnf=dnf, dsq=dsq, seasons=seasons, info=D['info'],
                first=rs[0], firstwin=next(((s, rd, x) for s, rd, x in rs if x['position'] == '1'), None))
if __name__ == '__main__':
    import sys
    for d in sys.argv[1:]:
        s = stats(d)
        print(d, {k: s[k] for k in ('entries','starts','wins','pods','poles','pts','dnf','dsq')})
        print('  ', [(x['y'], x['pos'], x['pts'], x['team'], x['wins'], x['pods']) for x in s['seasons']])
