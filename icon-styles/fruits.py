# -*- coding: utf-8 -*-
"""水果图标（12 种）× 4 种处理 + 卡背 6 款，输出一页可选预览。

设计前提：水果显示在记忆配对 / 图形连连看的彩色格子里，
所以图形本身不带底块，只做形体 + 高光，避免格子套格子。
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- 调色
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


# ---------------------------------------------------------------- 水果字形
# 每个水果 = 若干 part：(kind, params, role)
# kind: p=path  c=circle  e=ellipse  r=rect
# role: body 主色 / body2 副色 / leaf 叶 / stem 梗 / dark 深色细节 / light 高光 / accent 点缀
F = {}

F['apple'] = [
    ('p', ('M50,35 C43,26 31,26 25,35 C17,46 21,71 33,81 C39,86 46,83 50,81 '
           'C54,83 61,86 67,81 C79,71 83,46 75,35 C69,26 57,26 50,35 Z',), 'body'),
    ('p', ('M50,36 C50,27 53,20 59,16',), 'stem'),
    ('p', ('M58,20 C66,10 79,11 82,17 C75,25 64,26 58,20 Z',), 'leaf'),
    ('e', (40, 50, 7.5, 11, -18), 'light'),
]

F['lemon'] = [
    # 两头尖的柠檬，和橙子拉开区别
    ('p', ('M14,56 C19,56 21,53 23,50 C29,38 38,32 50,32 C62,32 71,38 77,50 '
           'C79,53 81,56 86,56 C81,56 79,59 77,62 C71,74 62,80 50,80 '
           'C38,80 29,74 23,62 C21,59 19,56 14,56 Z',), 'body'),
    ('p', ('M44,32 C46,26 49,23 53,22',), 'stem'),
    ('p', ('M52,25 C60,16 71,18 74,24 C67,31 57,31 52,25 Z',), 'leaf'),
    ('p', ('M28,50 C32,42 39,37 46,36',), 'light'),
    ('c', (26, 62, 2.2), 'light'),
]

F['grape'] = [
    ('p', ('M50,26 C52,33 55,36 60,38',), 'stem'),
    ('p', ('M58,22 C66,13 79,15 82,21 C75,28 64,28 58,22 Z',), 'leaf'),
    ('c', (38, 44, 11), 'body'), ('c', (62, 44, 11), 'body'),
    ('c', (26, 58, 10.5), 'body2'), ('c', (50, 57, 11.5), 'body'), ('c', (74, 58, 10.5), 'body2'),
    ('c', (38, 70, 10.5), 'body2'), ('c', (62, 70, 10.5), 'body'),
    ('c', (50, 82, 9.5), 'body2'),
    ('c', (34, 40, 3.4), 'light'), ('c', (46, 53, 3.2), 'light'),
]

F['watermelon'] = [
    ('p', ('M10,76 A40,40 0 0 1 90,76 Z',), 'body2'),
    ('p', ('M17,76 A33,33 0 0 1 83,76 Z',), 'light'),
    ('p', ('M20,76 A30,30 0 0 1 80,76 Z',), 'body'),
    ('c', (36, 66, 2.6), 'dark'), ('c', (50, 62, 2.6), 'dark'), ('c', (64, 66, 2.6), 'dark'),
    ('c', (43, 73, 2.6), 'dark'), ('c', (57, 73, 2.6), 'dark'),
]

F['strawberry'] = [
    ('p', ('M50,86 C32,78 21,62 23,47 C25,34 37,31 50,36 C63,31 75,34 77,47 '
           'C79,62 68,78 50,86 Z',), 'body'),
    ('p', ('M50,36 C50,28 50,22 50,17',), 'stem'),
    ('p', ('M50,30 C40,29 33,24 30,18 C40,15 48,20 50,26 C52,20 60,15 70,18 '
           'C67,24 60,29 50,30 Z',), 'leaf'),
    ('e', (36, 52, 3.6, 4.6), 'light'),
    ('c', (40, 60, 2.2), 'dark'), ('c', (58, 60, 2.2), 'dark'),
    ('c', (50, 70, 2.2), 'dark'), ('c', (33, 71, 2.2), 'dark'), ('c', (66, 71, 2.2), 'dark'),
    ('c', (50, 50, 2.2), 'dark'),
]

F['cherry'] = [
    ('p', ('M34,66 C34,48 42,34 56,26',), 'stem'),
    ('p', ('M66,62 C66,46 62,34 56,26',), 'stem'),
    ('p', ('M56,26 C66,18 78,20 81,26 C74,33 63,33 56,26 Z',), 'leaf'),
    ('c', (33, 71, 14), 'body'), ('c', (67, 67, 14), 'body2'),
    ('e', (28, 65, 4, 6, -20), 'light'), ('e', (62, 61, 4, 6, -20), 'light'),
]

F['peach'] = [
    ('p', ('M50,34 C41,25 26,29 24,45 C22,63 36,81 50,85 C64,81 78,63 76,45 '
           'C74,29 59,25 50,34 Z',), 'body'),
    ('p', ('M50,38 C52,50 52,66 50,80',), 'light'),
    ('p', ('M50,34 C50,26 53,20 59,16',), 'stem'),
    ('p', ('M58,20 C66,11 78,13 81,19 C75,26 64,27 58,20 Z',), 'leaf'),
]

def _kiwi():
    import math
    lines, seeds = [], []
    for i in range(8):
        a = math.pi * 2 * i / 8 - 0.35
        lines.append('M%.1f,%.1f L%.1f,%.1f' % (50 + math.cos(a) * 10, 56 + math.sin(a) * 10,
                                                 50 + math.cos(a) * 18, 56 + math.sin(a) * 18))
        b = a + math.pi / 8
        seeds.append(('c', (50 + math.cos(b) * 22, 56 + math.sin(b) * 22, 2.1), 'dark'))
    return [
        ('c', (50, 56, 30), 'body'),          # 外皮
        ('c', (50, 56, 26.5), 'body2'),       # 果肉
        ('c', (50, 56, 8), 'light'),          # 白心
        ('k', (' '.join(lines), 2.4), 'light'),   # 放射纹
    ] + seeds


F['kiwi'] = _kiwi()

F['orange'] = [
    ('c', (50, 58, 29), 'body'),
    ('c', (50, 30, 4), 'stem'),           # 顶部小蒂
    ('p', ('M54,26 C62,17 74,19 77,25 C70,32 60,32 54,26 Z',), 'leaf'),
    ('e', (37, 44, 8, 5.5, -30), 'light'),
    ('c', (66, 72, 2.6), 'dark'),         # 果皮小点，和柠檬区分
    ('c', (58, 79, 2.2), 'dark'),
]

F['banana'] = [
    # 用一根粗圆头弧线做香蕉本体，比方块路径更圆润
    ('p', ('M25,19 C27,52 50,75 81,75 C55,59 41,37 25,19 Z',), 'body'),
    ('c', (25, 19, 3.8), 'stem'),
    ('c', (81, 75, 3.0), 'stem'),
    ('k', ('M38,33 C40,52 55,66 69,68', 4.6), 'light'),
]

F['blueberry'] = [
    ('c', (36, 64, 15), 'body'),
    ('c', (64, 60, 13), 'body2'),
    ('c', (50, 44, 12.5), 'body'),
    ('p', ('M50,36 l2,4 4.6,-1 -2.8,3.5 3.4,3 -4.3,.6 .5,4.3 -3.4,-2.8 '
           '-3.4,2.8 .5,-4.3 -4.3,-.6 3.4,-3 -2.8,-3.5 4.6,1 z',), 'dark'),
    ('c', (66, 52, 2.2), 'dark'),
    ('c', (31, 56, 2.2), 'dark'),
    ('e', (31, 58, 4, 3, -30), 'light'),
]

F['pear'] = [
    ('p', ('M50,26 C57,26 59,33 58,39 C57,45 65,47 70,55 C77,67 70,82 50,82 '
           'C30,82 23,67 30,55 C35,47 43,45 42,39 C41,33 43,26 50,26 Z',), 'body'),
    ('p', ('M50,27 C50,21 52,16 57,13',), 'stem'),
    ('p', ('M56,17 C64,9 76,11 79,17 C72,24 62,24 56,17 Z',), 'leaf'),
    ('e', (38, 62, 6, 9, -18), 'light'),
]

HUE = {
    'apple':      ('#EF476F', '#FFFFFF', '#4CAF50'),
    'lemon':      ('#FFC93C', '#FFFFFF', '#8CC63F'),
    'grape':      ('#9B5DE5', '#C9A3F3', '#4CAF50'),
    'watermelon': ('#FF5E7E', '#2FB86E', '#FFFFFF'),
    'strawberry': ('#FF4D6D', '#FFFFFF', '#4CAF50'),
    'cherry':     ('#E23E57', '#F2708A', '#4CAF50'),
    'peach':      ('#FF9E7A', '#FFE0D2', '#4CAF50'),
    'kiwi':       ('#A9744F', '#8FC93A', '#FFFFFF'),
    'orange':     ('#FF8A3D', '#FFFFFF', '#4CAF50'),
    'banana':     ('#FFCF3F', '#FFFFFF', '#B08430'),
    'blueberry':  ('#5B6ED6', '#7C8CE8', '#FFFFFF'),
    'pear':       ('#A8CE5A', '#FFFFFF', '#4CAF50'),
}
ORDER = ['apple', 'lemon', 'grape', 'watermelon', 'strawberry', 'cherry',
         'peach', 'kiwi', 'orange', 'banana', 'blueberry', 'pear']
NAMES = {'apple': '苹果', 'lemon': '柠檬', 'grape': '葡萄', 'watermelon': '西瓜',
         'strawberry': '草莓', 'cherry': '樱桃', 'peach': '桃子', 'kiwi': '猕猴桃',
         'orange': '橙子', 'banana': '香蕉', 'blueberry': '蓝莓', 'pear': '梨'}

_U = [0]


def _uid(p):
    _U[0] += 1
    return f'{p}{_U[0]}'


def _el(kind, params, attrs):
    if kind == 'p':
        return f'<path d="{params[0]}" {attrs}/>'
    if kind == 'k':      # 粗描边路径：香蕉这类用弧线做本体更圆
        return (f'<path d="{params[0]}" fill="none" stroke-width="{params[1]}" '
                f'stroke-linecap="round" {attrs}/>')
    if kind == 'c':
        cx, cy, r = params
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" {attrs}/>'
    if kind == 'e':
        cx, cy, rx, ry = params[:4]
        rot = f' transform="rotate({params[4]} {cx} {cy})"' if len(params) > 4 else ''
        return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"{rot} {attrs}/>'
    return ''


def _attrs(kind, color, extra=''):
    """粗描边路径用 stroke 上色，其余用 fill"""
    if kind == 'k':
        return f'stroke="{color}" {extra}'
    return f'fill="{color}" {extra}'


def _role_color(role, hue):
    P, S, L = hue
    return {'body': P, 'body2': S, 'leaf': L, 'stem': mk(L, .62),
            'dark': mk(P, .48), 'light': '#FFFFFF', 'accent': '#FFC93C'}[role]


# ---------------------------------------------------------------- 4 种处理
def fruit(f, skin):
    hue = HUE[f]
    P, S, L = hue
    parts = F[f]

    if skin == 'candy':          # 奶糖实心：纯色 + 高光 + 极轻投影
        u = _uid('cf')
        out = [f'<defs><filter id="{u}" x="-30%" y="-30%" width="170%" height="180%">'
               f'<feDropShadow dx="0" dy="2.4" stdDeviation="2.6" flood-color="{mk(P, .5)}" '
               f'flood-opacity=".22"/></filter></defs>', f'<g filter="url(#{u})">']
        for kind, params, role in parts:
            c = _role_color(role, hue)
            if role == 'light':
                out.append(_el(kind, params, _attrs(kind, c, 'opacity=".75"' if kind == 'k' else 'fill-opacity=".75"')))
            elif role == 'dark':
                out.append(_el(kind, params, _attrs(kind, mk(P, .55))))
            elif role == 'stem':
                if kind == 'k':
                    out.append(_el(kind, params, f'stroke="{c}"'))
                else:
                    out.append(_el(kind, params,
                                   f'fill="{c}"'))
            else:
                out.append(_el(kind, params, _attrs(kind, c)))
        out.append('</g>')
        return ''.join(out)

    if skin == 'sticker':        # 贴纸：色块 + 白边 + 细墨线 + 投影
        u = _uid('sf')
        out = [f'<defs><filter id="{u}" x="-30%" y="-30%" width="170%" height="180%">'
               f'<feDropShadow dx="0" dy="2.6" stdDeviation="2" flood-color="{INK}" '
               f'flood-opacity=".20"/></filter></defs>', f'<g filter="url(#{u})">']
        for kind, params, role in parts:
            if role == 'light':
                continue
            c = _role_color(role, hue)
            if kind == 'k':
                w = params[1]
                base = (params[0],)
                out.append(_el('k', (params[0], w + 9.6), f'stroke="{INK}"'))
                out.append(_el('k', (params[0], w + 4.6), 'stroke="#FFFFFF"'))
                out.append(_el('k', (params[0], w), f'stroke="{c}"'))
                continue
            if role == 'stem':
                d = f'fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"'
                e = f'fill="none" stroke="#fff" stroke-width="6.6" stroke-linecap="round"'
                g = f'fill="none" stroke="{c}" stroke-width="4.2" stroke-linecap="round"'
                out.append(_el(kind, params, d) + _el(kind, params, e) + _el(kind, params, g))
                continue
            out.append(_el(kind, params, f'fill="{c}" stroke="{INK}" stroke-width="4.4" '
                                         f'stroke-linejoin="round" paint-order="stroke"'))
            out.append(_el(kind, params, f'fill="none" stroke="#fff" stroke-width="2.2" '
                                         f'stroke-linejoin="round"'))
        out.append('</g>')
        return ''.join(out)

    if skin == 'line':           # 线稿：单色描边 + 浅填充
        out = []
        for kind, params, role in parts:
            c = _role_color(role, hue)
            if kind == 'k':
                out.append(_el('k', (params[0], params[1] * 0.56 if role == 'body' else params[1] * 0.4),
                               f'stroke="{P if role == "body" else mk(P, .55)}"'))
                continue
            if role in ('body', 'body2'):
                out.append(_el(kind, params, f'fill="{c}" fill-opacity=".22" stroke="{P}" '
                                             f'stroke-width="6.2" stroke-linejoin="round"'))
            elif role == 'leaf':
                out.append(_el(kind, params, f'fill="{L}" fill-opacity=".55" stroke="{mk(L, .7)}" '
                                             f'stroke-width="4.4" stroke-linejoin="round"'))
            elif role == 'stem':
                out.append(_el(kind, params, f'fill="none" stroke="{mk(L, .58)}" stroke-width="6" '
                                             f'stroke-linecap="round"'))
            elif role == 'light':
                out.append(_el(kind, params, f'fill="none" stroke="{mk(P, .55)}" '
                                             f'stroke-width="4" stroke-linecap="round"'))
            else:
                out.append(_el(kind, params, f'fill="{mk(P, .5)}"'))
        return ''.join(out)

    # puffy：厚涂——每个色块叠一层上亮下暗
    if skin == 'puffy':
        u = _uid('pf')
        out = [f'<defs><linearGradient id="p{u}" x1="0" y1="0" x2="0" y2="1">'
               f'<stop offset="0" stop-color="#FFFFFF" stop-opacity=".52"/>'
               f'<stop offset=".46" stop-color="#FFFFFF" stop-opacity=".08"/>'
               f'<stop offset="1" stop-color="#000000" stop-opacity=".16"/></linearGradient>'
               f'<filter id="s{u}" x="-30%" y="-30%" width="170%" height="180%">'
               f'<feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="{mk(P, .55)}" '
               f'flood-opacity=".28"/></filter></defs>', f'<g filter="url(#s{u})">']
        for kind, params, role in parts:
            c = _role_color(role, hue)
            if kind == 'k':
                out.append(_el('k', params, f'stroke="{c}"'))
                out.append(_el('k', params, f'stroke="url(#p{u})"'))
                continue
            if role == 'light':
                out.append(_el(kind, params, f'fill="#FFFFFF" fill-opacity=".60"'))
            elif role == 'dark':
                out.append(_el(kind, params, f'fill="{mk(P, .55)}"'))
            elif role == 'stem':
                out.append(_el(kind, params,
                               f'fill="none" stroke="{mk(L, .62)}" stroke-width="6" stroke-linecap="round"'))
            else:
                out.append(_el(kind, params, f'fill="{c}"'))
                out.append(_el(kind, params, f'fill="url(#p{u})"'))
        out.append('</g>')
        return ''.join(out)

    # jelly：果冻渐变 + 顶部高光
    u = _uid('jf')
    out = [f'<defs><linearGradient id="g{u}" x1=".2" y1="0" x2=".8" y2="1">'
           f'<stop offset="0" stop-color="{lt(P, .30)}"/>'
           f'<stop offset=".55" stop-color="{P}"/>'
           f'<stop offset="1" stop-color="{mk(P, .82)}"/></linearGradient>'
           f'<linearGradient id="h{u}" x1=".2" y1="0" x2=".8" y2="1">'
           f'<stop offset="0" stop-color="{lt(S, .30)}"/>'
           f'<stop offset=".55" stop-color="{S}"/>'
           f'<stop offset="1" stop-color="{mk(S, .82)}"/></linearGradient>'
           f'<filter id="s{u}" x="-30%" y="-30%" width="170%" height="180%">'
           f'<feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="{mk(P, .5)}" '
           f'flood-opacity=".26"/></filter></defs>', f'<g filter="url(#s{u})">']
    for kind, params, role in parts:
        if kind == 'k':
            out.append(_el('k', params, f'stroke="url(#g{u})"'))
            continue
        if role == 'light':
            out.append(_el(kind, params, f'fill="#FFFFFF" fill-opacity=".55"'))
        elif role == 'dark':
            out.append(_el(kind, params, f'fill="{mk(P, .55)}"'))
        elif role == 'stem':
            out.append(_el(kind, params,
                           f'fill="none" stroke="{mk(L, .62)}" stroke-width="6" stroke-linecap="round"'))
        elif role == 'leaf':
            out.append(_el(kind, params, f'fill="{L}"'))
        elif role == 'body2':
            out.append(_el(kind, params, f'fill="url(#h{u})"'))
        else:
            out.append(_el(kind, params, f'fill="url(#g{u})"'))
    out.append('</g>')
    return ''.join(out)


SKINS = [
    ('F1', '奶糖实心', '纯色形体 + 白色高光 + 极轻投影，和主图标同一套语言。'),
    ('F2', '描边贴纸', '色块 + 白边 + 细墨线 + 投影，贴纸感最强，小尺寸最清晰。'),
    ('F3', '厚涂浮雕', '每个色块叠上亮面与暗面，圆润有实体感，最"糖"。'),
    ('F4', '果冻渐变', '上亮下深的渐变 + 顶部高光，清爽、通透。'),
    ('F5', '奶油线稿', '单色描边 + 浅填充，最克制，适合后期做主题皮肤。'),
]
