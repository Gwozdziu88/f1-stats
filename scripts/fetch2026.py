"""Download one 2026 round from Jolpica (+ OpenF1 tyre stints) into data/2026/rN.txt.
Usage: python3 fetch2026.py 2 3 4 5
Format matches the files built in the browser earlier (INFO, RES, Q, P, S, DS, CS, L)."""
import json, sys, time, urllib.request, urllib.parse

import os
YEAR = os.environ.get('F1YEAR', '2026')
J = f'https://api.jolpi.ca/ergast/f1/{YEAR}/'
O = 'https://api.openf1.org/v1/'
OUT = f'/home/claude/d{YEAR}/'

def get(url, tries=6):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'f1-stats-learning-project'}), timeout=30) as f:
                data = json.load(f)
            time.sleep(0.35)  # stay under Jolpica's burst limit
            return data
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(3 + 3 * i); continue
            raise
    raise RuntimeError('gave up on ' + url)

def jall(path, key):
    """Jolpica pages at 100 rows: walk offsets and merge the inner lists."""
    off, out, race = 0, [], None
    while True:
        d = get(f'{J}{path}.json?limit=100&offset={off}')['MRData']
        races = d['RaceTable']['Races']
        if races:
            race = race or races[0]
            for r in races: out += r[key]
        off += 100
        if off >= int(d['total']): break
    return race, out

def fetch(rnd):
    race, res = jall(f'{rnd}/results', 'Results')
    did2code = {x['Driver']['driverId']: x['Driver']['code'] for x in res}
    c = race['Circuit']; loc = c['Location']
    lines = [f"INFO={race['raceName']}|{c['circuitName']}|{loc['locality']}|{loc['country']}|{race['date']}|{race['time']}", 'RES']
    for x in res:
        dr = x['Driver']; fl = x.get('FastestLap', {})
        lines.append('|'.join([x['position'], dr['code'], dr['driverId'], dr['givenName'], dr['familyName'], x['Constructor']['name'],
                               x['grid'], x['laps'], x['status'], x['points'], x.get('Time', {}).get('time', ''),
                               fl.get('rank', ''), fl.get('lap', ''), fl.get('Time', {}).get('time', '')]))
    _, q = jall(f'{rnd}/qualifying', 'QualifyingResults')
    lines.append('Q')
    for x in q:
        lines.append('|'.join([x['position'], x['Driver']['code'], x.get('Q1', ''), x.get('Q2', ''), x.get('Q3', '')]))
    _, p = jall(f'{rnd}/pitstops', 'PitStops')
    lines.append('P')
    for x in p:
        lines.append('|'.join([did2code[x['driverId']], x['stop'], x['lap'], x['time'], x['duration']]))
    # OpenF1 tyre stints for the race session
    lines.append('S')
    sess = [s for s in get(f"{O}sessions?year={YEAR}&session_name=Race&date_start>={race['date']}T00:00:00&date_start<={race['date']}T23:59:59")]
    if sess:
        sk = sess[0]['session_key']
        num2code = {d['driver_number']: d['name_acronym'] for d in get(f'{O}drivers?session_key={sk}')}
        for s in get(f'{O}stints?session_key={sk}'):
            lines.append('|'.join(str(v) for v in [num2code.get(s['driver_number'], s['driver_number']), s['stint_number'], s.get('compound') or 'UNKNOWN', s.get('lap_start') or '', s.get('lap_end') or '']))
    else:
        print('  no OpenF1 race session found for', race['date'])
    ds = get(f'{J}{rnd}/driverStandings.json?limit=100')['MRData']['StandingsTable']['StandingsLists'][0]['DriverStandings']
    lines.append('DS')
    for x in ds:
        dr = x['Driver']
        lines.append('|'.join([x.get('positionText', x.get('position', '-')), dr['code'], dr['givenName'] + ' ' + dr['familyName'], x['points'], x['wins'], x['Constructors'][-1]['name']]))
    cs = get(f'{J}{rnd}/constructorStandings.json?limit=100')['MRData']['StandingsTable']['StandingsLists'][0]['ConstructorStandings']
    lines.append('CS')
    for x in cs:
        lines.append('|'.join([x.get('positionText', x.get('position', '-')), x['Constructor']['name'], x['points'], x['wins']]))
    # laps: one string per lap, each letter = driver's index in the results order, in running order
    _, laps = jall(f'{rnd}/laps', 'Laps')
    order = [x['Driver']['code'] for x in res]
    A = 'abcdefghijklmnopqrstuvwxyz'
    L = []
    merged = {}  # a lap can be split across two pages: join its timings
    for lap in laps: merged.setdefault(int(lap['number']), []).extend(lap['Timings'])
    for n in sorted(merged):
        t = sorted(merged[n], key=lambda t: int(t['position']))
        L.append(''.join(A[order.index(did2code[t['driverId']])] for t in t))
    lines.append('L ' + ' '.join(L))
    open(f'{OUT}r{rnd}.txt', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(rnd, race['raceName'], f'{len(res)} drivers, {len(q)} quali, {len(p)} pit stops, {len(L)} laps, ', sum(1 for l in lines if l.count('|') == 4 and l.split('|')[2] in ('SOFT','MEDIUM','HARD','INTERMEDIATE','WET','UNKNOWN')), 'stints')

if __name__ == '__main__':
    for a in sys.argv[1:]:
        fetch(int(a))
