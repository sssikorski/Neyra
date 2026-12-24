"""Animated line scenes for wisedata.sg. Pure SVG, no words, so nothing here needs translation.

Every scene is decorative (aria-hidden). Movement lives in motion.css; motion.js runs it only while the scene is on screen."""
import itertools

_uid = itertools.count(1)


def svg(name: str, body: str, w: int = 480, h: int = 400) -> str:
    """Wrap a scene. `@` in ids is replaced by a unique number, so scenes can repeat on one page."""
    n = str(next(_uid))
    defs = ('<defs><linearGradient id="pn@" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#1B2758"/><stop offset="1" stop-color="#090D1B"/></linearGradient>'
            '<linearGradient id="bl@" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#7B97FF"/><stop offset="1" stop-color="#1E46F5"/></linearGradient></defs>')
    out = '<svg class="ms ms-%s" viewBox="0 0 %d %d" fill="none" aria-hidden="true" focusable="false">%s%s</svg>' % (name, w, h, defs, body)
    return out.replace('@', n)


def r(x, y, w, h, rx=6, c='', d=None, extra=''):
    style = ' style="--d:%.2fs"' % d if d is not None else ''
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" class="%s"%s%s/>' % (x, y, w, h, rx, c, style, extra)


def ci(x, y, rad, c='', d=None):
    style = ' style="--d:%.2fs"' % d if d is not None else ''
    return '<circle cx="%g" cy="%g" r="%g" class="%s"%s/>' % (x, y, rad, c, style)


def p(d_attr, c='', d=None, extra=''):
    style = ' style="--d:%.2fs"' % d if d is not None else ''
    return '<path d="%s" class="%s"%s%s/>' % (d_attr, c, style, extra)


def plate(x, y, w, h, rx=22):
    return ('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="url(#pn@)" class="ln2"/>' % (x, y, w, h, rx)
            + p('M%g %gH%g' % (x + rx, y + .5, x + w - rx), 'shine'))


def cube(x, y, s, h, c='', d=None):
    """Isometric block with its top centre at (x, y)."""
    a, b = s, s * .5
    style = ' style="--d:%.2fs"' % d if d is not None else ''
    return ('<g class="cube %s"%s><path class="cl" d="M%g %gl%g %gv%gl%g %gz"/><path class="cr" d="M%g %gl%g %gv%gl%g %gz"/>'
            '<path class="ct" d="M%g %gl%g %g %g %g %g %gz"/></g>'
            % (c, style, x - a, y, a, b, h, -a, -b, x + a, y, -a, b, h, a, -b, x, y - b, a, b, -a, b, -a, -b))


def agents():
    s = plate(50, 40, 380, 320)
    for i, (w1, w2) in enumerate(((150, 46), (118, 58), (168, 40), (134, 52), (106, 46))):
        y = 84 + i * 42
        s += ci(86, y, 9, 'ln2') + ci(86, y, 9, 'tick-f', i * .9) + p('M82 %gl3 3 6-6' % y, 'tick', i * .9)
        s += r(108, y - 4, w1, 8, 4, 'bar') + r(108, y - 4, w1, 8, 4, 'bar-on', i * .9) + r(396 - w2, y - 6, w2, 12, 6, 'tag')
    s += p('M50 292H430', 'ln') + r(74, 310, 128, 30, 15, 'ask') + p('M126 325l7 7 14-14', 'ask-t') + r(214, 310, 92, 30, 15, 'ln2')
    return svg('agents', s)


def drive():
    s = plate(24, 118, 124, 164, 16)
    s += ''.join(r(46, 150 + i * 20, w, 6, 3, 'bar') for i, w in enumerate((78, 60, 72, 50, 66)))
    s += p('M160 200H206', 'dash')
    for row in range(5):
        for col in range(5):
            x, y, d = 222 + col * 46, 86 + row * 46, (col + row) * .22
            s += r(x, y, 36, 36, 9, 'ln2') + r(x, y, 36, 36, 9, 'seal', d) + p('M%g %gv-4a4 4 0 0 1 8 0v4M%g %gh12v9h-12z' % (x + 14, y + 17, x + 12, y + 17), 'lock', d)
    return svg('drive', s)


def docs():
    s = '<g class="tilt">' + r(150, 52, 230, 300, 16, 'ghost') + '</g>' + plate(104, 40, 236, 316, 16) + r(130, 70, 96, 12, 6, 'fill')
    for i, w in enumerate((184, 160, 176, 120, 184, 150, 172, 98)):
        s += r(130, 106 + i * 26, w, 7, 3.5, 'bar')
    for i, (x, y, w) in enumerate(((190, 128, 82), (130, 180, 104), (222, 206, 78), (152, 258, 92))):
        s += r(x, y, w, 15, 4, 'redact', i * .7)
    s += p('M330 236l34 14-14 6-6 14z', 'cursor')
    return svg('docs', s)


def sign():
    s = plate(70, 60, 300, 270, 18) + ''.join(r(100, 96 + i * 22, w, 7, 3.5, 'bar') for i, w in enumerate((200, 226, 176, 212)))
    s += p('M100 270H300', 'ln2') + p('M108 256c14-40 34-58 38-34s-20 44-6 30 22-38 30-24-4 26 8 20 16-24 26-16 2 18 14 14 22-12 38-14', 'sig')
    s += '<g class="stamp">' + ci(352, 286, 44, 'st-b') + ci(352, 286, 34, 'st-r') + p('M336 287l11 11 22-23', 'st-c') + '</g>'
    return svg('sign', s)


def meet():
    s = plate(36, 48, 408, 304)
    for i in range(6):
        x, y = 58 + (i % 3) * 124, 70 + (i // 3) * 98
        s += r(x, y, 114, 86, 12, 'tile') + ci(x + 57, y + 34, 14, 'head') + p('M%g %ga27 24 0 0 1 54 0' % (x + 30, y + 78), 'head') + r(x, y, 114, 86, 12, 'speak', i * 1.1)
    s += ''.join(r(140 + i * 9, 300, 4, 26, 2, 'eq', (i * 37 % 11) * .11) for i in range(23))
    return svg('meet', s)


def vault():
    s = ci(240, 200, 158, 'ln') + ci(240, 200, 132, 'disc')
    ticks = ''.join('<path d="M240 74v%d" transform="rotate(%d 240 200)" class="%s"/>' % (14 if i % 5 == 0 else 8, i * 7.2, 'tk hi' if i % 5 == 0 else 'tk') for i in range(50))
    s += '<g class="dial">' + ticks + p('M240 112v30', 'mark') + '</g>' + ci(240, 200, 80, 'ln2') + '<g class="dial rev">' + ci(240, 200, 66, 'dash') + '</g>'
    s += ci(240, 200, 48, 'core') + p('M222 196v-10a18 18 0 0 1 36 0v10', 'lk') + r(214, 194, 52, 38, 9, 'lkb') + ci(240, 211, 4.5, 'ink')
    return svg('vault', s)


def radar():
    s = ''.join(ci(240, 200, q, 'ln' if q != 160 else 'ln2') for q in (52, 106, 160)) + p('M240 40V360M80 200H400', 'ln')
    s += '<g class="sweep">' + p('M240 200L240 40A160 160 0 0 1 378.6 120z', 'wedge') + p('M240 200L378.6 120', 'beam') + '</g>'
    for x, y, d, warn in ((300, 128, .9, 0), (330, 250, 1.9, 1), (182, 280, 3.4, 0), (150, 150, 4.8, 0), (246, 316, 2.8, 0)):
        c = 'warn' if warn else ''
        s += ci(x, y, 4.5, 'blip ' + c, d) + ci(x, y, 14, 'ping ' + c, d)
    return svg('radar', s + ci(240, 200, 6, 'fill'))


def terminal():
    s = plate(44, 60, 392, 280) + ''.join(ci(70 + i * 16, 84, 4, 'dot') for i in range(3)) + p('M44 106H436', 'ln')
    for i, (w, on) in enumerate(((190, 1), (270, 0), (228, 0), (150, 1), (296, 0))):
        y = 134 + i * 38
        s += (p('M72 %gl8 6-8 6' % (y - 2), 'prompt') if on else '') + r(96 if on else 72, y, w, 9, 4.5, 'type ' + ('hi' if on else ''), i * .9)
    return svg('terminal', s + r(72, 312, 10, 16, 2, 'caret'))


def city():
    s, order = '', []
    heights = ((26, 70, 40, 18), (54, 112, 86, 30), (34, 78, 132, 58), (16, 40, 64, 24))
    for i in range(4):
        for j in range(4):
            order.append((i + j, i, j))
    for _, i, j in sorted(order):
        h = heights[i][j]
        s += cube(240 + (i - j) * 48, 236 + (i + j) * 24 - h, 42, h, 'hi' if h > 100 else ('mid' if h > 60 else ''), (i + j) * .12)
    return svg('city', s)


def flow():
    s = ''
    for i, (y, w) in enumerate(((66, 58), (158, 44), (250, 64))):
        s += '<g class="sheet" style="--d:%.2fs">' % (i * .5) + plate(24, y, 104, 78, 12) + r(40, y + 20, w, 6, 3, 'bar') + r(40, y + 36, 70, 6, 3, 'bar') + r(40, y + 52, 40, 6, 3, 'bar') + '</g>'
        s += p('M132 %gC178 %g 172 200 208 200' % (y + 39, y + 39), 'dash')
    s += ci(240, 200, 56, 'halo') + ci(240, 200, 34, 'core') + p('M226 190l7 20 7-15 7 15 7-20', 'wm') + p('M274 200H328', 'dash')
    s += plate(332, 118, 124, 164, 16) + ''.join(r(352, 146 + i * 18, w, 6, 3, 'bar') for i, w in enumerate((84, 66, 78)))
    s += r(352, 214, 84, 40, 20, 'ask') + p('M382 234l8 8 16-16', 'ask-t')
    return svg('flow', s)


def rack():
    s = p('M240 60L430 155V275L240 370 50 275V155z', 'bound')
    for k in range(3):
        s += cube(240, 262 - k * 56, 112, 40, 'rk' + (' hi' if k == 2 else ''), k * .2)
        for i in range(5):
            s += ci(258 + i * 17, 318.5 - k * 56 - i * 8.5, 3, 'led', (i * 3 + k * 2) % 7 * .3)
    return svg('rack', s)


def chart():
    s = p('M70 330H420', 'ln2')
    for i, h in enumerate((70, 112, 92, 150, 178, 226)):
        x = 84 + i * 56
        s += r(x, 330 - h, 36, h, 8, 'col' + (' hi' if i == 5 else ''), i * .14)
    dots = ((92, 66), (150, 96), (206, 58), (262, 104), (120, 130), (180, 150), (236, 146), (70, 104), (300, 62), (330, 90))
    s += ''.join(ci(x, y, 4, 'drop', i * .4) for i, (x, y) in enumerate(dots))
    return svg('chart', s + p('M102 244L158 202 214 220 270 162 326 134 382 88', 'trend'))


def shield():
    s = '<g class="orb">' + ci(240, 200, 160, 'ln') + r(228, 28, 24, 24, 7, 'pk') + r(228, 348, 24, 24, 7, 'pk') + '</g>'
    s += '<g class="orb rev">' + ci(240, 200, 116, 'dash') + r(346, 190, 20, 20, 6, 'pk') + '</g>'
    s += p('M240 120l66 26v54c0 42-28 70-66 86-38-16-66-44-66-86v-54z', 'sh') + p('M212 202l20 20 38-40', 'sh-t')
    return svg('shield', s)


# ---------- small glyphs for the homepage approach row ----------
def g_context():
    s = ci(120, 70, 24, 'core') + p('M108 63l6 15 6-11 6 11 6-15', 'wm') + ci(120, 70, 44, 'dash spin')
    for i, (x, y) in enumerate(((20, 22), (20, 90), (188, 22), (188, 90))):
        s += '<g class="sheet" style="--d:%.2fs">' % (i * .4) + r(x, y, 32, 28, 6, 'tile') + r(x + 7, y + 9, 18, 3, 1.5, 'bar') + r(x + 7, y + 16, 12, 3, 1.5, 'bar') + '</g>'
        s += p('M%g %gL%g %g' % ((56 if x < 100 else 184), y + 14, (84 if x < 100 else 156), 70 + (-12 if y < 60 else 12)), 'dash')
    return svg('g', s, 240, 140)


def g_controls():
    s = ''
    for i, x in enumerate((.72, .4, .86)):
        y = 34 + i * 36
        s += r(20, y - 3, 200, 6, 3, 'track') + '<g class="knob k%d">' % i + ci(20 + 200 * x, y, 11, 'kn') + ci(20 + 200 * x, y, 4, 'fill') + '</g>'
    return svg('g', s, 240, 140)


def g_setup():
    s = ''
    for k in range(3):
        s += '<path class="lay" style="--d:%.2fs" d="M120 %gl78 26-78 26-78-26z"/>' % (k * .18, 66 - k * 24)
    return svg('g', s, 240, 140)


def boundary():
    """Security section: one picture, three states (data-s = 0 where it runs, 1 who can read it, 2 what waits for a person)."""
    s = r(24, 40, 336, 380, 34, 'bd') + r(24, 40, 336, 380, 34, 'bd-on')
    # device
    s += plate(62, 82, 124, 84, 12) + p('M50 178H198', 'lap') + r(80, 104, 70, 7, 3.5, 'bar') + r(80, 120, 52, 7, 3.5, 'bar') + r(80, 136, 62, 7, 3.5, 'bar')
    s += '<g class="key">' + ci(206, 92, 17, 'kb') + ci(201, 92, 5, 'kp') + p('M206 92h10m-3 0v4', 'kp') + '</g>'
    # node
    s += '<g class="node">' + ''.join(cube(200, 336 - k * 32, 72, 22, 'rk' + (' hi' if k == 2 else ''), k * .2) for k in range(3)) + '</g>'
    s += p('M124 184C124 230 200 214 200 226', 'dash')
    # outside: relay and an unconnected model
    s += p('M272 300H470', 'dash wire') + ci(496, 300, 25, 'out') + p('M486 300h20m-6-6l6 6-6 6', 'out-i')
    s += p('M200 128H470', 'dash off') + '<g class="ext">' + ci(496, 128, 25, 'out') + p('M487 119l18 18m0-18l-18 18', 'out-i') + '</g>'
    # packets
    s += ''.join('<g class="pkt" style="--d:%.2fs">' % (i * 1.1) + r(272, 290, 20, 20, 6, 'pk') + p('M279 299v-2a3 3 0 0 1 6 0v2m-8 0h10v6h-10z', 'pk-l') + '</g>' for i in range(3))
    # the gate on the boundary
    s += '<g class="gate">' + ci(360, 300, 28, 'gt') + ci(360, 300, 28, 'gt-r') + p('M349 301l8 8 15-16', 'gt-c') + ci(360, 294, 7, 'gt-p') + p('M347 314a13 11 0 0 1 26 0', 'gt-p') + '</g>'
    return svg('bound', s, 540, 460)


BY_PAGE = {
    'office/agents': agents, 'office/drive': drive, 'office/docs': docs, 'office/sign': sign, 'office/meet': meet,
    'office/vault': vault, 'office/radar': radar, 'office/terminal': terminal, 'office/city': city,
    'office/data': chart, 'office/enterprise': rack, 'office/security': shield, 'office/pricing': None,
}


def for_page(rel: str):
    """Scene for a Wise Office sub-page; every industry page shares the document-to-approval flow."""
    if rel.startswith('office/for/'):
        return flow
    return BY_PAGE.get(rel)
