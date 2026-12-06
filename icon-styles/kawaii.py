# -*- coding: utf-8 -*-
"""日系可爱（kawaii）脑角色：平涂 + 黑五官 + 小短腿 + 头顶涂鸦。

参考风格：粉/紫平涂色块、无渐变、无重描边；五官是深墨色；
两颊淡红；头顶飘小螺旋 / ！/ ？；白色高光是几笔短弧。
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(os.path.dirname(HERE), 'icons')

INK = '#3A2F3E'          # 五官不是纯黑，偏暖墨
BLUE = '#7FB3F0'
RED = '#F2637E'
WHITE = '#FFFFFF'
CREAM = '#FFF9EE'

PINK = '#FFA8BE'
PURPLE = '#C1A5F2'
MINT = '#9EE3D6'
BUTTER = '#FFD98E'
SKY = '#A9D6FF'
LILAC = '#DBBFF7'

CLUSTER = [
    (34, 40, 19), (66, 40, 19),
    (28, 28, 11), (50, 24, 10), (72, 28, 11),
    (20, 54, 10), (80, 54, 10),
    (38, 65, 13), (62, 65, 13),
]

SHRINK = 'translate(50,47) scale(.80) translate(-50,-44)'


def svg(inner, w=100):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="{w}" height="{w}">'
            f'{inner}</svg>')


def tile(bg=CREAM, radius=26, inset=2):
    s = inset
    side = 100 - inset * 2
    return f'<rect x="{s}" y="{s}" width="{side}" height="{side}" rx="{radius}" fill="{bg}"/>'


def spark4(cx, cy, r, color, op=1.0):
    a, b = r, r * 0.26
    d = (f'M{cx},{cy - a} C{cx + r * .14},{cy - b} {cx + b},{cy - r * .14} {cx + a},{cy} '
         f'C{cx + b},{cy + r * .14} {cx + r * .14},{cy + b} {cx},{cy + a} '
         f'C{cx - r * .14},{cy + b} {cx - b},{cy + r * .14} {cx - a},{cy} '
         f'C{cx - b},{cy - r * .14} {cx - r * .14},{cy - b} {cx},{cy - a} Z')
    return f'<path d="{d}" fill="{color}" opacity="{op}"/>'


# ---------------------------------------------------------------- 头顶涂鸦
def doodle_spiral(cx, cy, r, color=INK, sw=2.6, turns=2.6):
    pts = []
    n = 26
    for i in range(n):
        t = i / (n - 1)
        a = t * turns * 2 * math.pi
        rr = r * (1 - t * 0.86)
        pts.append('%.1f,%.1f' % (cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    return (f'<path d="M{" L".join(pts)}" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def doodle_bang(cx, cy, s=1.0, color=BLUE):
    return (f'<rect x="{cx - 2.2 * s}" y="{cy - 9 * s}" width="{4.4 * s}" height="{11 * s}" rx="{2.2 * s}" '
            f'fill="{color}"/>'
            f'<circle cx="{cx}" cy="{cy + 5.6 * s}" r="{2.6 * s}" fill="{color}"/>')


def doodle_question(cx, cy, s=1.0, color=BLUE):
    d = (f'M{cx - 4.2 * s},{cy - 5 * s} C{cx - 4.2 * s},{cy - 10 * s} {cx + 4.2 * s},{cy - 10 * s} '
         f'{cx + 4.2 * s},{cy - 5 * s} C{cx + 4.2 * s},{cy - 1.4 * s} {cx},{cy - 1.4 * s} {cx},{cy + 2 * s}')
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{3 * s}" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy + 7 * s}" r="{2 * s}" fill="{color}"/>')


def doodle_zzz(cx, cy, s=1.0, color=PURPLE):
    o = []
    for i, k in enumerate((1.0, 0.78, 0.58)):
        x = cx + i * 5.4 * s
        y = cy - i * 4.2 * s
        o.append(f'<path d="M{x},{y} h{4.2 * s * k} l{-4.2 * s * k},{4.2 * s * k} h{4.2 * s * k}" '
                 f'fill="none" stroke="{color}" stroke-width="{2.4 * s}" stroke-linecap="round" '
                 f'stroke-linejoin="round"/>')
    return ''.join(o)


# ---------------------------------------------------------------- 表情
def face(expr, eye_y=44, dx=0):
    o = []
    if expr in ('dot', 'dotopen'):
        o.append(f'<ellipse cx="{39 + dx}" cy="{eye_y}" rx="3.1" ry="3.7" fill="{INK}"/>')
        o.append(f'<ellipse cx="{61 + dx}" cy="{eye_y}" rx="3.1" ry="3.7" fill="{INK}"/>')
    elif expr in ('happy', 'happyopen'):
        for x in (39, 61):
            o.append(f'<path d="M{x - 4.4 + dx},{eye_y - 0.6} C{x - 1.6 + dx},{eye_y - 5} '
                     f'{x + 1.6 + dx},{eye_y - 5} {x + 4.4 + dx},{eye_y - 0.6}" fill="none" '
                     f'stroke="{INK}" stroke-width="3.1" stroke-linecap="round"/>')
    elif expr == 'wink':
        o.append(f'<ellipse cx="{39 + dx}" cy="{eye_y}" rx="3.1" ry="3.7" fill="{INK}"/>')
        o.append(f'<path d="M56.6 + 0,{eye_y - 0.6}", fill="none"/>')
        o.append(f'<path d="M56.6,{eye_y - 0.6} C59.4,{eye_y - 5} 62.6,{eye_y - 5} 65.4,{eye_y - 0.6}" '
                 f'fill="none" stroke="{INK}" stroke-width="3.3" stroke-linecap="round"/>')

    if expr in ('dotopen', 'happyopen', 'open'):
        # 张嘴：黑口 + 红舌
        o.append(f'<path d="M45,{eye_y + 8} C45,{eye_y + 20} 55,{eye_y + 20} 55,{eye_y + 8} Z" fill="{INK}"/>')
        o.append(f'<path d="M47.4,{eye_y + 15.4} C48.6,{eye_y + 19.4} 51.4,{eye_y + 19.4} 52.6,{eye_y + 15.4} Z" '
                 f'fill="{RED}"/>')
    else:
        o.append(f'<path d="M46,{eye_y + 9} Q50,{eye_y + 14.6} 54,{eye_y + 9}" fill="none" stroke="{INK}" '
                 f'stroke-width="3" stroke-linecap="round"/>')
    return ''.join(o)


def cheeks(color='#FF5F86', op=.42, y=51):
    return (f'<ellipse cx="29" cy="{y}" rx="5" ry="3.4" fill="{color}" opacity="{op}"/>'
            f'<ellipse cx="71" cy="{y}" rx="5" ry="3.4" fill="{color}" opacity="{op}"/>')


def legs(color=INK, y=72, sw=2.9, ln=8.0):
    """两条细短腿 + 小脚"""
    return (f'<path d="M43,{y} l-0.8,{ln}" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round"/>'
            f'<path d="M{42.2 - 3},{y + ln} h5.6" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round"/>'
            f'<path d="M57,{y} l0.8,{ln}" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round"/>'
            f'<path d="M{57.8 - 2.6},{y + ln} h5.6" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round"/>')


def highlights(color=WHITE, op=.9):
    return (f'<path d="M33,26.6 C29.4,28.6 27.4,32 27.4,35.6" fill="none" stroke="{color}" '
            f'stroke-width="4.2" stroke-linecap="round" opacity="{op}"/>'
            f'<path d="M58.6,22.6 C61.4,23 63.6,24.6 64.8,26.8" fill="none" stroke="{color}" '
            f'stroke-width="3" stroke-linecap="round" opacity="{op}"/>')


def body(color, expr='happy', with_legs=False, hi=True, cheek=True):
    o = [f'<g transform="{SHRINK}">']
    o.append(f'<g fill="{color}">' + ''.join(
        f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in CLUSTER) + '</g>')
    if hi:
        o.append(highlights())
    if cheek:
        o.append(cheeks())
    o.append(face(expr))
    o.append('</g>')
    if with_legs:
        o.append(legs())
    return ''.join(o)


# ---------------------------------------------------------------- 8 款
def j1():
    """粉色 · 闭眼笑 · 小短腿 · 头顶螺旋"""
    return (tile(CREAM) + doodle_spiral(50, 15, 9) + body(PINK, 'happy', with_legs=True))


def j2():
    """紫色 · 圆眼张嘴 · ！与？"""
    return (tile(CREAM) + doodle_bang(26, 16, .9) + doodle_question(72, 16, .95)
            + body(PURPLE, 'dotopen'))


def j3():
    """薄荷 · 闭眼笑 · 小星星"""
    return (tile(CREAM) + spark4(24, 17, 7, BUTTER) + spark4(76, 20, 5, PINK, .9)
            + body(MINT, 'happy'))


def j4():
    """奶油黄 · 圆眼微笑 · ZZZ"""
    return (tile(CREAM) + doodle_zzz(62, 16, .9) + body(BUTTER, 'dot'))


def j5():
    """天蓝 · 圆眼张嘴 · 小短腿"""
    return (tile(CREAM) + body(SKY, 'dotopen', with_legs=True) + spark4(20, 22, 5, WHITE, .9))


def j6():
    """丁香紫 · 闭眼笑 · 两侧小螺旋"""
    return (tile(CREAM) + doodle_spiral(20, 20, 6, INK, 2.4, 2.0)
            + doodle_spiral(80, 20, 6, INK, 2.4, 2.0) + body(LILAC, 'happy'))


def j7():
    """粉色 · 圆眼张嘴 · 头顶感叹号"""
    return (tile(CREAM) + doodle_bang(50, 15, 1.0) + body(PINK, 'dotopen', with_legs=True))


def j8():
    """奶白脑 · 圆眼张嘴 · 粉色小星"""
    return (tile('#FFF1E4') + spark4(22, 20, 6, PINK) + spark4(78, 18, 5, PURPLE, .95)
            + body('#FFFDF8', 'dotopen', with_legs=True))


KAWAII = [
    ('K1', '粉脑闭眼笑', '粉色 + 闭眼笑 + 小短腿，头顶小螺旋。最贴参考图。', j1),
    ('K2', '紫脑张嘴', '紫色 + 圆眼看呆 + 张嘴，配 ！和 ？。', j2),
    ('K3', '薄荷脑', '薄荷绿 + 闭眼笑，两颗小星。', j3),
    ('K4', '奶油黄脑', '奶油黄 + 圆眼微笑，头顶 ZZZ。', j4),
    ('K5', '天蓝脑', '天蓝 + 张嘴 + 小短腿。', j5),
    ('K6', '丁香紫脑', '丁香紫 + 闭眼笑，两侧小螺旋。', j6),
    ('K7', '粉脑惊讶', '粉色 + 张嘴 + 小短腿，头顶大感叹号。', j7),
    ('K8', '奶白脑', '奶白身体 + 圆眼张嘴 + 小短腿，两侧彩色小星。', j8),
]


# ---------------------------------------------------------------- App 桌面图标
def app(bg, color, expr='happy', full=False, radius=22, ring=None):
    r = 0 if full else radius
    o = [f'<rect x="0" y="0" width="100" height="100" rx="{r}" fill="{bg}"/>']
    if ring:
        o.append(f'<rect x="1.4" y="1.4" width="97.2" height="97.2" rx="{max(0, r - 1)}" fill="none" '
                 f'stroke="{ring}" stroke-width="2.4"/>')
    o.append(f'<g transform="translate(50,52) scale(.84) translate(-50,-46)">{body(color, expr)}</g>')
    return ''.join(o)


def p1():
    return app('#FFF6E7', PINK, 'happy', ring='#F0DFC6')


def p2():
    return app(PINK, '#FFFFFF', 'dot')


def p3():
    return app(PURPLE, '#FFFFFF', 'happy')


def p4():
    return app(MINT, '#FFFFFF', 'dotopen')


def p5():
    return app('#FFFDF8', PURPLE, 'dot')


def p6():
    return app('#6B3FC7', BUTTER, 'dotopen')


APPS = [
    ('P1', '奶油底 · 粉脑', '暖奶油底 + 粉脑闭眼笑，和 App 内首页同一支。', p1),
    ('P2', '粉底 · 白脑', '粉底反白，货架上最软。', p2),
    ('P3', '紫底 · 白脑', '紫底反白，缩到 32px 也清楚。', p3),
    ('P4', '薄荷底 · 白脑', '薄荷底 + 白脑张嘴，清爽。', p4),
    ('P5', '白底 · 紫脑', '纯白底 + 紫脑，最素但最干净。', p5),
    ('P6', '深紫底 · 黄脑', '深紫 + 奶油黄，撞色最强、最跳。', p6),
]

if __name__ == '__main__':
    for code, name, desc, fn in KAWAII:
        open(os.path.join(ICONS, f'kawaii-{code.lower()}.svg'), 'w', encoding='utf-8').write(svg(fn()))
    print('已导出 8 个日系脑角色')
