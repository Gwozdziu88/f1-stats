"""Post-race decisions that Jolpica had not applied yet when we downloaded. Run after fetch2026.py; safe to run twice."""
import sys

A = 'abcdefghijklmnopqrstuvwxyz'  # letters used in the L (lap) lines, one per RES row (as in fetch2026.py)

def apply_r23(path='/home/claude/d2026/r23.txt'):
    # Abu Dhabi 2026: Norris +5 s after the race (left the track and gained an advantage vs Russell, lap 57) -> Russell 4th, Norris 5th.
    L = open(path, encoding='utf-8').read().split('\n')
    i4 = next(i for i, l in enumerate(L) if l.startswith('4|'))
    if L[i4].startswith('4|RUS|'):
        print('r23 already corrected'); return
    nor, rus = L[i4].split('|'), L[i4 + 1].split('|')
    assert nor[1] == 'NOR' and rus[1] == 'RUS'
    rus[0], rus[9] = '4', '12'
    nor[0], nor[9], nor[10] = '5', '10', '+13.790'
    L[i4], L[i4 + 1] = '|'.join(rus), '|'.join(nor)
    sec = None
    for k, l in enumerate(L):
        if l in ('DS', 'CS'): sec = l; continue
        if l and l.isupper() and '|' not in l and not l.startswith('L '): sec = l
        f = l.split('|')
        if sec == 'DS' and len(f) == 6:
            if f[1] == 'RUS': f[3] = str(int(f[3]) + 2)
            if f[1] == 'NOR': f[3] = str(int(f[3]) - 2)
            L[k] = '|'.join(f)
        if sec == 'CS' and len(f) == 4:
            if f[1] == 'Mercedes': f[2] = str(int(f[2]) + 2)
            if f[1] == 'McLaren': f[2] = str(int(f[2]) - 2)
            L[k] = '|'.join(f)
        if l.startswith('L '):  # lap lines index RES rows: rows 4 and 5 swapped, so swap their letters to keep on-track order
            a, b = A[3], A[4]
            L[k] = 'L ' + ' '.join(s.translate(str.maketrans(a + b, b + a)) for s in l[2:].split())
    # re-sort the standings blocks by points
    for name in ('DS', 'CS'):
        s = L.index(name) + 1; e = s
        while e < len(L) and L[e].count('|') >= 3: e += 1
        rows = [r.split('|') for r in L[s:e]]
        pi = 3 if name == 'DS' else 2
        rows.sort(key=lambda r: -float(r[pi]))
        for n, r in enumerate(rows, 1): r[0] = str(n)
        L[s:e] = ['|'.join(r) for r in rows]
    open(path, 'w', encoding='utf-8').write('\n'.join(L))
    print('r23 corrected')

if __name__ == '__main__':
    apply_r23()
