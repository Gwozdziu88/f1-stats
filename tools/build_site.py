"""Turn the design-canvas pages (*.dc.html) into plain web pages in public/.

The canvas pages use the canvas's own runtime ({{holes}}, <sc-if>, <sc-for>, a DCLogic class).
A normal browser has none of that, so this script rewrites the few patterns our generators
produce into ordinary HTML plus a small script, and fails loudly if anything is left over.

Usage: python3 tools/build_site.py design/ public/
"""
import html, json, os, re, shutil, sys

SRC, OUT = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# canvas file -> address on the site
RACES = {1: ('Race2026_01_Australia', 'australia'), 2: ('Race2026_02_China', 'china'), 3: ('Race2026_03_Japan', 'japan'),
         4: ('Race2026_04_Miami', 'miami'), 5: ('Race2026_05_Canada', 'canada'), 6: ('Race2026_06_Monaco', 'monaco'),
         7: ('Race2026_07_Barcelona', 'barcelona'), 8: ('Race2026_08_Austria', 'austria'), 9: ('Race2026_09_Britain', 'great-britain'),
         10: ('Race2026_10_Belgium', 'belgium'), 11: ('Race2026_11_Hungary', 'hungary'), 12: ('Race2026_12_Netherlands', 'netherlands'),
         13: ('Race2026_13_Italy', 'italy'), 14: ('Race2026_14_Madrid', 'madrid'), 15: ('Race2026_15_Azerbaijan', 'azerbaijan'),
         16: ('Race2026_16_Malaysia', 'malaysia'), 17: ('Race2026_17_Singapore', 'singapore'),
         18: ('Race2026_18_USA', 'united-states'), 19: ('Race2026_19_Mexico', 'mexico'), 20: ('Race2026_20_Brazil', 'sao-paulo'),
         21: ('Race2026_21_LasVegas', 'las-vegas'), 22: ('Race2026_22_Qatar', 'qatar'), 23: ('Race2026_23_AbuDhabi', 'abu-dhabi')}
DRIVERS = {"DriverPiastri": "oscar-piastri", "DriverHamilton": "lewis-hamilton", "DriverNorris": "lando-norris", "DriverSchumacher": "michael-schumacher", "DriverLauda": "niki-lauda", "DriverAntonelli": "kimi-antonelli", "DriverVerstappen": "max-verstappen", "DriverRussell": "george-russell", "DriverLeclerc": "charles-leclerc", "DriverHadjar": "isack-hadjar"}
TEAMS = {'TeamFerrari': 'ferrari'}
TRACKS = {'TrackMonza': 'monza', 'TrackSpa': 'spa'}
URL = {'Main': '/', 'Season2026': '/2026'}
URL.update({f: '/teams/' + slug for f, slug in TEAMS.items()})
URL.update({f: '/tracks/' + slug for f, slug in TRACKS.items()})
URL.update({f: '/drivers/' + slug for f, slug in DRIVERS.items()})
GETTY = {'DriverPiastri': 'getty_piastri.html', 'DriverHamilton': 'getty_hamilton.html', 'DriverNorris': 'getty_norris.html', 'DriverSchumacher': 'getty_schumacher.html', 'DriverLauda': 'getty_lauda.html', 'DriverAntonelli': 'getty_antonelli.html', 'DriverVerstappen': 'getty_verstappen.html', 'DriverRussell': 'getty_russell.html', 'DriverLeclerc': 'getty_leclerc.html', 'DriverHadjar': 'getty_hadjar.html'}  # driver page -> Getty Images embed code in templates/
BLOBS = {
 "6263d36a4bd1a141d93b01a6085eda90": "/img/piastri-helmet-2024.webp",
 "14d15b85aa2e4531ea2528b528a462b1": "/img/hamilton-helmet-2013.webp",
 "339f03eb2a8f863e3ad11ae6192679e4": "/img/norris-helmet-2024.webp",
 "8c50dd60f480ace40296550d148b0256": "/img/schumacher-helmet-2001.webp",
 "2febe5b6641c2aee143fae146fe29db6": "/img/lauda-helmet-1970s.webp",
 "cef459ffe6e1fa3c4fc3be52e07a7581": "/img/norris-signature.png",
 "b44b16e9c5fee0f6d93411d8f8e81023": "/img/schumacher-signature.png",
 "213e43c9db834cfb72f771e1fea62b84": "/img/teams/ferrari-logo.svg",
 "0693b72c92a2e59ca1ef7d7a2b78730a": "/img/teams/ferrari-312t-1975.webp",
 "9aca289b852bf67e76017d796aa97d86": "/img/tracks/monza-track-map.svg",
 "aaf7fb6302a93f056b472d03c87b0ac3": "/img/tracks/spa-track-map.svg"
}  # canvas uploads -> files in static/img
URL.update({f: f'/2026/{slug}' for f, slug in RACES.values()})

FONTS = """<link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/inter.css">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">"""
META = '<meta name="viewport" content="width=device-width, initial-scale=1">'


def fix_links(s):
    def rep(m):
        name = m.group(1)
        return f'href="{URL.get(name, "/soon")}"'
    return re.sub(r'href="([A-Za-z0-9_]+)\.dc\.html"', rep, s)


def split_page(s):
    title = re.search(r'<title>(.*?)</title>', s).group(1)
    helmet = s[s.index('<helmet>') + 8:s.index('</helmet>')]
    helmet = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\n?', '', helmet)
    helmet = re.sub(r'<link href="https://fonts.googleapis.com/[^"]*" rel="stylesheet">\n?', '', helmet)
    body = s[s.index('</helmet>') + 9:s.index('</x-dc>')]
    script = s[s.index('<script type="text/x-dc"'):]
    return title, helmet.strip(), body, script


def page(title, helmet, body, js, desc=''):
    d = f'<meta name="description" content="{html.escape(desc)}">\n' if desc else ''
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n{META}\n<title>{title}</title>\n{d}{FONTS}\n'
            f'{helmet}\n</head>\n<body>\n{body}\n<script>\n{js}\n</script>\n</body>\n</html>\n')


def check(name, body):
    left = re.findall(r'\{\{[^}]*\}\}|<sc-[a-z]+|</sc-[a-z]+|\son[A-Z][a-zA-Z]*=', body)
    if left:
        raise SystemExit(f'{name}: canvas-only code left over: {sorted(set(left))[:10]}')


def sc_if(body):
    """<sc-if value="{{x}}"> ... </sc-if>  ->  a layout-neutral wrapper that the script shows or hides."""
    body = re.sub(r'<sc-if value="\{\{\s*([A-Za-z0-9_]+)\s*\}\}" hint-placeholder-val="\{\{ (?:true|false) \}\}">',
                  r'<div data-if="\1" style="display:none">', body)
    return body.replace('</sc-if>', '</div>')


# ---------------------------------------------------------------- race pages
CHEV0 = ('display:flex;width:44px;height:44px;border-radius:22px;background:#f5f5f7;align-items:center;'
         'justify-content:center;flex:none;transition:transform 0.2s;transform:rotate(0deg)')

RACE_JS = r"""(function () {
  var KEYS = __KEYS__, PITS = __PITS__, LINES = __LINES__;
  var open = {};
  function q(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function setOpen(k, on) {
    open[k] = on;
    q('[data-acc="' + k + '"]').forEach(function (b) { b.setAttribute('aria-expanded', on ? 'true' : 'false'); });
    q('[data-chev="' + k + '"]').forEach(function (c) { c.style.transform = 'rotate(' + (on ? '180deg' : '0deg') + ')'; });
    q('[data-if="open_' + k + '"]').forEach(function (p) { p.style.display = on ? 'contents' : 'none'; });
    var all = KEYS.every(function (x) { return open[x]; });
    var t = document.getElementById('toggle-all'); if (t) t.textContent = all ? 'Collapse all' : 'Expand all';
  }
  q('[data-acc]').forEach(function (b) { b.addEventListener('click', function () { setOpen(b.dataset.acc, !open[b.dataset.acc]); }); });
  var ta = document.getElementById('toggle-all');
  if (ta) ta.addEventListener('click', function () {
    var all = KEYS.every(function (x) { return open[x]; });
    KEYS.forEach(function (k) { setOpen(k, !all); });
  });

  // position chart: highlight one driver
  var hlLine = document.getElementById('hl-line'), hlRect = document.getElementById('hl-rect');
  function highlight(c) {
    var L = c ? LINES[c] : null;
    q('.ln-top').forEach(function (e) { e.style.opacity = L ? '0.15' : '1'; });
    q('.ln-rest').forEach(function (e) { e.style.opacity = L ? '0.12' : '0.45'; });
    q('[data-lab]').forEach(function (e) {
      var me = e.getAttribute('data-lab') === c;
      e.style.opacity = !L || me ? '1' : '0.25';
      e.style.fill = L && me ? L.ink : '';
      e.style.fontWeight = L && me ? '800' : '';
    });
    if (!hlLine) return;
    if (L) {
      hlLine.setAttribute('points', L.p); hlLine.setAttribute('style', 'stroke:' + L.c + ';stroke-width:4.5;pointer-events:none');
      hlRect.setAttribute('x', L.lx - 7); hlRect.setAttribute('y', L.ly - 14); hlRect.setAttribute('width', L.t.length > 3 ? 50 : 38);
      hlRect.setAttribute('style', 'fill:' + L.c + ';pointer-events:none');
    } else {
      hlLine.setAttribute('style', 'display:none'); hlRect.setAttribute('style', 'display:none');
    }
  }
  q('[data-hv]').forEach(function (e) {
    e.addEventListener('mouseenter', function () { highlight(e.getAttribute('data-hv')); });
    e.addEventListener('mouseleave', function () { highlight(null); });
  });

  // pit stop markers
  var tip = document.getElementById('tip');
  var marks = q('[data-pit]');
  function showTip(i) {
    var p = PITS[i];
    marks.forEach(function (m, j) {
      m.firstChild.style.boxShadow = '0 0 0 1.2px #1d1d1f' + (j === i ? ',0 0 0 4px rgba(0,102,204,0.35)' : '');
    });
    tip.textContent = p.t;
    tip.setAttribute('style', 'position:absolute;left:' + p.x + '%;top:' + p.y + '%;transform:translate(' + (p.x > 70 ? '-100%' : '0') + ',-130%);margin-left:' + (p.x > 70 ? '-10px' : '10px') + ';background:#1d1d1f;color:#ffffff;font-size:13px;font-weight:500;padding:8px 12px;border-radius:10px;white-space:nowrap;pointer-events:none;box-shadow:0 4px 16px rgba(0,0,0,0.18);z-index:3');
    highlight(p.d);
  }
  function hideTip() {
    marks.forEach(function (m) { m.firstChild.style.boxShadow = '0 0 0 1.2px #1d1d1f'; });
    tip.setAttribute('style', 'display:none'); highlight(null);
  }
  marks.forEach(function (m) {
    var i = +m.getAttribute('data-pit');
    ['mouseenter', 'focus', 'click'].forEach(function (ev) { m.addEventListener(ev, function () { showTip(i); }); });
    ['mouseleave', 'blur'].forEach(function (ev) { m.addEventListener(ev, hideTip); });
  });
})();"""


def race(name):
    s = open(os.path.join(SRC, name + '.dc.html'), encoding='utf-8').read()
    title, helmet, body, script = split_page(s)
    get = lambda n: json.loads(re.search(r'const ' + n + r' = (.*);\n', script).group(1))
    keys, pits, lines = get('keys'), get('PITS'), get('LINES')
    b = body
    b = re.sub(r'onClick="\{\{tog_(\w+)\}\}" aria-expanded="\{\{exp_\1\}\}"', r'data-acc="\1" aria-expanded="false" aria-controls="sec-\1"', b)
    b = re.sub(r'style="\{\{chev_(\w+)\}\}"', lambda m: f'data-chev="{m.group(1)}" style="{CHEV0}"', b)
    b = sc_if(b)
    b = re.sub(r'<div data-if="open_(\w+)"', r'<div id="sec-\1" data-if="open_\1"', b)
    b = b.replace('onClick="{{toggleAll}}"', 'id="toggle-all"').replace('{{allLabel}}', 'Expand all')
    b = b.replace('style="{{opTop}}"', 'class="ln-top" style="opacity:1"').replace('style="{{opRest}}"', 'class="ln-rest" style="opacity:0.45"')
    b = re.sub(r'style="\{\{lab_(\w+)\}\}"', r'data-lab="\1" style="opacity:1"', b)
    b = re.sub(r'onMouseEnter="\{\{hv_(\w+)\}\}" onMouseLeave="\{\{hvOff\}\}"', r'data-hv="\1"', b)
    b = b.replace('<rect x="{{hlRX}}" y="{{hlRY}}" width="{{hlRW}}" height="20" rx="10" style="{{hlRectStyle}}"></rect>',
                  '<rect id="hl-rect" x="0" y="0" width="0" height="20" rx="10" style="display:none"></rect>')
    b = b.replace('<polyline points="{{hlPoints}}" fill="none" stroke-linejoin="round" style="{{hlStyle}}"></polyline>',
                  '<polyline id="hl-line" points="0,0" fill="none" stroke-linejoin="round" style="display:none"></polyline>')
    # pit markers: the canvas built them from a list at run time; here they are written out once
    btns = ''.join(
        f'<button type="button" data-pit="{i}" aria-label="{html.escape(p["t"])}" style="position:absolute;left:{p["x"]}%;top:{p["y"]}%;width:{p["s"]+10}px;height:{p["s"]+10}px;transform:translate(-50%,-50%);border:0;padding:0;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center">'
        f'<span style="display:block;width:{p["s"]}px;height:{p["s"]}px;border-radius:50%;background:linear-gradient(90deg,{p["l"]} 50%,{p["r"]} 50%);box-shadow:0 0 0 1.2px #1d1d1f"></span></button>'
        for i, p in enumerate(pits))
    b, n = re.subn(r'<sc-for list="\{\{pitMarks\}\}".*?</sc-for>', lambda m: btns, b, flags=re.S)
    assert n == 1, name
    tipblk = '<div data-if="tipOn" style="display:none"><div role="status" style="{{tipStyle}}">{{tipText}}</div></div>'
    assert b.count(tipblk) == 1, name
    b = b.replace(tipblk, '<div id="tip" role="status" aria-live="polite" style="display:none"></div>')
    b = fix_links(b)
    check(name, b)
    js = (RACE_JS.replace('__KEYS__', json.dumps(keys)).replace('__PITS__', json.dumps(pits, ensure_ascii=False))
          .replace('__LINES__', json.dumps(lines, ensure_ascii=False)))
    gp = re.sub(r'\s+—.*', '', title)
    return page(html.escape(gp) + ' — race result, story and stats · Pit Lane Archive', helmet, b, js,
                f'{gp}: podium, full result, position chart, qualifying, championship and pit stops.')


# ---------------------------------------------------------------- season page
SEASON_JS = r"""(function () {
  var sel = null, N = __N__, LIVE = __LIVE__;
  function tileStyle(i, on) {
    var live = i === LIVE;
    return 'display:flex;flex-direction:column;align-items:center;gap:10px;padding:22px 16px 22px;border-radius:20px;font-family:inherit;cursor:pointer;position:relative;overflow:hidden;background:' + (live ? '#F5F9FF' : '#ffffff') + ';box-shadow:0 2px 12px rgba(0,0,0,0.05);border:2px ' + (live && !on ? 'dashed #7FB2F0' : 'solid ' + (on ? '#1d1d1f' : 'transparent'));
  }
  var tiles = Array.prototype.slice.call(document.querySelectorAll('[data-sel]'));
  function render() {
    tiles.forEach(function (t) {
      var i = +t.getAttribute('data-sel'), on = sel === i;
      t.setAttribute('style', tileStyle(i, on));
      t.setAttribute('aria-expanded', on ? 'true' : 'false');
      var d = document.querySelector('[data-if="open_' + i + '"]');
      if (d) d.style.display = on ? 'contents' : 'none';
    });
  }
  tiles.forEach(function (t) {
    t.addEventListener('click', function () { var i = +t.getAttribute('data-sel'); sel = sel === i ? null : i; render(); });
  });
  render();
})();"""


def season(name):
    s = open(os.path.join(SRC, name + '.dc.html'), encoding='utf-8').read()
    title, helmet, body, script = split_page(s)
    n = int(re.search(r'for \(let i = 0; i < (\d+); i\+\+\)', script).group(1))
    m = re.search(r'live = i === (\d+)', script)  # the race weekend in progress, if any
    live = int(m.group(1)) if m else -1
    def tile(m):
        i = int(m.group(1))
        st = ('display:flex;flex-direction:column;align-items:center;gap:10px;padding:22px 16px 22px;border-radius:20px;font-family:inherit;cursor:pointer;position:relative;overflow:hidden;background:'
              + ('#F5F9FF' if i == live else '#ffffff') + ';box-shadow:0 2px 12px rgba(0,0,0,0.05);border:2px ' + ('dashed #7FB2F0' if i == live else 'solid transparent'))
        return f'data-sel="{i}" aria-expanded="false" aria-controls="round-{i}" style="{st}"'
    b = re.sub(r'onClick="\{\{sel_(\d+)\}\}" aria-expanded="\{\{exp_\1\}\}" style="\{\{tile_\1\}\}"', tile, body)
    b = sc_if(b)
    b = re.sub(r'<div data-if="open_(\d+)"', r'<div id="round-\1" data-if="open_\1"', b)
    b = fix_links(b)
    check(name, b)
    return page('2026 Formula 1 season — every round · Pit Lane Archive', helmet, b,
                SEASON_JS.replace('__N__', str(n)).replace('__LIVE__', str(live)),
                'All 23 rounds of the 2026 season with podiums, winners and race pages.')


def driver(name, desc):
    s = open(os.path.join(SRC, name + '.dc.html'), encoding='utf-8').read()
    title, helmet, body, script = split_page(s)
    b = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: BLOBS[m.group(1)], body)
    # no portrait photo on the live site yet: drop the canvas placeholder note and its dashed frame, keep the badge
    b = re.sub(r'<span style="font-size: 13px; text-align: center; padding: 0 20px">Photo: Getty Images embed<br>\(loads on the live site, with photographer credit\)</span>\n?', '', b)
    b = b.replace('background: #f5f5f7; border: 2px dashed #d2d2d7;', 'background: #f5f5f7;')
    if name in GETTY:  # portrait photo: Getty Images embed (free for non-commercial sites, credit shown by Getty)
        b = re.sub(r'<div style="aspect-ratio: 4 / 5;[^"]*">\n<span[^>]*>[A-Z]{3}</span>\n</div>', lambda m: open(os.path.join(ROOT, 'templates', GETTY[name]), encoding='utf-8').read().strip(), b, count=1) if name in GETTY else b
    b = fix_links(b)
    check(name, b)
    return page(title + ' · Pit Lane Archive', helmet, b, '', desc)


TEAM_JS = r"""(function () {
  var slides = Array.prototype.slice.call(document.querySelectorAll('[data-if^="car_"]'));
  var chips = Array.prototype.slice.call(document.querySelectorAll('[data-car]'));
  var n = slides.length, cur = n - 1, COL = '__COL__', HAS = __HAS__, SCORES = __SCORES__, cmp = false, sel = HAS.slice(-3);
  function q(s) { return Array.prototype.slice.call(document.querySelectorAll(s)); }
  function chipStyle(on, off) {
    return 'padding:6px 12px;border-radius:10px;font-family:inherit;font-size:14px;font-weight:' + (on ? '700' : '500') + ';font-variant-numeric:tabular-nums;cursor:' + (off ? 'default' : 'pointer') + ';opacity:' + (off ? '0.35' : '1') + ';border:1px solid ' + (on ? COL : '#d2d2d7') + ';background:' + (on ? COL : '#ffffff') + ';color:' + (on ? '#ffffff' : '#424245');
  }
  function render() {
    slides.forEach(function (s) { s.style.display = s.getAttribute('data-if') === 'car_' + cur ? 'contents' : 'none'; });
    chips.forEach(function (c) {
      var i = +c.getAttribute('data-car'), on = cmp ? sel.indexOf(i) >= 0 : i === cur, off = cmp && HAS.indexOf(i) < 0;
      c.setAttribute('style', chipStyle(on, off)); c.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    q('[data-if="cmp_on"]').forEach(function (e) { e.style.display = cmp ? 'contents' : 'none'; });
    q('[data-if="cmp_off"]').forEach(function (e) { e.style.display = cmp ? 'none' : 'contents'; });
    q('[data-if^="cmp_"]').forEach(function (e) { var m = /^cmp_(\d+)$/.exec(e.getAttribute('data-if')); if (m) e.style.display = cmp && sel.indexOf(+m[1]) >= 0 ? 'contents' : 'none'; });
    var b = document.querySelector('[data-cmp]');
    if (b) { b.setAttribute('style', 'padding:8px 14px;border-radius:10px;font-family:inherit;font-size:14px;font-weight:600;cursor:pointer;border:1px solid ' + (cmp ? COL : '#d2d2d7') + ';background:' + (cmp ? COL : '#ffffff') + ';color:' + (cmp ? '#ffffff' : '#1d1d1f')); b.setAttribute('aria-pressed', cmp ? 'true' : 'false'); }
    Object.keys(SCORES).forEach(function (r) {
      var vals = sel.filter(function (i) { return SCORES[r][i] != null; }).map(function (i) { return SCORES[r][i]; }), best = Math.max.apply(null, vals);
      HAS.forEach(function (i) {
        var top = vals.length > 1 && SCORES[r][i] === best, e = document.querySelector('[data-cv="' + i + '_' + r + '"]');
        if (e) e.setAttribute('style', 'text-align:right;font-weight:' + (top ? '800' : '600') + ';color:' + (top ? COL : '#1d1d1f'));
      });
    });
  }
  chips.forEach(function (c) { c.addEventListener('click', function () {
    var i = +c.getAttribute('data-car');
    if (!cmp) { cur = i; return render(); }
    if (HAS.indexOf(i) < 0) return;
    var k = sel.indexOf(i);
    if (k >= 0) sel.splice(k, 1); else if (sel.length < 3) { sel.push(i); sel.sort(function (a, b) { return a - b; }); }
    render();
  }); });
  var p = document.querySelector('[data-step="-1"]'), x = document.querySelector('[data-step="1"]'), cb = document.querySelector('[data-cmp]');
  if (p) p.addEventListener('click', function () { cur = (cur - 1 + n) % n; render(); });
  if (x) x.addEventListener('click', function () { cur = (cur + 1) % n; render(); });
  if (cb) cb.addEventListener('click', function () { cmp = !cmp; render(); });
  if (n) render();
})();"""


def team(name, desc):
    s = open(os.path.join(SRC, name + '.dc.html'), encoding='utf-8').read()
    title, helmet, body, script = split_page(s)
    col = re.search(r"COL = '([#0-9A-Fa-f]{7})'", script).group(1)
    b = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: BLOBS[m.group(1)], body)
    b = re.sub(r'onClick="\{\{pick_(\d+)\}\}" style="\{\{chip_\1\}\}"', r'data-car="\1" aria-pressed="false"', b)
    b = b.replace('onClick="{{prev}}"', 'data-step="-1"').replace('onClick="{{next}}"', 'data-step="1"')
    b = b.replace('onClick="{{cmp_toggle}}" style="{{cmp_btn}}"', 'data-cmp="1" aria-pressed="false"')
    b = re.sub(r'style="\{\{cv_(\d+)_(\d+)\}\}"', r'data-cv="\1_\2" style="text-align:right;font-weight:600"', b)
    has = re.search(r'HAS = (\[[^\]]*\])', script); sc = re.search(r'SCORES = (\{.*?\}\}), COL', script)
    # Getty photos: the canvas shows a marked placeholder, the live site the embed from templates/
    b = re.sub(r'<div data-getty="([a-z0-9_]+\.html)"[^>]*>.*?</div>',
               lambda m: open(os.path.join(ROOT, 'templates', m.group(1)), encoding='utf-8').read().strip(), b, flags=re.S)
    b = sc_if(b)
    b = fix_links(b)
    check(name, b)
    return page(title + ' · Pit Lane Archive', helmet, b, TEAM_JS.replace('__COL__', col).replace('__HAS__', has.group(1) if has else '[]').replace('__SCORES__', sc.group(1) if sc else '{}'), desc)


TRACK_JS = r"""(function () {
  // Live weather from Open-Meteo (free, no key) and an OpenStreetMap view of the circuit
  var w = document.querySelector('[data-weather]');
  var CODES = {0: 'Clear sky', 1: 'Mainly clear', 2: 'Partly cloudy', 3: 'Overcast', 45: 'Fog', 48: 'Freezing fog', 51: 'Light drizzle', 53: 'Drizzle', 55: 'Heavy drizzle',
    56: 'Freezing drizzle', 57: 'Freezing drizzle', 61: 'Light rain', 63: 'Rain', 65: 'Heavy rain', 66: 'Freezing rain', 67: 'Freezing rain', 71: 'Light snow', 73: 'Snow',
    75: 'Heavy snow', 77: 'Snow grains', 80: 'Rain showers', 81: 'Rain showers', 82: 'Violent rain showers', 85: 'Snow showers', 86: 'Snow showers',
    95: 'Thunderstorm', 96: 'Thunderstorm with hail', 99: 'Thunderstorm with hail'};
  function set(k, t) { var e = w.querySelector('[data-w="' + k + '"]'); if (e) e.textContent = t; }
  if (w) {
    var ll = w.getAttribute('data-weather').split(','), tz = w.getAttribute('data-tz');
    set('sky', 'Loading…');
    fetch('https://api.open-meteo.com/v1/forecast?latitude=' + ll[0] + '&longitude=' + ll[1] +
          '&current=temperature_2m,relative_humidity_2m,precipitation,weather_code,wind_speed_10m&timezone=' + encodeURIComponent(tz))
      .then(function (r) { return r.json(); })
      .then(function (d) {
        var c = d.current;
        set('temp', Math.round(c.temperature_2m) + ' °C');
        set('sky', CODES[c.weather_code] || 'Weather code ' + c.weather_code);
        set('more', 'Wind ' + Math.round(c.wind_speed_10m) + ' km/h · Humidity ' + c.relative_humidity_2m + '%' + (c.precipitation ? ' · Rain ' + c.precipitation + ' mm' : ''));
        set('time', 'Local time ' + new Date().toLocaleTimeString('en-GB', {hour: '2-digit', minute: '2-digit', timeZone: tz}) + ' · updated ' + c.time.slice(11, 16));
      })
      .catch(function () { set('sky', 'Weather is not available right now'); });
  }
  // a "moment to remember" video: shows the YouTube thumbnail and opens the video on YouTube
  // (official F1 videos can't be embedded: Formula One Management blocks them on other websites)
  Array.prototype.forEach.call(document.querySelectorAll('a[data-yt]'), function (a) {
    a.style.background = '#1d1d1f url(https://i.ytimg.com/vi/' + a.getAttribute('data-yt') + '/hqdefault.jpg) center / cover no-repeat';
    a.target = '_blank'; a.rel = 'noopener';
  });
  // map (Leaflet + OpenStreetMap) with the circuit and the nearby webcams; a camera pin or button switches the player
  var m = document.querySelector('[data-osm]'), player = document.querySelector('[data-player]'), cap = document.querySelector('[data-camcap]');
  var cams = m && m.getAttribute('data-cams') ? JSON.parse(m.getAttribute('data-cams')) : [], pins = [], cur = -1, track = null;
  var buttons = Array.prototype.slice.call(document.querySelectorAll('[data-cam]'));
  function pinIcon(n, on) {
    return L.divIcon({className: '', iconSize: [28, 28], iconAnchor: [14, 14],
      html: '<div style="width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 13px Inter,system-ui,sans-serif;' +
            'color:#fff;border:2px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.35);background:' + (on ? '#0066cc' : '#1d1d1f') + '">' + n + '</div>'});
  }
  function pick(i) {
    if (i === cur || !cams[i]) return;
    cur = i; var c = cams[i];
    if (c.yt) {
      if (player) player.innerHTML = '<iframe title="' + c.name + '" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen style="display:block;width:100%;height:100%;border:0" src="https://www.youtube.com/embed/' +
        c.id + '?autoplay=1&mute=1&playsinline=1&rel=0"></iframe>';
      if (cap) cap.innerHTML = c.name + ' · live from the track, by Circuit de Spa-Francorchamps · <a href="https://www.youtube.com/watch?v=' + c.id + '">open on YouTube</a>';
    } else {
    if (player) player.innerHTML = '<iframe title="Webcam ' + c.name + '" allowfullscreen style="display:block;width:100%;height:100%;border:0" src="https://webcams.windy.com/webcams/public/embed/player?webcamId=' +
      c.id + '&playerType=day&loop=0&autoPlay=0&autoFullScreenOnOverlayPlay=0&interactive=1&referrer=' + encodeURIComponent(encodeURIComponent(location.href)) + '"></iframe>';
    if (cap) cap.innerHTML = 'Webcam ' + c.name + ', about ' + c.km + ' km ' + c.dir + ' of the circuit · today’s timelapse · <a href="https://windy.com/webcams/' + c.id + '">open on Windy</a>';
    }
    buttons.forEach(function (b) { var on = +b.getAttribute('data-cam') === i; b.style.borderColor = on ? '#0066cc' : '#d2d2d7'; b.style.background = on ? '#eef5ff' : '#ffffff'; b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
    pins.forEach(function (p) { p.setIcon(pinIcon(p.n, p.k === i)); });
    if (track) track.getElement() && (track.getElement().firstChild.style.boxShadow = cams[i].yt ? '0 0 0 4px #0066cc' : '0 1px 5px rgba(0,0,0,.4)');
  }
  buttons.forEach(function (b) { b.addEventListener('click', function () { pick(+b.getAttribute('data-cam')); }); });
  if (cams.length) pick(0);
  if (m) {
    var css = document.createElement('link'); css.rel = 'stylesheet'; css.href = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css'; document.head.appendChild(css);
    var js = document.createElement('script'); js.src = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js';
    js.onload = function () {
      m.innerHTML = '';
      var ll = m.getAttribute('data-osm').split(',').map(Number);
      var map = L.map(m, {scrollWheelZoom: false});
      L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {maxZoom: 18,
        attribution: '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}).addTo(map);
      track = L.marker(ll, {title: m.getAttribute('data-name'), icon: L.divIcon({className: '', iconSize: [34, 34], iconAnchor: [17, 17],
        html: '<div style="width:34px;height:34px;border-radius:50%;background:#DC2B31;border:3px solid #fff;box-shadow:0 1px 5px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;font-size:16px">🏁</div>'})})
        .addTo(map).bindTooltip(m.getAttribute('data-name') + ' circuit');
      var live = cams.findIndex(function (c) { return c.yt; });
      if (live >= 0) { track.bindTooltip(m.getAttribute('data-name') + ' circuit · live stream'); track.on('click', function () { pick(live); }); }
      var pts = [ll];
      cams.forEach(function (c, k) {
        if (c.yt) return;
        var n = c.n || k + 1;
        var p = L.marker([c.lat, c.lon], {title: c.name, icon: pinIcon(n, k === cur)}).addTo(map).bindTooltip(c.name + ' · ' + c.km + ' km ' + c.dir);
        p.on('click', function () { pick(k); });
        p.n = n; p.k = k; pins.push(p); pts.push([c.lat, c.lon]);
      });
      if (cur >= 0 && cams[cur].yt && track.getElement()) track.getElement().firstChild.style.boxShadow = '0 0 0 4px #0066cc';
      map.fitBounds(pts, {padding: [30, 30]});
    };
    js.onerror = function () { m.innerHTML = '<p style="padding:20px;color:#86868b">The map could not be loaded.</p>'; };
    document.head.appendChild(js);
  }
})();"""


def track(name, desc):
    s = open(os.path.join(SRC, name + '.dc.html'), encoding='utf-8').read()
    title, helmet, body, script = split_page(s)
    b = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: BLOBS[m.group(1)], body)
    # webcam: the canvas shows a marked placeholder, the live site the Windy embed from templates/
    b = re.sub(r'<div data-webcam="([a-z0-9_]+\.html)"[^>]*>.*?</div>',
               lambda m: open(os.path.join(ROOT, 'templates', m.group(1)), encoding='utf-8').read().strip(), b, flags=re.S)
    b = fix_links(b)
    check(name, b)
    return page(title + ' · Pit Lane Archive', helmet, b, TRACK_JS, desc)


def nav_parts(active=None):
    """The home page menu (hover to open, click to select) for every page; active = 'seasons' | 'gp' | 'drivers' | 'teams'."""
    t = open(os.path.join(ROOT, 'templates', 'nav.html'), encoding='utf-8').read()
    css = t[t.index('<!--CSS-->') + 10:t.index('<!--HTML-->')].strip()
    hdr = t[t.index('<!--HTML-->') + 11:t.index('<!--JS-->')].strip()
    js = t[t.index('<!--JS-->') + 9:].strip().replace('__NAVRACES__', json.dumps(nav_races(), ensure_ascii=False))
    if active:
        hdr = hdr.replace(f'class="navbtn" data-menu="{active}"', f'class="navbtn cur" data-menu="{active}"')
    return css, hdr, js


def nav_races():
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    from season2026_data import RACES as R
    pages = {r: f'/2026/{slug}' for r, (_, slug) in RACES.items()}
    return [dict(name=l.split('|')[1], url=pages.get(int(l.split('|')[0]))) for l in R.splitlines()]


def with_nav(doc, active):
    """Swap a page's static header for the shared menu."""
    css, hdr, js = nav_parts(active)
    doc = re.sub(r'<header style="background: rgba\(251,251,253,0.92\)[^"]*">.*?</header>', lambda m: hdr, doc, count=1, flags=re.S)
    doc = doc.replace('</head>', '<style>\n' + css + '\n</style>\n</head>', 1)
    return doc.replace('</body>', '<script>\n' + js + '\n</script>\n</body>', 1)


def home():
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    from season2026_data import RACES as R
    import datetime
    pages = {r: f'/2026/{slug}' for r, (_, slug) in RACES.items()}
    alias = {'UK': 'united kingdom great britain england', 'USA': 'united states america', 'UAE': 'united arab emirates', 'Monaco': 'monte carlo'}
    out = []
    for l in R.splitlines():
        f = l.split('|')
        r = int(f[0])
        d = datetime.date.fromisoformat(f[6])
        out.append(dict(round=r, name=f[1], circuit=f[2], place=f[3], country=f[4], alias=alias.get(f[4], ''),
                        date=f'{d.day} {d.strftime("%b")}', url=pages.get(r)))
    t = open(os.path.join(ROOT, 'templates', 'home.html'), encoding='utf-8').read()
    css, hdr, js = nav_parts()
    return t.replace('__NAVCSS__', css + '\n').replace('__NAVHTML__', hdr).replace('__NAVJS__', js).replace('__RACES__', json.dumps(out, ensure_ascii=False))


SITE = 'https://f1-stats.ynpsjhr65y.workers.dev'


def add_previews():
    """Link previews (WhatsApp, iMessage, Slack, Teams...): Open Graph tags on every page, pointing to the card
    tools/make_og.py drew for it in static/og/, or the home card when a page has none."""
    for d, _, fs in os.walk(OUT):
        for f in fs:
            if not f.endswith('.html') or f in ('404.html', 'soon.html'):
                continue
            path = os.path.join(d, f); rel = os.path.relpath(path, OUT)[:-5].replace(os.sep, '/')
            s = open(path, encoding='utf-8').read()
            if 'property="og:' in s:
                continue
            img = rel if os.path.exists(os.path.join(OUT, 'og', rel + '.png')) else 'index'
            title = re.search(r'<title>(.*?)</title>', s, re.S); title = html.unescape(title.group(1)) if title else 'Pit Lane Archive'
            desc = re.search(r'<meta name="description" content="([^"]*)"', s); desc = html.unescape(desc.group(1)) if desc else ''
            url = SITE + ('/' if rel == 'index' else '/' + rel)
            e = lambda v: html.escape(v, quote=True)
            tags = (f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Pit Lane Archive">\n'
                    f'<meta property="og:title" content="{e(title.split(" · Pit Lane Archive")[0])}">\n'
                    + (f'<meta property="og:description" content="{e(desc)}">\n' if desc else '')
                    + f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{SITE}/og/{img}.png">\n'
                    f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                    f'<meta property="og:image:alt" content="{e(title.split(" · Pit Lane Archive")[0])}">\n'
                    f'<meta name="twitter:card" content="summary_large_image">\n')
            open(path, 'w', encoding='utf-8').write(s.replace('</head>', tags + '</head>', 1))


def build():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, 'static'), OUT)  # hand-written pages, fonts, favicon
    os.makedirs(os.path.join(OUT, '2026'), exist_ok=True)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(home())
    open(os.path.join(OUT, '2026.html'), 'w', encoding='utf-8').write(with_nav(season('Season2026'), 'seasons'))
    os.makedirs(os.path.join(OUT, 'drivers'), exist_ok=True)
    for f, slug in DRIVERS.items():
        nm = ' '.join(w.capitalize() for w in slug.split('-'))
        open(os.path.join(OUT, 'drivers', slug + '.html'), 'w', encoding='utf-8').write(
            with_nav(driver(f, f'{nm}: career numbers, titles, every Formula 1 season, F1 highlights and helmet.'), 'drivers'))
    os.makedirs(os.path.join(OUT, 'tracks'), exist_ok=True)
    for f, slug in TRACKS.items():
        open(os.path.join(OUT, 'tracks', slug + '.html'), 'w', encoding='utf-8').write(
            with_nav(track(f, f'{slug.capitalize()}: circuit map, live weather, history, records and every Formula 1 winner.'), 'tracks'))
    os.makedirs(os.path.join(OUT, 'teams'), exist_ok=True)
    for f, slug in TEAMS.items():
        open(os.path.join(OUT, 'teams', slug + '.html'), 'w', encoding='utf-8').write(
            with_nav(team(f, f'{slug.capitalize()}: every Formula 1 season, titles, wins, champions and cars through the eras.'), 'teams'))
    for f, slug in RACES.values():
        open(os.path.join(OUT, '2026', slug + '.html'), 'w', encoding='utf-8').write(with_nav(race(f), 'gp'))
    add_previews()
    n = sum(len(fs) for _, _, fs in os.walk(OUT))
    print(f'built {n} files into {OUT}')


if __name__ == '__main__':
    build()
