"""Download a team's full history from Jolpica into teams/<id>.json: info, every race result, season standings, drivers' champions."""
import json, sys, time, urllib.request
B = 'https://api.jolpi.ca/ergast/f1'
def get(url):
    for i in range(8):
        try:
            time.sleep(0.4)
            return json.load(urllib.request.urlopen(url, timeout=30))
        except Exception as e:
            time.sleep(3 + 3 * i)
    raise RuntimeError(url)
def allpages(path):
    out, off = [], 0
    while True:
        d = get(f'{B}/{path}.json?limit=100&offset={off}')['MRData']
        out += d['RaceTable']['Races']; off += 100
        if off >= int(d['total']): break
    m = {}  # pages split races: merge by season/round
    for r in out:
        k = (r['season'], r['round'])
        if k in m: m[k]['Results'] += r['Results']
        else: m[k] = r
    return list(m.values())
for cid in sys.argv[1:]:
    info = get(f'{B}/constructors/{cid}.json')['MRData']['ConstructorTable']['Constructors'][0]
    res = allpages(f'constructors/{cid}/results')
    spr = allpages(f'constructors/{cid}/sprint')
    st = {}
    for y in sorted({r['season'] for r in res}):
        if int(y) < 1958: continue
        L = get(f'{B}/{y}/constructors/{cid}/constructorStandings.json')['MRData']['StandingsTable']['StandingsLists']
        if L: st[y] = L[0]['ConstructorStandings'][0]
    ch = []  # drivers' champion of every season the team raced
    for y in sorted({r['season'] for r in res}):
        ch += get(f'{B}/{y}/driverStandings/1.json')['MRData']['StandingsTable']['StandingsLists']
    json.dump(dict(info=info, results=res, sprint=spr, standings=st, champions=ch), open(f'/home/claude/teams/{cid}.json', 'w'))
    print(cid, len(res), 'races', sum(len(r['Results']) for r in res), 'results', len(st), 'standings', len(ch), 'champions')
