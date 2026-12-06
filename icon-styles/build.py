# -*- coding: utf-8 -*-
"""按 A（奶油硬糖）皮肤导出正式图标 + 统一 UI 图标集。

产出：
  icons/proj-*.svg / icons/iron{3,5,8}.svg   游戏与铁人模式图标（100 视窗）
  icons/brand.svg, icons/icon.svg            App 图标（含 PWA 各尺寸 PNG）
  ui-glyph.js / ui-glyph.patch.json          UI 图标片段（供 index.html 注入）

只依赖 gen.py 的字形与 A 皮肤，保证和预览页完全一致。
"""
import os
import re
import gen

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ICONS = os.path.join(ROOT, 'icons')

# ---------------------------------------------------------------- 基础
def svg(body, size=None, vb='0 0 100 100'):
    wh = f' width="{size}" height="{size}"' if size else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{wh}>{body}</svg>'


def tile(key):
    """一个游戏/铁人图标：A 皮肤 + 该游戏配色"""
    prims = gen.G[key]['f'] if isinstance(gen.G[key], dict) else gen.G[key]
    return svg(gen.sk_A(gen.HUE[key], prims, '0'))


def sparkle_path(cx, cy, r, k=0.30):
    """四角星（内凹）：从中心 + 半径算出路径"""
    a, b = r, r * k          # 顶点 / 控制点
    return (f'M{cx},{cy-a} C{cx+r*0.16},{cy-b} {cx+b},{cy-r*0.16} {cx+a},{cy} '
            f'C{cx+b},{cy+r*0.16} {cx+r*0.16},{cy+b} {cx},{cy+a} '
            f'C{cx-r*0.16},{cy+b} {cx-b},{cy+r*0.16} {cx-a},{cy} '
            f'C{cx-b},{cy-r*0.16} {cx-r*0.16},{cy-b} {cx},{cy-a} Z')


BRAND_HUE = ('#9B5DE5', '#FF6B9D', '#FFC93C')


def _brand_body(rx, cap, bleed):
    """cap<1 时把火花整体缩小（maskable 需要留安全区）"""
    P, S, A = BRAND_HUE
    prof = _profile(P, S, A, rx, bleed)
    prims = [
        ('p', (sparkle_path(48, 50, 42 * cap),), 0, False),
        ('p', (sparkle_path(78, 22, 13 * cap),), 2, False),
        ('c', (21 + (1 - cap) * 8, 80 - (1 - cap) * 6, 6 * cap), 1, False),
        ('c', (84, 64 - (1 - cap) * 6, 3.6 * cap), 1, False),
    ]
    return gen.sk_A(BRAND_HUE, prims, '0')


def _profile(P, S, A, rx, bleed):
    return None


def _brand_svg(rx, cap, w=100, inset=2):
    """紫底反白火花：小尺寸也够醒目；maskable 用满版 + 缩小图形"""
    P, S, A = BRAND_HUE
    u = 'b%d%d' % (rx, int(cap * 100))
    x, y, side = inset, inset, w - inset * 2
    bg = (f'<defs><linearGradient id="g{u}" x1=".15" y1="0" x2=".85" y2="1">'
          f'<stop offset="0" stop-color="{gen.lt(P, .10)}"/>'
          f'<stop offset="1" stop-color="{gen.mk(P, .78)}"/></linearGradient>'
          f'<linearGradient id="h{u}" x1="0" y1="0" x2="0" y2="1">'
          f'<stop offset="0" stop-color="#FFFFFF" stop-opacity=".34"/>'
          f'<stop offset=".5" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>'
          f'<rect x="{x}" y="{y}" width="{side}" height="{side}" rx="{rx}" fill="url(#g{u})"/>'
          f'<rect x="{x}" y="{y}" width="{side}" height="{side}" rx="{rx}" fill="url(#h{u})"/>')
    prims = [
        ('p', (sparkle_path(48, 50, 41 * cap),), 'spark'),
        ('p', (sparkle_path(78, 22, 12.5 * cap),), 'accent'),
        ('c', (21, 80, 5.6 * cap), 'dot'),
        ('c', (84, 64, 3.4 * cap), 'dot'),
    ]
    body = ''
    for kind, params, role in prims:
        col = {'spark': '#FFFFFF', 'accent': A, 'dot': S}[role]
        body += gen.el_of(kind, params, f'fill="{col}"')
    return svg(bg + body)


def brand(rx=28, cap=1.0):
    """圆角版：favicon / apple-touch / 首页 logo"""
    return _brand_svg(rx, cap)


def brand_maskable():
    """满版无圆角 + 缩小图形，给 Android 自适应图标裁剪用"""
    return _brand_svg(0, 0.78, w=100, inset=0)


# ---------------------------------------------------------------- UI 图标（线稿）
# 统一 100 视窗、圆头圆角、stroke 用 currentColor，可随按钮文字色变化
SW = 8
LINE = {
    'refresh': '<path d="M76,50 A26,26 0 1 1 50,24"/><path d="M43,15 L54,24 L43,33"/>',
    'retry': '<path d="M76,50 A26,26 0 1 1 50,24"/><path d="M43,15 L54,24 L43,33"/>',
    'pencil': '<path d="M62,20 L80,38 L46,72 L28,78 L34,60 Z"/><path d="M54,28 L72,46"/>',
    'bulb': ('<path d="M50,20 a19,19 0 0 1 11,34 v7 h-22 v-7 a19,19 0 0 1 11,-34 z"/>'
             '<path d="M41,71 h18"/>'),
    'floppy': ('<path d="M30,24 h28 l14,14 v38 h-42 z"/><path d="M40,24 v16 h16"/>'
               '<path d="M40,56 h20 v20 h-20 z"/>'),
    'check': '<path d="M26,52 L44,70 L76,32"/>',
    'cross': '<path d="M33,33 L67,67"/><path d="M67,33 L33,67"/>',
    'mega': ('<path d="M24,42 H34 L58,24 V76 L34,58 H24 Z"/><path d="M34,58 V76"/>'
             '<path d="M66,38 a16,16 0 0 1 0,24"/>'),
    'flag': ('<path d="M32,14 V86"/>'
             '<path d="M32,22 C42,15 54,29 68,22 V50 C54,57 42,43 32,50 Z"/>'),
    'trophy': ('<path d="M30,20 h40 v12 a20,20 0 0 1 -40,0 z"/>'
               '<path d="M30,24 h-8 a10,10 0 0 0 10,10"/>'
               '<path d="M70,24 h8 a10,10 0 0 1 -10,10"/>'
               '<path d="M50,52 V64"/><path d="M36,80 h28"/><path d="M50,64 a16,8 0 0 0 0,0"/>'),
    'equal': '<path d="M34,42 H66"/><path d="M34,58 H66"/>',
    'spark': ('<path d="M50,22 L57,43 L78,50 L57,57 L50,78 L43,57 L22,50 L43,43 Z"/>'),
    'players': ('<circle cx="37" cy="34" r="12"/><path d="M19,78 a18,18 0 0 1 36,0"/>'
                '<circle cx="66" cy="42" r="9.5"/><path d="M52,78 a16,16 0 0 1 30,0"/>'),
    'party': ('<path d="M20,82 L42,34 L66,58 Z"/>'
              '<path d="M48,26 L54,18"/><path d="M56,34 L66,32"/>'
              '<circle cx="72" cy="46" r="3.6"/><circle cx="62" cy="16" r="3.6"/>'),
}

# 大图标（弹窗顶部）：柔和圆底 + 线稿，配色统一取自多巴胺色板
BADGE = {
    'party':  ('#9B5DE5', '#FFC93C'),
    'flag':   ('#5B8DEF', '#FFC93C'),
    'trophy': ('#F3B01F', '#FF6B9D'),
    'equal':  ('#3CC5BC', '#FFC93C'),
    'spark':  ('#FF6B9D', '#FFC93C'),
    'retry':  ('#8A6BE0', '#FFC93C'),
    'check':  ('#4ECDC4', '#FFC93C'),
    'mega':   ('#FF9F1C', '#FF6B9D'),
    'players': ('#3CC5BC', '#FFC93C'),
}


def line_svg(name, size=None):
    """线稿：stroke=currentColor，颜色跟随父级 color"""
    body = (f'<g fill="none" stroke="currentColor" stroke-width="{SW}" '
            f'stroke-linecap="round" stroke-linejoin="round">{LINE[name]}</g>')
    return svg(body, size)


def badge_svg(name, size=None):
    """弹窗大图标：柔和圆底 + 彩色线稿 + 点缀"""
    p, a = BADGE[name]
    uid = re.sub(r'\W', '', name)
    body = (
        f'<defs><filter id="bw{uid}" x="-30%" y="-30%" width="170%" height="180%">'
        f'<feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="{gen.mk(p, .55)}" '
        f'flood-opacity=".22"/></filter></defs>'
        f'<g filter="url(#bw{uid})"><circle cx="50" cy="50" r="45" fill="{gen.lt(p, .86)}"/>'
        f'<circle cx="50" cy="50" r="45" fill="none" stroke="{gen.lt(p, .62)}" stroke-width="2.4"/></g>'
        f'<circle cx="78" cy="24" r="6" fill="{a}" opacity=".85"/>'
        f'<g style="color:{p}">{line_svg(name)[len("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 100 100\">"):-6]}</g>'
    )
    return svg(body, size)


def main():
    written = []
    for k in gen.KEYS:
        p = os.path.join(ICONS, f'proj-{k}.svg' if k not in ('iron3', 'iron5', 'iron8') else f'{k}.svg')
        open(p, 'w', encoding='utf-8').write(tile(k))
        written.append(p)
    open(os.path.join(ICONS, 'brand.svg'), 'w', encoding='utf-8').write(brand())
    open(os.path.join(ICONS, 'icon.svg'), 'w', encoding='utf-8').write(brand())
    open(os.path.join(ICONS, 'brand-maskable.svg'), 'w', encoding='utf-8').write(brand_maskable())
    written += [os.path.join(ICONS, 'brand.svg'), os.path.join(ICONS, 'icon.svg'),
                os.path.join(ICONS, 'brand-maskable.svg')]
    print('\n'.join(written))


if __name__ == '__main__':
    main()
