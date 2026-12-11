"""Download a circuit's World Championship history from Jolpica into tracks/<id>.json (winners, qualifying P1, every result)."""
import json, sys, time, urllib.request
B = 'https://api.jolpi.ca/ergast/f1'
def get(u):
    for i in range(6):
        try:
            time.sleep(0.4); return json.load(urllib.request.urlopen(u, timeout=30))
        except Exception: time.sleep(3 + 3 * i)
    raise RuntimeError(u)
def pages(path):
    out, off = [], 0
    while True:
        d = get(f'{B}/{path}.json?limit=100&offset={off}')['MRData']
        out += d['RaceTable']['Races']; off += 100
        if off >= int(d['total']): return out
for cid in sys.argv[1:]:
    info = get(f'{B}/circuits/{cid}.json')['MRData']['CircuitTable']['Circuits'][0]
    races = pages(f'circuits/{cid}/results/1')
    m = {}
    for r in pages(f'circuits/{cid}/results'):
        k = (r['season'], r['round'])
        if k in m: m[k]['Results'] += r['Results']
        else: m[k] = r
    json.dump(dict(info=info, races=races, all=list(m.values())), open(f'/home/claude/tracks/{cid}.json', 'w'))
    print(cid, info['circuitName'], info['Location'], len(races), 'races', races[0]['season'], '-', races[-1]['season'])
