# Draws the profile art ("late build": a developer's desk at night) into profile/*.svg.
# Run: python profile/make_art.py
import os, random, xml.dom.minidom

HERE = os.path.dirname(os.path.abspath(__file__))
SERIF = 'Georgia,"Times New Roman",serif'
MONO = 'ui-monospace,SFMono-Regular,Consolas,Menlo,monospace'
AMBER, TEAL, BLUE, INK, PAPER = '#ffb454', '#3fdc97', '#58a6ff', '#04060b', '#f0e6d2'
GRAIN = ('<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix type="saturate" values="0"/></filter>')
STILL = '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'


def svg(w, h, label, body, style=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f'<style>{style}{STILL}</style>{body}</svg>')


def city(b, x0, x1, rnd, fill, lit=.35):
    """Office towers on baseline b between x0 and x1, plus lit windows and one antenna."""
    out, x, tall = [], x0, None
    while x < x1:
        w, h = rnd.randint(22, 46), rnd.randint(40, 150)
        out.append(f'<rect x="{x}" y="{b-h}" width="{w}" height="{h}" fill="{fill}"/>')
        for wx in range(x + 5, x + w - 5, 8):
            for wy in range(b - h + 8, b - 6, 10):
                if rnd.random() < lit:
                    out.append(f'<rect x="{wx}" y="{wy}" width="3" height="4" fill="{AMBER}" opacity="{rnd.uniform(.3, .8):.2f}"/>')
        if tall is None or h > tall[2]:
            tall = (x, w, h)
        x += w + rnd.randint(0, 6)
    tx, tw, th = tall
    out.append(f'<path d="M{tx+tw/2} {b-th}v-26" stroke="{fill}" stroke-width="3"/>'
               f'<circle class="blink" cx="{tx+tw/2}" cy="{b-th-27}" r="3" fill="#ff5a4d"/>')
    return ''.join(out)


def hero():
    rnd = random.Random(21)
    stars = ''.join(f'<circle class="tw" cx="{rnd.uniform(470, 800):.0f}" cy="{rnd.uniform(34, 150):.0f}" r="{rnd.choice((.7, 1, 1.3))}" '
                    f'fill="#fff" style="animation-delay:{rnd.uniform(0, 4):.1f}s;opacity:{rnd.uniform(.3, .9):.2f}"/>' for _ in range(28))
    code, cols = [], (TEAL, BLUE, AMBER, '#8b949e', '#d2a8ff')
    for i in range(7):
        y, ind = 186 + i * 12, rnd.choice((0, 0, 1, 2))
        x = 556 + ind * 12
        for _ in range(rnd.randint(1, 3)):
            w = rnd.randint(14, 48)
            if x + w > 734:
                break
            code.append(f'<rect x="{x}" y="{y}" width="{w}" height="5" rx="2" fill="{rnd.choice(cols)}" opacity=".85"/>')
            x += w + 6
        code.append(f'<rect class="type" x="552" y="{y-2}" width="190" height="9" fill="#0d1117" style="animation-delay:{i*1.1:.1f}s"/>')
    steam = ''.join(f'<path class="steam" d="M{x} 282q-4-6 0-12q4-6 0-12" fill="none" stroke="#8b949e" stroke-width="1.5" '
                    f'stroke-linecap="round" style="animation-delay:{d}s"/>' for x, d in ((503, 0), (510, -1.2)))
    body = f'''<defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060910"/><stop offset="1" stop-color="#0c1220"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05080f"/><stop offset="1" stop-color="#1a2540"/></linearGradient>
<radialGradient id="screen"><stop offset="0" stop-color="{TEAL}" stop-opacity=".22"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
<radialGradient id="tglow"><stop offset="0" stop-color="{TEAL}" stop-opacity=".9"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AMBER}" stop-opacity=".4"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></linearGradient>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>
<clipPath id="scr"><rect x="548" y="176" width="194" height="104"/></clipPath>
<clipPath id="win"><rect x="470" y="28" width="330" height="220" rx="4"/></clipPath>
{GRAIN}<clipPath id="card"><rect width="840" height="380" rx="16"/></clipPath></defs>
<g clip-path="url(#card)">
<rect width="840" height="380" fill="url(#wall)"/>
<g clip-path="url(#win)"><rect x="470" y="28" width="330" height="220" fill="url(#sky)"/>{stars}
<circle cx="752" cy="72" r="34" fill="{PAPER}" opacity=".12" filter="url(#soft)"/><circle cx="752" cy="72" r="16" fill="#e9e1cf"/><circle cx="759" cy="67" r="15" fill="#0b1222" opacity=".85"/>
{city(248, 470, 800, rnd, '#101a2c')}</g>
<rect x="470" y="28" width="330" height="220" rx="4" fill="none" stroke="#161d2b" stroke-width="8"/>
<path d="M635 28V248M470 140H800" stroke="#161d2b" stroke-width="5"/>
<circle cx="645" cy="235" r="190" fill="url(#screen)" class="breathe"/>
<path d="M398 300L408 232L452 214" fill="none" stroke="#151c2a" stroke-width="5"/><path d="M440 206l30 8-8 14z" fill="#151c2a"/>
<path d="M458 222l-46 78h90z" fill="url(#cone)"/>
<rect x="494" y="282" width="18" height="18" rx="3" fill="#151c2a"/>{steam}
<rect x="540" y="168" width="210" height="120" rx="8" fill="#0b0f17" stroke="#2a3140" stroke-width="3"/>
<rect x="548" y="176" width="194" height="104" fill="#0d1117"/><g clip-path="url(#scr)">{''.join(code)}</g>
<rect class="cur" x="556" y="270" width="6" height="7" fill="{TEAL}"/>
<rect x="638" y="288" width="14" height="12" fill="#151c2a"/>
<rect x="360" y="300" width="480" height="10" fill="#151c2a"/><rect x="360" y="310" width="480" height="70" fill="#05070c"/>
<path d="M418 288q-4 12 6 12q6 0 10-5h20q4 5 10 5q10 0 6-12q-3-10-12-10h-28q-9 0-12 10z" fill="#151c2a"/>
<circle cx="428" cy="288" r="2.2" fill="{BLUE}" opacity=".7"/><circle cx="460" cy="286" r="1.8" fill="#ff5a4d" opacity=".7"/><circle cx="465" cy="291" r="1.8" fill="{TEAL}" opacity=".7"/>
<rect x="404" y="350" width="70" height="5" rx="2" fill="#1c2433"/><rect x="398" y="340" width="12" height="26" rx="3" fill="#1c2433"/><rect x="468" y="340" width="12" height="26" rx="3" fill="#1c2433"/>
<circle cx="770" cy="352" r="16" fill="#1c2433"/><path d="M754 352h32M770 336v32M758 341q12 11 0 22M782 341q-12 11 0 22" fill="none" stroke="#0b111d" stroke-width="2"/>
<circle cx="612" cy="244" r="17" fill="{INK}"/><path d="M568 312q4-48 44-52q40 4 44 52z" fill="{INK}"/>
<path d="M648 286l52 12" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
<circle class="pulse" cx="694" cy="297" r="12" fill="url(#tglow)"/><circle cx="694" cy="297" r="2.6" fill="#b8ffe0"/>
<rect width="840" height="380" filter="url(#grain)" opacity=".07"/>
<text x="44" y="104" font-family='{SERIF}' font-size="56" fill="{PAPER}">Vishal Tanwar</text>
<text x="46" y="138" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{TEAL}">SOFTWARE DEVELOPER · DJANGO · FLUTTER</text>
<text x="46" y="170" font-family='{SERIF}' font-style="italic" font-size="18" fill="#9aa3ad">Doesn't talk much. Ships anyway.</text>
</g>'''
    style = '''.tw{animation:tw 4s ease-in-out infinite}@keyframes tw{50%{opacity:.1}}
.blink{animation:blink 1.6s steps(1) infinite}@keyframes blink{50%{opacity:0}}
.type{transform:translateX(190px);animation:type 7.7s steps(10) infinite}@keyframes type{0%{transform:translateX(0)}12%,92%{transform:translateX(190px)}100%{transform:translateX(0)}}
.cur{animation:blink 1s steps(1) infinite}
.steam{animation:steam 3s ease-out infinite;opacity:0}@keyframes steam{0%{opacity:0;transform:translateY(4px)}30%{opacity:.5}100%{opacity:0;transform:translateY(-10px)}}
.breathe{animation:br 4s ease-in-out infinite}@keyframes br{50%{opacity:.7}}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 1.2s ease-in-out infinite}@keyframes pulse{50%{transform:scale(1.6);opacity:.4}}'''
    return svg(840, 380, 'Vishal Tanwar, software developer: a desk at night, code typing on a monitor, the city through the window, a smartwatch glowing on his wrist, a game controller on the desk, a dumbbell and a ball under it', body, style)


def header(title, sub):
    half = len(title) * 7.6 + 26  # shortcut: Georgia 28px averages ~15px/char; measure if titles get long
    l, r = 420 - half, 420 + half
    body = f'''<defs>{GRAIN}</defs><rect width="840" height="78" rx="12" fill="#0b111d"/>
<rect width="840" height="78" rx="12" filter="url(#grain)" opacity=".06"/>
<path class="rule" d="M120 36H{l-8:.0f}" stroke="{TEAL}" stroke-opacity=".45"/><path class="rule r" d="M{r+8:.0f} 36H720" stroke="{TEAL}" stroke-opacity=".45"/>
<path d="M{l-8:.0f} 36l4-4 4 4-4 4zM{r:.0f} 36l4-4 4 4-4 4z" fill="{TEAL}"/>
<text x="420" y="44" text-anchor="middle" font-family='{SERIF}' font-size="28" fill="{PAPER}">{title}</text>
<text x="420" y="64" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="3" fill="#6e7681">{sub}</text>'''
    style = '.rule{transform-box:fill-box;transform-origin:right;animation:rule 1.2s cubic-bezier(.6,0,.2,1) both}.r{transform-origin:left}@keyframes rule{from{transform:scaleX(0)}}'
    return svg(840, 78, title, body, style)


def stack():
    rows = (('build', ('Python', 'Django', 'DRF', 'PostgreSQL', 'Flutter', 'Dart', 'BLE')),
            ('data', ('SQL', 'Pandas', 'Power BI', 'DAX', 'Excel')),
            ('desk', ('Git', 'VS Code', 'Windows', 'Android')))
    out, y = [], 34
    for label, tools in rows:
        out.append(f'<text x="40" y="{y+20}" font-family="{MONO}" font-size="12" letter-spacing="2" fill="#6e7681">{label.upper()}</text>')
        x = 130
        for t in tools:
            w = 22 + len(t) * 9
            out.append(f'<g class="tag" style="animation-delay:{(x-130)/200:.2f}s"><rect x="{x}" y="{y}" width="{w}" height="30" rx="4" fill="#111827" stroke="{TEAL}" stroke-opacity=".35"/>'
                       f'<text x="{x+w/2}" y="{y+20}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{PAPER}">{t}</text></g>')
            x += w + 10
        y += 44
    body = f'<defs>{GRAIN}</defs><rect width="840" height="172" rx="12" fill="#0b111d"/>' + ''.join(out) + \
           '<rect width="840" height="172" rx="12" filter="url(#grain)" opacity=".06"/>'
    style = '.tag{animation:lamp 6s ease-in-out infinite}@keyframes lamp{0%,100%{opacity:.75}8%{opacity:1}}'
    return svg(840, 172, 'Stack: Python, Django, DRF, PostgreSQL, Flutter, Dart, BLE, SQL, Pandas, Power BI, DAX, Excel, Git, VS Code, Windows, Android', body, style)


def dawn():
    rnd = random.Random(5)
    body = f'''<defs>
<linearGradient id="d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1628"/><stop offset=".45" stop-color="#3b2d45"/><stop offset=".8" stop-color="#c9755a"/><stop offset="1" stop-color="#f2b46d"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#ffe2a8"/><stop offset=".5" stop-color="#ffb454" stop-opacity=".5"/><stop offset="1" stop-color="#ffb454" stop-opacity="0"/></radialGradient>
{GRAIN}<clipPath id="card"><rect width="840" height="260" rx="16"/></clipPath></defs>
<g clip-path="url(#card)"><rect width="840" height="260" fill="url(#d)"/>
<circle class="sun" cx="560" cy="230" r="120" fill="url(#sun)"/><circle cx="560" cy="236" r="34" fill="#ffe2a8"/>
{city(260, 0, 840, rnd, '#1a1422', lit=.08)}
<rect width="840" height="260" filter="url(#grain)" opacity=".07"/>
<path class="tick" pathLength="100" d="M282 62l8 8 16-17" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<text x="436" y="70" text-anchor="middle" font-family='{SERIF}' font-style="italic" font-size="24" fill="{PAPER}">build passed. gym next.</text>
</g>'''
    style = ('.sun{animation:sun 5s ease-in-out infinite}@keyframes sun{50%{opacity:.7}}'
             '.blink{animation:blink 1.6s steps(1) infinite}@keyframes blink{50%{opacity:0}}'
             '.tick{stroke-dasharray:100;animation:tick 1s ease-out .5s both}@keyframes tick{from{stroke-dashoffset:100}}')
    return svg(840, 260, 'Dawn over the city: build passed, gym next', body, style)


files = {'desk.svg': hero(), 'stack.svg': stack(), 'dawn.svg': dawn()}
for slug, t, s in (('about', "Who's at the keyboard", 'WHOAMI'),
                   ('stack', 'Stack', 'WITHIN REACH'), ('log', 'Commit log', 'EVERY COMMIT, EATEN NIGHTLY'),
                   ('ping', 'Ping me', 'I REPLY. EVENTUALLY.')):
    files[f'h-{slug}.svg'] = header(t, s)
for name, text in files.items():
    path = os.path.join(HERE, name)
    open(path, 'w', encoding='utf-8', newline='\n').write(text)
    xml.dom.minidom.parse(path)  # self-check: well-formed
print('wrote', len(files), 'files')
