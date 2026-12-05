"""Download a driver's career from Jolpica into drivers/<id>.json: info, every race result, qualifying, season standings."""
import json, sys, time, urllib.request
B = 'https://api.jolpi.ca/ergast/f1'
def get(url):
    for i in range(6):
        try:
            time.sleep(0.4)
            return json.load(urllib.request.urlopen(url, timeout=30))
        except Exception as e:
            if '429' in str(e) or i < 5: time.sleep(3 + 3 * i); continue
            raise
def allpages(path, key):
    out, off = [], 0
    while True:
        d = get(f'{B}/{path}.json?limit=100&offset={off}')['MRData']
        races = d['RaceTable']['Races'] if key != 'S' else d['StandingsTable']['StandingsLists']
        out += races; off += 100
        if off >= int(d['total']): return out
for did in sys.argv[1:]:
    info = get(f'{B}/drivers/{did}.json')['MRData']['DriverTable']['Drivers'][0]
    res = allpages(f'drivers/{did}/results', 'R')
    qual = allpages(f'drivers/{did}/qualifying', 'R')
    st = []
    for y in sorted({r['season'] for r in res}):
        st += get(f'{B}/{y}/drivers/{did}/driverStandings.json')['MRData']['StandingsTable']['StandingsLists']
    spr = allpages(f'drivers/{did}/sprint', 'R')
    json.dump(dict(info=info, results=res, qualifying=qual, standings=st, sprint=spr), open(f'/home/claude/drivers/{did}.json', 'w'))
    print(did, len(res), 'results', len(qual), 'quali', len(st), 'seasons', len(spr), 'sprints')
