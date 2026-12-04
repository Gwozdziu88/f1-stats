"""Append a SPR section (sprint results) to data/2026/rN.txt for sprint rounds.
Usage: python3 fetch_sprint2026.py 2 4 5 9
Line format: pos|code|team|points|time or gap|status|grid"""
import sys
from fetch2026 import get, J, OUT
for a in sys.argv[1:]:
    r = int(a)
    races = get(f'{J}{r}/sprint.json?limit=100')['MRData']['RaceTable']['Races']
    if not races: print(r, 'no sprint'); continue
    rows = ['SPR'] + ['|'.join([x['position'], x['Driver']['code'], x['Constructor']['name'], x['points'], x.get('Time', {}).get('time', ''), x['status'], x['grid']])
                      for x in races[0]['SprintResults']]
    p = f'{OUT}r{r}.txt'
    lines = [l for l in open(p, encoding='utf-8').read().splitlines()]
    if 'SPR' in lines:  # replace an older SPR block (it sits just before the L line)
        i = lines.index('SPR'); j = next(k for k in range(i + 1, len(lines)) if lines[k].startswith('L '))
        lines = lines[:i] + lines[j:]
    k = next(k for k in range(len(lines)) if lines[k].startswith('L '))
    lines = lines[:k] + rows + lines[k:]
    open(p, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(r, races[0]['raceName'], races[0].get('SprintDate', ''), len(rows) - 1, 'drivers;', ' '.join(f"{x.split('|')[1]}:{x.split('|')[3]}" for x in rows[1:10]))
