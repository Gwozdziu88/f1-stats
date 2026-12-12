"""Draw the link-preview cards (Open Graph images, 1200 x 630) for every page of the built site.

Run after a local build:   python3 tools/build_site.py design public && python3 tools/make_og.py
It reads the pages in public/ and writes static/og/<page>.png; commit those, and build_site.py
adds the <meta property="og:..."> tags that point to them.  Needs Pillow and cairosvg (local only:
the Cloudflare build just copies the finished PNGs).
"""
import glob, html, io, os, re, sys
from PIL import Image, ImageDraw, ImageFont
import cairosvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB, OUT = os.path.join(ROOT, 'public'), os.path.join(ROOT, 'static', 'og')
FONTS = os.path.join(ROOT, 'tools', 'og-fonts')
DATA = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/d2026'   # race results rN.txt (Jolpica)
W, H, PAD = 1200, 630, 72
INK, GREY, SOFT, RED = '#1d1d1f', '#6e6e73', '#f5f5f7', '#E10600'
TEAM = {'Mercedes': '#00A19C', 'Ferrari': '#DC0000', 'McLaren': '#FF8000', 'Red Bull': '#1E41FF', 'Williams': '#1868DB',
        'Aston Martin': '#00665F', 'Alpine': '#0093CC', 'Haas': '#B6BABD', 'Racing Bulls': '#4C6CF5', 'RB F1 Team': '#4C6CF5',
        'Audi': '#BB0A30', 'Sauber': '#52E252', 'Cadillac': '#1D1D1F', 'Brabham': '#1D1D1F'}
MEDAL = ['#E3B53C', '#C3C8CE', '#C98B55']
font = lambda w, s: ImageFont.truetype(os.path.join(FONTS, f'Inter-{w}.ttf'), s)
txt = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def fit(d, text, weight, size, width, lines=2, smallest=40):
    """Largest size (down to `smallest`) at which text wraps into `lines` lines of `width` px."""
    while True:
        f = font(weight, size); out, cur = [], ''
        for word in text.split():
            t = (cur + ' ' + word).strip()
            if d.textlength(t, font=f) <= width or not cur: cur = t
            else: out.append(cur); cur = word
        out.append(cur)
        if (len(out) <= lines and all(d.textlength(l, font=f) <= width for l in out)) or size <= smallest:
            return f, out[:lines]
        size -= 4


def svg_png(svg, w, h=None):
    kw = dict(output_width=w) if h is None else dict(output_width=w, output_height=h)
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), **kw))).convert('RGBA')


def card(path, kicker, title, sub, boxes, color=RED, art=None, flag=None):
    im = Image.new('RGB', (W, H), '#ffffff'); d = ImageDraw.Draw(im)
    d.rectangle([0, H - 14, W, H], fill=color)                                   # accent stripe
    d.rounded_rectangle([PAD, 58, PAD + 30, 88], 8, fill=RED)                    # brand mark
    d.text((PAD + 44, 73), 'Pit Lane Archive', font=font(700, 28), fill=INK, anchor='lm')
    textw = 1200 - 2 * PAD
    if art:
        a = art.copy(); a.thumbnail((440, 330)); im.paste(a, (W - PAD - a.width, 150 + (300 - a.height) // 2), a)
        textw = W - 2 * PAD - 470
    x, y = PAD, 148
    if flag:
        fl = svg_png(flag, 54, 36); im.paste(fl, (x, y - 4), fl); x += 70
    d.text((x, y + 14), kicker.upper(), font=font(700, 25), fill=color if color not in ('#B6BABD', '#1D1D1F') else GREY, anchor='lm')
    f, lines = fit(d, title, 800, 78, textw); y = 196
    for l in lines:
        d.text((PAD, y), l, font=f, fill=INK); y += int(f.size * 1.1)
    room = (H - 14 - 44 - 116 - 18 if boxes else H - 60) - (y + 8)            # space left above the boxes
    if sub and room >= 34:
        nl = 2 if room >= 84 else 1
        fs, sl = fit(d, sub, 500, 32, textw, lines=nl, smallest=24); y += 8
        if nl == 1: sl = [sub]
        if len(sl) == 1 and d.textlength(sl[0], font=fs) > textw:
            while d.textlength(sl[0] + '…', font=fs) > textw: sl[0] = sl[0][:-1]
            sl[0] = sl[0].rstrip(' ·,') + '…'
        for l in sl:
            d.text((PAD, y), l, font=fs, fill=GREY); y += int(fs.size * 1.3)
    if boxes:                                                                    # stat / podium boxes along the bottom
        n = len(boxes); gap = 16; bw = (W - 2 * PAD - gap * (n - 1)) // n; by = H - 14 - 44 - 116
        for i, (big, small, dot) in enumerate(boxes):
            bx = PAD + i * (bw + gap); d.rounded_rectangle([bx, by, bx + bw, by + 116], 18, fill=SOFT)
            tx = bx + 24
            if dot:
                d.ellipse([tx, by + 30, tx + 22, by + 52], fill=dot); tx += 34
            fb, _ = fit(d, big, 700, 42, bw - (tx - bx) - 20, lines=1, smallest=26)
            d.text((tx, by + 41), _[0], font=fb, fill=INK, anchor='lm')
            fs2, s2 = fit(d, small, 500, 22, bw - 48, lines=1, smallest=16)
            d.text((bx + 24, by + 84), s2[0], font=fs2, fill=GREY, anchor='lm')
    os.makedirs(os.path.dirname(os.path.join(OUT, path)), exist_ok=True)
    im.save(os.path.join(OUT, path + '.png'))
    return path


def page(rel):
    s = open(os.path.join(PUB, rel), encoding='utf-8').read()
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    sub = re.search(r'<p[^>]*>(.*?)</p>', s[h1.end():h1.end() + 1200], re.S) if h1 else None
    tiles = [(txt(a), txt(b)) for a, b in re.findall(r'font-size: 26px[^>]*>([^<]+)</p><p[^>]*>([^<]+)</p>', s)]
    return s, txt(h1.group(1).replace('<br>', ' ')) if h1 else '', txt(sub.group(1)) if sub else '', tiles


def pick(tiles, prefer, n=3):
    out = [t for p in prefer for t in tiles if t[1].startswith(p)]
    seen, res = set(), []
    for t in out + tiles:
        if t[1] not in seen: seen.add(t[1]); res.append(t)
    return [(a, b, None) for a, b in res[:n]]


def outline_svg(d, color, sw=5):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 128 88"><path d="{d}" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/></svg>')


def main():
    made = []
    season = open(os.path.join(PUB, '2026.html'), encoding='utf-8').read()
    outlines = re.findall(r'viewBox="0 0 120 80" role="img" aria-label="[^"]*track layout"><path d="([^"]+)"', season)
    flags = re.findall(r'(<svg width="30" height="20" viewBox="0 0 30 20"[^>]*>.*?</svg>)', season, re.S)
    flags = [re.sub(r' style="[^"]*"', '', f).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1) for f in flags]
    index = open(os.path.join(PUB, 'index.html'), encoding='utf-8').read()
    urls = list(dict.fromkeys(re.findall(r'"url": "(/2026/[a-z-]+)"', index)))

    # race pages: podium from the Jolpica result files, flag and track outline from the season page
    for rnd, url in enumerate(urls, 1):
        lines = open(f'{DATA}/r{rnd}.txt', encoding='utf-8').read().split('\n')
        name, circuit, place, country, date, _ = lines[0][5:].split('|')
        res = [l.split('|') for l in lines[lines.index('RES') + 1:] if l and l[0].isdigit()][:3]
        y, m, dd = date.split('-'); mon = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m) - 1]
        col = TEAM.get(res[0][5], RED)
        art = svg_png(outline_svg(outlines[rnd - 1], col), 440, 308) if rnd <= len(outlines) else None
        boxes = [(r[4], f'{["Winner", "2nd", "3rd"][i]} · {r[5]}', MEDAL[i]) for i, r in enumerate(res)]
        made.append(card(url.strip('/'), f'Round {rnd} · {int(dd)} {mon} {y}', f'{name} {y}', f'{circuit}, {country}', boxes, col, art,
                         flags[rnd - 1] if rnd <= len(flags) else None))

    # season
    champs = re.findall(r'2026 (Drivers’|Constructors’) Champion</span><span[^>]*>(.*?)</span>', season, re.S)
    boxes = [(txt(v).split(' (')[0].split()[-1], f'{k} Champion', MEDAL[0]) for k, v in champs] + [('23', 'Grands Prix', None)]
    made.append(card('2026', 'Formula 1 season', '2026 Season', 'Every round with podiums, stories and race pages', boxes[:3]))

    # drivers, teams, tracks
    for rel in sorted(glob.glob(os.path.join(PUB, 'drivers', '*.html'))):
        rel = os.path.relpath(rel, PUB); s, name, sub, tiles = page(rel)
        team = sub.split('·')[-1].split(',')[0].strip(); col = TEAM.get(team, RED)
        art = None
        if sub.startswith('#'):
            num = sub.split()[0].lstrip('#'); art = Image.new('RGBA', (440, 300), (0, 0, 0, 0)); f = font(800, 300)
            while ImageDraw.Draw(art).textlength(num, font=f) > 430: f = font(800, f.size - 10)
            ad = ImageDraw.Draw(art); r, g, b = (int(col[i:i + 2], 16) for i in (1, 3, 5))
            ad.text((440, 150), num, font=f, fill=(r, g, b, 60), anchor='rm')
        made.append(card(rel[:-5], 'Driver profile', name, sub, pick(tiles, ['World titles', 'Wins', 'Podiums', 'Grands Prix']), col, art))
    for rel in sorted(glob.glob(os.path.join(PUB, 'teams', '*.html'))):
        rel = os.path.relpath(rel, PUB); s, name, sub, tiles = page(rel); slug = os.path.basename(rel)[:-5]
        logo = os.path.join(ROOT, 'static', 'img', 'teams', f'{slug}-logo.svg')
        art = svg_png(open(logo).read(), 300) if os.path.exists(logo) else None
        if art: art.thumbnail((240, 270))
        made.append(card(rel[:-5], 'Team profile', name, sub, pick(tiles, ['Constructors’ titles', 'Wins', 'Grands Prix']), TEAM.get(name.split()[-1], RED), art))
    for rel in sorted(glob.glob(os.path.join(PUB, 'tracks', '*.html'))):
        rel = os.path.relpath(rel, PUB); s, name, sub, tiles = page(rel); slug = os.path.basename(rel)[:-5]
        col = (re.search(r'background: (#[0-9A-Fa-f]{6}); color: #ffffff; font-weight: 600; font-size: 14px">Official website', s) or [None, RED])[1]
        mp = os.path.join(ROOT, 'static', 'img', 'tracks', f'{slug}-track-map.svg')
        art = svg_png(open(mp, encoding='utf-8').read(), 880) if os.path.exists(mp) else None
        made.append(card(rel[:-5], 'Track profile', name, sub, pick(tiles, ['Grands Prix', 'Different winners', 'First Grand Prix']), col, art))

    # home: a few of the season's track outlines
    art = Image.new('RGBA', (440, 300), (0, 0, 0, 0))
    for i, k in enumerate([0, 9, 12, 5, 7, 22]):
        o = svg_png(outline_svg(outlines[k], '#c7c7cc', 6), 140, 98); art.paste(o, ((i % 3) * 150, (i // 3) * 150 + 20), o)
    made.append(card('index', 'Formula 1 results & stories', 'Every Grand Prix. Every result.',
                     'Race pages, drivers, teams and tracks, from 1950 to today', [], RED, art))
    print('made', len(made), 'cards in static/og')


if __name__ == '__main__':
    main()
