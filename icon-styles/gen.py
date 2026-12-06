# -*- coding: utf-8 -*-
"""8 套图标风格预览生成器。
同一套字形（100x100 视窗），8 种皮肤。
role: 0=主色 1=辅色 2=点缀 3=线稿 4=幽灵(空格) 5=反白细节(数字/点)
"""
import os

# ---------------- 字形 ----------------
# 每条形如 (kind, params, role, open)
G = {}

G['slide'] = [
    ('r', (17, 17, 30, 30, 9), 0, False),
    ('r', (53, 17, 30, 30, 9), 1, False),
    ('r', (17, 53, 30, 30, 9), 1, False),
    ('r', (53, 53, 30, 30, 10), 4, True),      # 空格：虚线框
]

G['memory'] = [
    ('r', (18, 24, 34, 48, 10), 1, False),
    ('r', (46, 30, 34, 48, 10), 0, False),
    ('c', (63, 54, 6.5), 5, False),
]

G['link'] = [
    ('c', (23, 50, 13), 0, False),
    ('c', (77, 50, 13), 2, False),
    ('p', ('M36,50 H46 V33 H54 V67 H64 V50',), 3, True),
]

G['merge'] = [
    ('r', (17, 55, 27, 27, 9), 1, False),
    ('r', (56, 55, 27, 27, 9), 1, False),
    ('r', (32, 14, 36, 36, 13), 0, False),
]

G['schulte'] = [
    ('r', (15, 15, 21, 21, 6), 6, False), ('r', (39.5, 15, 21, 21, 6), 6, False), ('r', (64, 15, 21, 21, 6), 6, False),
    ('r', (15, 39.5, 21, 21, 6), 6, False), ('r', (39.5, 39.5, 21, 21, 6), 0, False), ('r', (64, 39.5, 21, 21, 6), 6, False),
    ('r', (15, 64, 21, 21, 6), 6, False), ('r', (39.5, 64, 21, 21, 6), 6, False), ('r', (64, 64, 21, 21, 6), 1, False),
]

G['flash'] = [
    ('p', ('M58,11 L25,56 H45 L41,89 L75,43 H55 Z',), 0, False),
]

G['sudoku'] = [
    ('r', (15, 15, 70, 70, 15), 3, True),
    ('p', ('M38.3,15 V85 M61.7,15 V85 M15,38.3 H85 M15,61.7 H85',), 3, True),
    ('r', (18, 18, 16, 16, 4), 0, False),
    ('r', (63, 44, 16, 16, 4), 1, False),
]

G['math'] = {
    'f': [
        ('p', ('M38,27 H62 V38 H73 V62 H62 V73 H38 V62 H27 V38 H38 Z',), 0, False),
    ],
    'l': [
        ('p', ('M27,50 H73',), 0, True),
        ('p', ('M50,27 V73',), 1, True),
    ],
}

G['maze'] = [
    ('r', (15, 15, 70, 70, 17), 3, True),
    ('p', ('M15,42 H52 V15',), 3, True),
    ('p', ('M52,68 H85',), 3, True),
    ('c', (28, 60, 7.5), 0, False),
    ('c', (69, 30, 6), 2, False),
]

G['pattern'] = [
    ('c', (23, 71, 10), 1, False),
    ('c', (50, 55, 13.5), 0, False),
    ('c', (77, 35, 17), 2, False),
]

G['stroop'] = {
    'f': [
        ('c', (37, 40, 21), 0, False),
        ('c', (63, 40, 21), 1, False),
        ('c', (50, 63, 21), 2, False),
    ],
    'l': [
        ('c', (31, 38, 19), 0, True),
        ('c', (69, 38, 19), 1, True),
        ('c', (50, 67, 19), 2, True),
    ],
}


def _medal(n):
    return [
        ('p', ('M32,10 L45,10 L51,45 L41,49 Z',), 1, False),
        ('p', ('M68,10 L55,10 L49,45 L59,49 Z',), 2, False),
        ('c', (50, 63, 25), 0, False),
        ('t', (50, 73, 26, str(n)), 5, False),
    ]


for _n in (3, 5, 8):
    G['iron%d' % _n] = _medal(_n)

REFRESH = [
    ('p', ('M76,50 A26,26 0 1 1 50,24',), 0, True),
    ('p', ('M43,15 L54,24 L43,33',), 0, True),
]

HUE = {
    'slide':   ('#9B5DE5', '#C9A3F3', '#FFC93C'),
    'memory':  ('#FF6B9D', '#FFA9C6', '#FFC93C'),
    'link':    ('#3CC5BC', '#8EE4DE', '#FF6B9D'),
    'merge':   ('#FF9F1C', '#FFC46B', '#4ECDC4'),
    'schulte': ('#5B8DEF', '#9EBDF8', '#FF6B9D'),
    'flash':   ('#F3B01F', '#FFD468', '#FF6B9D'),
    'sudoku':  ('#8A6BE0', '#BEA8F2', '#FFC93C'),
    'math':    ('#FF6B9D', '#FFA9C6', '#5B8DEF'),
    'maze':    ('#2FB8AE', '#87DCD6', '#FFC93C'),
    'pattern': ('#E06AA0', '#F1A8C6', '#4ECDC4'),
    'stroop':  ('#9B5DE5', '#FF6B9D', '#FFC93C'),
    'iron3':   ('#FF7B54', '#FFB49B', '#FFE0A6'),
    'iron5':   ('#5B8DEF', '#9EBDF8', '#D3E2FF'),
    'iron8':   ('#9B5DE5', '#C9A3F3', '#E7DAFF'),
}
INK = '#2A2440'


def _rgb(h):
    h = h.lstrip('#')
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def mk(h, f):
    r, g, b = _rgb(h)
    return '#%02X%02X%02X' % (int(r * f), int(g * f), int(b * f))


def lt(h, f):
    r, g, b = _rgb(h)
    return '#%02X%02X%02X' % (int(r + (255 - r) * f), int(g + (255 - g) * f), int(b + (255 - b) * f))


def des(h, f):
    r, g, b = _rgb(h)
    y = 0.299 * r + 0.587 * g + 0.114 * b
    return '#%02X%02X%02X' % (int(r + (y - r) * f), int(g + (y - g) * f), int(b + (y - b) * f))


# ---------------- 绘制 ----------------
def el_of(kind, params, attrs):
    if kind == 'r':
        x, y, w, h, rx = params
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" {attrs}/>'
    if kind == 'c':
        cx, cy, r = params
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" {attrs}/>'
    if kind == 'p':
        return f'<path d="{params[0]}" {attrs}/>'
    if kind == 't':
        x, y, size, txt = params
        return (f"<text x=\"{x}\" y=\"{y}\" font-family=\"Nunito,Arial,'PingFang SC',sans-serif\" "
                f'font-size="{size}" font-weight="900" text-anchor="middle" {attrs}>{txt}</text>')
    return ''


def draw(prims, mode, o):
    """mode: solid / line / mix / trace"""
    P, S, A = o['hue']
    sw = o.get('sw', 7)
    ink = o.get('ink', INK)
    dot = o.get('dot', '#FFFFFF')
    text = o.get('text', '#FFFFFF')
    ghost = o.get('ghost', '#EFE8DA')
    mono = o.get('mono')
    out = []
    for kind, params, role, is_open in prims:
        col = mono if mono else {0: P, 1: S, 2: A, 3: ink, 4: ghost, 5: dot, 6: o.get('ghost2', ghost)}[role]

        if kind == 't':
            out.append(el_of(kind, params, f'fill="{text}"'))
            continue

        if role == 4:      # 幽灵格：虚线描边
            out.append(el_of(kind, params,
                             f'fill="none" stroke="{col}" stroke-width="{sw * 0.9:.1f}" '
                             f'stroke-dasharray="5 5" stroke-linecap="round"'))
            continue

        stroked = is_open or role == 3 or mode == 'line'
        if mode == 'trace':                      # 手绘：淡彩填充 + 墨线
            if not is_open:
                out.append(el_of(kind, params,
                                 f'fill="{col}" fill-opacity="{0.62 if role == 6 else o.get("ghost_op",0.20)}" '
                                 f'stroke="none"'))
            out.append(el_of(kind, params,
                             f'fill="none" stroke="{ink if not mono else mono}" '
                             f'stroke-width="{sw * 0.34 if role == 6 else sw:.1f}" '
                             f'stroke-linecap="round" stroke-linejoin="round"'))
        elif stroked:
            out.append(el_of(kind, params,
                             f'fill="none" stroke="{col}" stroke-width="{sw}" '
                             f'stroke-linecap="round" stroke-linejoin="round"'))
        else:
            out.append(el_of(kind, params, f'fill="{col}"'))
    return ''.join(out)


def layer(prims, color, sw):
    """纯色剪影层（贴纸外描边用）"""
    out = []
    for kind, params, role, is_open in prims:
        if kind == 't':
            out.append(el_of(kind, params, f'fill="{color}"'))
        elif role == 6:
            continue
        elif role == 4:
            out.append(el_of(kind, params,
                             f'fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"'))
        else:
            out.append(el_of(kind, params, f'fill="{color}" stroke="{color}" stroke-width="{sw}" '
                                          f'stroke-linejoin="round" stroke-linecap="round"'))
    return ''.join(out)


def pick(prims, mono):
    """反白皮肤优先用线稿变体，避免色块粘成一团"""
    if isinstance(prims, dict):
        return prims['l'] if mono and 'l' in prims else prims['f']
    return prims


# ---------------- 8 种皮肤 ----------------
def sk_A(h, p, u):
    P, S, A = h
    bg = (f'<defs><linearGradient id="gA{u}" x1="0" y1="0" x2="0" y2="1">'
          f'<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="{lt(P,.90)}"/></linearGradient>'
          f'<filter id="fA{u}" x="-30%" y="-30%" width="170%" height="180%">'
          f'<feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="{mk(P,.5)}" flood-opacity=".20"/></filter></defs>'
          f'<rect x="2" y="2" width="96" height="96" rx="28" fill="url(#gA{u})"/>'
          f'<rect x="2" y="2" width="96" height="96" rx="28" fill="none" stroke="{lt(P,.70)}" stroke-width="2.5"/>'
          f'<circle cx="24" cy="22" r="15" fill="{A}" opacity=".15"/>')
    body = draw(p, 'mix', {'hue': h, 'sw': 6.5, 'ghost': lt(P, .72), 'ghost2': lt(P, .50), 'dot': '#FFFFFF', 'text': '#FFFFFF'})
    return bg + f'<g filter="url(#fA{u})">{body}</g>'


def sk_B(h, p, u):
    P, S, A = h
    bg = (f'<defs><linearGradient id="gB{u}" x1=".15" y1="0" x2=".85" y2="1">'
          f'<stop offset="0" stop-color="{lt(P,.14)}"/><stop offset="1" stop-color="{mk(P,.74)}"/></linearGradient>'
          f'<linearGradient id="hB{u}" x1="0" y1="0" x2="0" y2="1">'
          f'<stop offset="0" stop-color="#fff" stop-opacity=".5"/>'
          f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
          f'<rect x="2" y="2" width="96" height="96" rx="28" fill="url(#gB{u})"/>'
          f'<ellipse cx="50" cy="29" rx="39" ry="25" fill="url(#hB{u})"/>')
    return bg + draw(p, 'mix', {'hue': ('#FFFFFF', '#FFFFFF', '#FFFFFF'), 'sw': 7.5, 'ink': '#FFFFFF',
                                'dot': '#FFFFFF', 'ghost': 'rgba(255,255,255,.42)', 'ghost2': 'rgba(255,255,255,.26)', 'text': INK})


def sk_C(h, p, u):
    """贴纸：线稿整体做一次描边，色块逐个叠压（叠压处才有层叠感）"""
    P, S, A = h
    opts = {'hue': h, 'sw': 5, 'ghost': '#E6D9C2', 'ghost2': '#EFE6D6',
            'dot': '#FFFFFF', 'text': '#FFFFFF'}
    bg = (f'<defs><filter id="sC{u}" x="-30%" y="-30%" width="170%" height="180%">'
          f'<feDropShadow dx="0" dy="3" stdDeviation="2.2" flood-color="{INK}" '
          f'flood-opacity=".22"/></filter></defs>'
          '<rect x="1" y="1" width="98" height="98" rx="26" fill="#FFFCF4"/>'
          '<rect x="1" y="1" width="98" height="98" rx="26" fill="none" stroke="#F2E7D3" stroke-width="2"/>')
    ghosts = [q for q in p if q[2] in (4, 6)]
    lines = [q for q in p if q[2] == 3 or (q[3] and q[2] not in (4, 6))]
    filled = [q for q in p if q not in ghosts and q not in lines]
    body = ''.join(draw([q], 'mix', opts) for q in ghosts)
    if lines:
        body += layer(lines, INK, 12) + layer(lines, '#FFFFFF', 8) + draw(lines, 'mix', opts)
    for q in filled:
        body += layer([q], INK, 11) + layer([q], '#FFFFFF', 7.5) + draw([q], 'mix', opts)
    return bg + f'<g filter="url(#sC{u})">{body}</g>'


def sk_D(h, p, u):
    P, S, A = h
    bg = ('<rect x="1" y="1" width="98" height="98" rx="26" fill="#FFFBF0"/>'
          '<rect x="1" y="1" width="98" height="98" rx="26" fill="none" stroke="#E7DBC2" '
          'stroke-width="2" stroke-dasharray="7 6"/>')
    return bg + draw(p, 'trace', {'hue': (des(P, .12), des(S, .12), A), 'sw': 7.5, 'ink': INK,
                                  'dot': INK, 'text': INK, 'ghost': '#D8CCB4', 'ghost2': '#F0E6D2'})


def sk_E(h, p, u):
    P, S, A = h
    mP, mS, mA = des(P, .52), des(S, .52), des(A, .45)
    bg = (f'<rect x="2" y="2" width="96" height="96" rx="28" fill="{lt(des(P,.62),.87)}"/>'
          f'<rect x="2" y="2" width="96" height="96" rx="28" fill="none" '
          f'stroke="{lt(des(P,.6),.74)}" stroke-width="2"/>')
    return bg + draw(p, 'mix', {'hue': (mP, mS, mA), 'sw': 6.5, 'ink': '#574B66',
                                'dot': '#FFFDF8', 'text': '#FFFDF8', 'ghost': lt(mP, .74), 'ghost2': lt(mP, .80)})


def sk_F(h, p, u):
    P, S, A = h
    d = mk(P, .92)
    bg = '<rect x="1" y="1" width="98" height="98" rx="24" fill="#FFF9F0"/>'
    return bg + draw(p, 'mix', {'hue': (d, lt(P, .42), d), 'sw': 6.5, 'ink': d,
                                'dot': '#FFF9F0', 'text': '#FFF9F0', 'ghost': lt(P, .68), 'ghost2': lt(P, .80)})


def sk_G(h, p, u):
    P, S, A = h
    bg = (f'<defs><radialGradient id="gG{u}" cx=".34" cy=".20" r=".95">'
          f'<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="{lt(P,.88)}"/></radialGradient>'
          f'<linearGradient id="pG{u}" x1="0" y1="0" x2="0" y2="1">'
          f'<stop offset="0" stop-color="#FFFFFF" stop-opacity=".55"/>'
          f'<stop offset=".45" stop-color="#FFFFFF" stop-opacity=".10"/>'
          f'<stop offset="1" stop-color="{mk(P,.45)}" stop-opacity=".20"/></linearGradient>'
          f'<filter id="fG{u}" x="-30%" y="-30%" width="170%" height="180%">'
          f'<feDropShadow dx="0" dy="4" stdDeviation="3.4" flood-color="{mk(P,.55)}" '
          f'flood-opacity=".30"/></filter></defs>'
          f'<rect x="2" y="2" width="96" height="96" rx="28" fill="url(#gG{u})"/>')
    base = draw(p, 'mix', {'hue': h, 'sw': 6.5, 'ghost': lt(P, .74), 'ghost2': lt(P, .80), 'dot': '#FFFFFF', 'text': '#FFFFFF'})
    shade = ''
    for kind, params, role, is_open in p:      # 每个闭合形状叠一层上亮下暗，做出厚涂感
        if kind == 't' or is_open or role in (3, 4):
            continue
        shade += el_of(kind, params, f'fill="url(#pG{u})"')
    return bg + f'<g filter="url(#fG{u})">{base}{shade}</g>'


def sk_H(h, p, u):
    P, S, A = h
    bg = (f'<defs><filter id="bH{u}" x="-40%" y="-40%" width="180%" height="180%">'
          f'<feGaussianBlur stdDeviation="10"/></filter>'
          f'<clipPath id="cH{u}"><rect x="2" y="2" width="96" height="96" rx="28"/></clipPath></defs>'
          f'<rect x="2" y="2" width="96" height="96" rx="28" fill="#FFF4DF"/>'
          f'<g clip-path="url(#cH{u})" filter="url(#bH{u})">'
          f'<circle cx="26" cy="24" r="34" fill="{P}" opacity=".92"/>'
          f'<circle cx="78" cy="76" r="34" fill="{A}" opacity=".92"/>'
          f'<circle cx="76" cy="20" r="26" fill="{S}" opacity=".88"/></g>'
          f'<g clip-path="url(#cH{u})"><rect x="2" y="2" width="96" height="96" fill="#FFFFFF" '
          f'opacity=".30"/></g>')
    body = draw(p, 'line', {'hue': ('#FFFFFF', '#FFFFFF', '#FFFFFF'), 'sw': 8,
                            'ghost': 'rgba(255,255,255,.55)', 'ghost2': 'rgba(255,255,255,.30)', 'dot': '#FFFFFF',
                            'text': mk(P, .45), 'mono': '#FFFFFF'})
    return bg + body + (f'<rect x="2" y="2" width="96" height="96" rx="28" fill="none" '
                        f'stroke="#FFFFFF" stroke-width="3" opacity=".9"/>')


SKINS = [
    ('A', '奶油硬糖', 'Cream Gloss', '奶白到浅色渐变，实心图形 + 极轻投影。最稳，和白卡片最贴。', sk_A, False, {'c': '#6E4FD0', 'sw': 8}),
    ('B', '果冻糖块', 'Jelly', '双色渐变底 + 顶部高光，图形反白。甜度高但克制，像软糖。', sk_B, True, {'c': '#6E4FD0', 'sw': 8.5}),
    ('C', '描边贴纸', 'Sticker', '实心色块 + 粗白描边 + 深色硬边 + 下方投影，贴纸感最强。', sk_C, False, {'c': '#5B4A86', 'sw': 9}),
    ('D', '手绘蜡笔', 'Doodle', '米色纸底 + 墨线手绘 + 淡彩填充，最温柔。', sk_D, False, {'c': '#2A2440', 'sw': 7.5}),
    ('E', '莫兰迪柔雾', 'Morandi', '去饱和的雾面配色，无描边，安静不抢眼。', sk_E, False, {'c': '#7A6C88', 'sw': 8}),
    ('F', '双色扁平', 'Duotone', '严格两色（深 + 浅）、纯平、无阴影，最干净。', sk_F, False, {'c': '#6E4FD0', 'sw': 8}),
    ('G', '厚涂浮雕', 'Puffy', '每个色块叠上亮面与暗面，做出被压出来的立体感。', sk_G, False, {'c': '#6E4FD0', 'sw': 9.5}),
    ('H', '糖果玻璃', 'Glass', '磨砂底 + 模糊色团 + 白色线条，通透轻盈。', sk_H, True, {'c': '#6E4FD0', 'sw': 8.5}),
]

KEYS = ['slide', 'memory', 'link', 'merge', 'schulte', 'flash', 'sudoku',
        'math', 'maze', 'pattern', 'stroop', 'iron3', 'iron5', 'iron8']
NAMES = {'slide': '滑块归位', 'memory': '记忆配对', 'link': '图形连连', 'merge': '数字合成',
         'schulte': '舒尔特', 'flash': '快闪记忆', 'sudoku': '数独', 'math': '速算冲刺',
         'maze': '迷宫逃脱', 'pattern': '找规律', 'stroop': '色词干扰',
         'iron3': '铁人三项', 'iron5': '铁人五项', 'iron8': '铁人八项'}

_SEQ = [0]


def _svg(hue_key, prims, fn, mono, size=None):
    _SEQ[0] += 1
    u = str(_SEQ[0])
    wh = f' width="{size}" height="{size}"' if size else ''
    return (f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"{wh}>'
            + fn(hue_key, pick(prims, mono), u) + '</svg>')


def ico(k, fn, mono, size=None):
    return _svg(HUE[k], G[k], fn, mono, size)


def refglyph(code, size=None):
    """刷新按钮用的纯图形版本：不带底块，避免按钮里出现框中框"""
    cfg = {s0[0]: s0[6] for s0 in SKINS}[code]
    _SEQ[0] += 1
    u = str(_SEQ[0])
    c = cfg['c']
    wh = f' width="{size}" height="{size}"' if size else ''
    body = draw(REFRESH, 'line', {'hue': (c, c, c), 'sw': cfg['sw'], 'mono': c})
    return f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"{wh}>{body}</svg>'



# ---------------- 预览页 ----------------
def build():
    h = ['''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>图标风格方案 · 多巴胺脑力锻炼营</title><style>
*{box-sizing:border-box}
body{margin:0;background:#F6EEDD;color:#2A2440;
 font-family:'Nunito','PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;-webkit-text-size-adjust:100%}
.wrap{max-width:1060px;margin:0 auto;padding:24px 16px 56px}
h1{font-size:clamp(21px,4.6vw,30px);font-weight:900;text-align:center;margin:4px 0 6px}
.lead{text-align:center;color:#6B6480;font-weight:700;font-size:13px;line-height:1.7;margin:0 0 16px}
.lead b{color:#9B5DE5}
.ovw{background:#fff;border-radius:22px;padding:14px 14px 8px;box-shadow:0 12px 30px rgba(90,70,140,.10)}
.ovw .t{font-size:11.5px;font-weight:900;color:#9C93AE;letter-spacing:.4px;margin:2px 0 8px}
.ovr{display:flex;align-items:center;gap:10px;padding:7px 4px;border-top:1px dashed #F0E6D6;flex-wrap:wrap}
.ovr .c{font-size:11px;font-weight:900;color:#fff;background:#9B5DE5;border-radius:7px;padding:2px 7px;min-width:22px;text-align:center}
.ovr .n{font-size:12.5px;font-weight:900;width:72px;flex:none}
.ovr .ic{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.ovr .ic svg{width:32px;height:32px;border-radius:10px}
.ovr .rfg{width:32px;height:32px;display:inline-flex;align-items:center;justify-content:center;border-radius:10px;background:#fff;box-shadow:0 4px 10px rgba(90,70,140,.12)}
.ovr .rfg svg{width:22px;height:22px}
@media(max-width:560px){
.ovr{gap:8px;padding:6px 2px}
.ovr .ic{gap:6px}
.ovr .ic svg{width:26px;height:26px}
.ovr .rfg{width:26px;height:26px}
.ovr .rfg svg{width:18px;height:18px}
.ovr .n{width:58px;font-size:11px}
.sizes{gap:9px}
.rows{gap:10px}
.cards{gap:8px}
.card{padding:9px 8px}
.card .ico{width:42px;height:42px}
.card .nm{font-size:12px}
}
.cmp{width:58px;height:58px;display:inline-flex;align-items:center;justify-content:center;border-radius:16px;background:#fff;box-shadow:0 6px 16px rgba(90,70,140,.12)}
.sec{margin:26px 0 0;background:#fff;border-radius:24px;padding:18px 16px 20px;box-shadow:0 12px 30px rgba(90,70,140,.10)}
.head{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.tag{font-size:12px;font-weight:900;color:#fff;background:#9B5DE5;border-radius:9px;padding:3px 9px}
.head h2{font-size:19px;font-weight:900;margin:0}
.head .en{font-size:12px;font-weight:800;color:#B0A9C0;letter-spacing:.6px}
.desc{font-size:12.5px;color:#6B6480;font-weight:700;line-height:1.55;margin:6px 0 14px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
@media(min-width:620px){.cards{grid-template-columns:repeat(4,1fr);gap:12px}}
@media(min-width:900px){.cards{grid-template-columns:repeat(5,1fr)}}
.card{background:#fff;border-radius:18px;padding:11px 10px;box-shadow:0 8px 18px rgba(90,70,140,.10);display:flex;flex-direction:column}
.card .ico{width:46px;height:46px;border-radius:13px;display:block}
.card .nm{font-weight:900;font-size:13px;margin-top:6px}
.rows{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:16px;padding-top:14px;border-top:1px dashed #EDE3D2}
.rl{font-size:11.5px;font-weight:900;color:#9C93AE;width:100%;margin-bottom:-2px}
.btn{width:46px;height:46px;border-radius:14px;border:none;background:#fff;box-shadow:0 6px 16px rgba(90,70,140,.14);
 display:flex;align-items:center;justify-content:center;color:#6E4FD0}
.btn svg{width:26px;height:26px}
.sizes{display:flex;align-items:flex-end;gap:12px;flex-wrap:wrap}
.sizes svg{border-radius:9px}
.inline{display:flex;align-items:center;gap:7px;background:#F2EFF8;border-radius:12px;padding:7px 11px;
 font-weight:800;font-size:12px;color:#5b4a86}
.inline svg{width:22px;height:22px;border-radius:7px}
.note{background:#fff;border-radius:18px;padding:15px 17px;font-size:13px;color:#5b4a86;font-weight:700;
 line-height:1.75;box-shadow:0 10px 24px rgba(90,70,140,.10);margin-top:22px}
code{background:#F2EFF8;padding:1px 5px;border-radius:5px;font-size:12px}
</style></head><body><div class="wrap">
<h1>图标风格 · 8 套方案</h1>
<p class="lead">同一套字形，8 种皮肤。回复编号即可（如 <b>A</b>）。刷新图标在每套底部也一并换了。</p>''']
    h.append('<div class="ovw"><div class="t">一眼对比（32px）</div>')
    for code, name, en, desc, fn, mono, rc in SKINS:
        h.append(f'<div class="ovr"><span class="c">{code}</span><span class="n">{name}</span><span class="ic">')
        for k in ['slide', 'memory', 'merge', 'sudoku', 'math', 'maze', 'pattern', 'iron3']:
            h.append(ico(k, fn, mono))
        h.append(f'<span class="rfg">{refglyph(code)}</span>')
        h.append('</span></div>')
    h.append('</div>')

    for code, name, en, desc, fn, mono, rc in SKINS:
        h.append(f'<section class="sec"><div class="head"><span class="tag">{code}</span>'
                 f'<h2>{name}</h2><span class="en">{en}</span></div><p class="desc">{desc}</p><div class="cards">')
        for k in KEYS:
            h.append(f'<div class="card">{ico(k, fn, mono)}<span class="nm">{NAMES[k]}</span></div>')
        h.append('</div><div class="rows"><span class="rl">刷新 / 重新开始 —— 按钮里的实际效果</span>'
                 f'<button class="btn">{refglyph(code, 26)}</button>'
                 f'<button class="btn">{refglyph(code, 22)}</button>'
                 f'<span class="inline">{refglyph(code, 20)}换一局</span>'
                 f'<span class="cmp">{refglyph(code, 40)}</span>'
                 f'<span class="cmp" style="background:#F2EFF8">{refglyph(code, 40)}</span>'
                 '<button class="btn" style="background:#F2EFF8;color:#5b4a86;font-size:22px;'
                 'font-weight:900;padding-bottom:2px">‹</button>'
                 '</div><div class="rows"><span class="rl">缩到 24 / 32 / 40 px 还认得出吗</span><div class="sizes">'
                 + ico('sudoku', fn, mono, 24) + ico('sudoku', fn, mono, 32) + ico('sudoku', fn, mono, 40)
                 + ico('math', fn, mono, 24) + ico('math', fn, mono, 32) + ico('math', fn, mono, 40)
                 + ico('maze', fn, mono, 24) + ico('maze', fn, mono, 32) + ico('maze', fn, mono, 40)
                 + '</div></div></section>')

    h.append('''<div class="note"><b>怎么看：</b>先看"一眼对比"里 9 个是否像一个家族，再看每套底部小尺寸有没有糊。<br>
回复编号就行，我会把选中那套生成为正式 <code>icons/*.svg</code>，替换掉现在混用的 6 张 PNG + 1 个 SVG + 5 段 base64，刷新图标统一，跑完回归测试再发版。</div>
</div></body></html>''')
    return ''.join(h)


if __name__ == '__main__':
    out = build()
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html')
    open(p, 'w', encoding='utf-8').write(out)
    print('written', p, len(out))
