# -*- coding: utf-8 -*-
"""卡通脑图标生成器：主页大图标 8 款 + App 桌面图标若干款。

造型思路：用一簇圆拼出「脑叶」轮廓（比手描曲线更像脑），
再压白色脑回 + 中间竖沟。统一语言：奶油圆角底、粗圆头笔触、轻投影。
坐标全部 0 0 100 100。
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(os.path.dirname(HERE), 'icons')

PURPLE = '#9B5DE5'
PINK = '#FF6B9D'
YELLOW = '#FFC93C'
MINT = '#4ECDC4'
INK = '#2A2440'
CREAM = '#FFFCF3'


def rgb(h):
    h = h.lstrip('#')
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def mk(h, f):
    r, g, b = rgb(h)
    return '#%02X%02X%02X' % (int(r * f), int(g * f), int(b * f))


def lt(h, f):
    r, g, b = rgb(h)
    return '#%02X%02X%02X' % (int(r + (255 - r) * f), int(g + (255 - g) * f), int(b + (255 - b) * f))


# ---------------------------------------------------------------- 脑形体
# 一簇圆：上缘三个隆起、两侧各一个、下方两个大叶
CLUSTER = [
    (34, 40, 19), (66, 40, 19),                  # 左右主叶
    (28, 28, 11), (50, 24, 10), (72, 28, 11),    # 顶部三个隆起
    (20, 54, 10), (80, 54, 10),                  # 两侧
    (38, 65, 13), (62, 65, 13),                  # 下方两叶
]
# 白色脑回：左右各两条 + 一条短卷
FOLD_W = [
    'M29,40 C34,36 38,41 43,37',
    'M30,54 C35,50 39,55 44,51',
    'M57,39 C62,35 66,40 71,36',
    'M56,53 C61,49 65,54 70,50',
    'M40,64 C44,60 48,63 48,67',
]
GROOVE = 'M50,27 C48,39 52,49 50,60 C49,66 50,72 50,76'

# 线稿版用单一轮廓（避免套圆时出现内部弧线）
OUTLINE = ('M50,19 C45,19 40,17 36,14 C27,16 19,24 18,35 C11,41 12,54 18,60 '
           'C17,70 25,80 36,80 C40,84 45,85 50,83 C55,85 60,84 64,80 '
           'C75,80 83,70 82,60 C88,54 89,41 82,35 C81,24 73,16 64,14 '
           'C60,17 55,19 50,19 Z')
FOLD_LINE = ['M28,37 C22,42 24,52 31,55',
             'M24,50 C30,46 34,51 40,47',
             'M33,66 C37,61 42,64 43,68',
             'M72,36 C78,41 76,51 69,54',
             'M76,49 C70,45 66,50 60,46',
             'M67,65 C63,60 58,63 57,67']

EYE_Y = 46


def brain_body(fill, fold_color, face=False, cheek=None, highlight=None, extra='',
               groove_opacity=.8, fold_w=4.4):
    o = [f'<g fill="{fill}">' + ''.join(
        f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in CLUSTER) + '</g>']
    if highlight:
        o.append(f'<path d="M26,33 C22,38 21,45 23,50" fill="none" stroke="{highlight}" '
                 f'stroke-width="6" stroke-linecap="round" opacity=".5"/>')
    for d in FOLD_W:
        o.append(f'<path d="{d}" fill="none" stroke="{fold_color}" stroke-width="{fold_w}" '
                 f'stroke-linecap="round" opacity=".95"/>')
    o.append(f'<path d="{GROOVE}" fill="none" stroke="{fold_color}" '
             f'stroke-width="{max(2.6, fold_w - 1.2)}" stroke-linecap="round" opacity="{groove_opacity}"/>')
    if cheek:
        o.append(f'<ellipse cx="30" cy="54" rx="4.6" ry="3.2" fill="{cheek}" opacity=".55"/>')
        o.append(f'<ellipse cx="70" cy="54" rx="4.6" ry="3.2" fill="{cheek}" opacity=".55"/>')
    if face:
        o.append(f'<circle cx="40" cy="{EYE_Y}" r="3.4" fill="{INK}"/>')
        o.append(f'<circle cx="60" cy="{EYE_Y}" r="3.4" fill="{INK}"/>')
        o.append(f'<path d="M44,54 Q50,61 56,54" fill="none" stroke="{INK}" stroke-width="3.2" '
                 f'stroke-linecap="round"/>')
    if extra:
        o.append(extra)
    return '<g>' + ''.join(o) + '</g>'


def brain_line(stroke, sw=5.4, fill='none', fold_color=None):
    """线稿版：单轮廓 + 同类脑回（不填色，避免套圆出现内部弧线）"""
    fc = fold_color or stroke
    o = [f'<path d="{OUTLINE}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>']
    for d in FOLD_W:
        o.append(f'<path d="{d}" fill="none" stroke="{fc}" stroke-width="4.2" stroke-linecap="round" opacity=".95"/>')
    o.append(f'<path d="{GROOVE}" fill="none" stroke="{fc}" stroke-width="3.2" stroke-linecap="round" opacity=".95"/>')
    return '<g>' + ''.join(o) + '</g>'


# ---------------------------------------------------------------- 底
def tile(bg, radius=26, ring=None, inset=2):
    s = inset
    side = 100 - inset * 2
    o = [f'<rect x="{s}" y="{s}" width="{side}" height="{side}" rx="{radius}" fill="{bg}"/>']
    if ring:
        o.append(f'<rect x="{s}" y="{s}" width="{side}" height="{side}" rx="{radius}" fill="none" '
                 f'stroke="{ring}" stroke-width="2.2"/>')
    return ''.join(o)


def svg(inner, w=100):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="{w}" height="{w}">'
            f'{inner}</svg>')


def spark(cx, cy, r, color, op=1.0, k=0.30):
    a, b = r, r * k
    d = (f'M{cx},{cy - a} C{cx + r * 0.16},{cy - b} {cx + b},{cy - r * 0.16} {cx + a},{cy} '
         f'C{cx + b},{cy + r * 0.16} {cx + r * 0.16},{cy + b} {cx},{cy + a} '
         f'C{cx - r * 0.16},{cy + b} {cx - b},{cy + r * 0.16} {cx - a},{cy} '
         f'C{cx - b},{cy - r * 0.16} {cx - r * 0.16},{cy - b} {cx},{cy - a} Z')
    return f'<path d="{d}" fill="{color}" opacity="{op}"/>'


def grad(gid, c1, c2, x2='.7', y2='1'):
    return (f'<linearGradient id="{gid}" x1=".3" y1="0" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')


# ---------------------------------------------------------------- 8 款
def v1():
    """奶油紫脑：最稳，跟现有首页同气质"""
    u = 'n1'
    defs = '<defs>' + grad(f't{u}', '#FFFFFF', lt(PURPLE, .74)) + grad(f'b{u}', lt(PURPLE, .30), PURPLE) + '</defs>'
    body = brain_body(f'url(#b{u})', '#FFFFFF', highlight='#FFFFFF')
    return defs + tile(f'url(#t{u})', ring=lt(PURPLE, .55)) + body


def v2():
    """紫底白脑：对比最强，缩到 16px 也认得出"""
    u = 'n2'
    defs = '<defs>' + grad(f't{u}', lt(PURPLE, .12), mk(PURPLE, .78), '.85', '1') + '</defs>'
    return defs + tile(f'url(#t{u})') + brain_body('#FFFFFF', lt(PURPLE, .34))


def v3():
    """左右脑：左紫右粉，直接点题"""
    l_clip = '<clipPath id="n3l"><rect x="0" y="0" width="50" height="100"/></clipPath>'
    r_clip = '<clipPath id="n3r"><rect x="50" y="0" width="50" height="100"/></clipPath>'
    blobs = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in CLUSTER)
    folds_l = ''.join(f'<path d="{d}" fill="none" stroke="{mk(PURPLE, .52)}" stroke-width="4" '
                      f'stroke-linecap="round" opacity=".85"/>' for d in FOLD_W)
    folds_r = ''.join(f'<path d="{d}" fill="none" stroke="{mk(PINK, .62)}" stroke-width="4" '
                      f'stroke-linecap="round" opacity=".85"/>' for d in FOLD_W)
    o = (f'<g clip-path="url(#n3l)"><g fill="{lt(PURPLE, .24)}">{blobs}</g>{folds_l}'
         f'<path d="{GROOVE}" fill="none" stroke="{mk(PURPLE, .5)}" stroke-width="3" '
         f'stroke-linecap="round" opacity=".7"/></g>'
         f'<g clip-path="url(#n3r)"><g fill="{PINK}">{blobs}</g>{folds_r}'
         f'<path d="{GROOVE}" fill="none" stroke="{mk(PINK, .55)}" stroke-width="3" '
         f'stroke-linecap="round" opacity=".7"/></g>'
         f'<path d="M50,20 C48,34 52,48 50,60 C49,68 50,74 50,80" fill="none" stroke="#FFFFFF" '
         f'stroke-width="3.6" stroke-linecap="round"/>')
    return '<defs>' + l_clip + r_clip + '</defs>' + tile(CREAM, ring=lt(PURPLE, .55)) + o


def v4():
    """笑脸脑：加眼睛、笑嘴、腮红"""
    body = brain_body(lt(PURPLE, .24), lt(PURPLE, .58), face=True, cheek=PINK)
    return tile(CREAM, ring=lt(PURPLE, .55)) + body


def v5():
    """糖果脑：粉色 + 两颗黄色小星"""
    u = 'n5'
    defs = '<defs>' + grad(f'b{u}', lt(PINK, .32), PINK) + '</defs>'
    body = brain_body(f'url(#b{u})', '#FFFFFF', highlight='#FFFFFF')
    extra = spark(79, 25, 7, YELLOW) + spark(23, 71, 5, YELLOW, .9)
    return defs + tile(CREAM, ring=lt(PINK, .5)) + body + extra


def v6():
    """线稿脑：纯描边，最干净"""
    return tile('#FFFFFF', ring=lt(PURPLE, .6)) + brain_line(mk(PURPLE, .80))


def v7():
    """立体脑：叠影 + 顶部高光"""
    u = 'n7'
    defs = '<defs>' + grad(f'b{u}', lt(PURPLE, .44), mk(PURPLE, .84), '.8', '1') + '</defs>'
    shadow = f'<g transform="translate(2,4)" opacity=".26">{brain_body(mk(PURPLE, .46), mk(PURPLE, .46))}</g>'
    body = brain_body(f'url(#b{u})', mk(PURPLE, .50))
    gloss = ('<path d="M27,32 C22,38 21,45 23,51" fill="none" stroke="#FFFFFF" stroke-width="6.5" '
             'stroke-linecap="round" opacity=".45"/>')
    return defs + tile(CREAM, ring=lt(PURPLE, .5)) + shadow + body + gloss


def v8():
    """薄荷脑：清爽一支"""
    u = 'n8'
    defs = '<defs>' + grad(f'b{u}', lt(MINT, .28), MINT) + grad(f't{u}', '#FFFFFF', lt(MINT, .76)) + '</defs>'
    body = brain_body(f'url(#b{u})', '#FFFFFF', highlight='#FFFFFF')
    extra = spark(80, 28, 6, YELLOW) + spark(21, 30, 4, PINK, .85)
    return defs + tile(f'url(#t{u})', ring=lt(MINT, .45)) + body + extra


BRAINS = [
    ('N1', '奶油紫脑', '奶白底 + 紫色圆脑 + 白脑回，跟现有首页最贴。', v1),
    ('N2', '紫底白脑', '紫底反白的脑，对比最强，缩到 16px 也认得出。', v2),
    ('N3', '左右脑', '左紫右粉，中间一道白沟，直接点题"左右脑"。', v3),
    ('N4', '笑脸脑', '带眼睛、笑嘴和腮红，最有亲和力。', v4),
    ('N5', '糖果脑', '粉色脑 + 两颗黄色小星，最"多巴胺"。', v5),
    ('N6', '线稿脑', '纯描边不填色，最干净，适合浅色主题。', v6),
    ('N7', '立体脑', '叠影 + 顶部高光，圆润有实体感。', v7),
    ('N8', '薄荷脑', '薄荷绿脑 + 彩色小星，换一支清爽色调。', v8),
]


# ---------------------------------------------------------------- App 桌面图标
def app_icon(bg, brain_fill, fold, ring=None, radius=22, full=False, sparkle=None):
    """桌面图标：满版或圆角，brain 居中略上"""
    r = 0 if full else radius
    inset = 0 if full else 0
    side = 100
    o = [f'<rect x="0" y="0" width="{side}" height="{side}" rx="{r}" fill="{bg}"/>']
    if ring:
        o.append(f'<rect x="1.5" y="1.5" width="97" height="97" rx="{max(0, r - 1)}" fill="none" '
                 f'stroke="{ring}" stroke-width="2.6"/>')
    o.append(f'<g transform="translate(50,50) scale(.74) translate(-50,-51)">'
             f'{brain_body(brain_fill, fold)}</g>')
    if sparkle:
        o.append(sparkle)
    return ''.join(o)


def a1():
    u = 'a1'
    defs = '<defs>' + grad(f'{u}t', '#FFFFFF', lt(PURPLE, .70), '.7', '1') + \
           grad(f'{u}b', lt(PURPLE, .30), PURPLE) + '</defs>'
    return defs + app_icon(f'url(#{u}t)', f'url(#{u}b)', '#FFFFFF', ring=lt(PURPLE, .5))


def a2():
    u = 'a2'
    defs = '<defs>' + grad(f'{u}t', lt(PURPLE, .16), mk(PURPLE, .76), '.85', '1') + '</defs>'
    return defs + app_icon(f'url(#{u}t)', '#FFFFFF', lt(PURPLE, .34))


def a3():
    u = 'a3'
    defs = (f'<defs><linearGradient id="{u}t" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#B07CF0"/><stop offset=".5" stop-color="#9B5DE5"/>'
            f'<stop offset="1" stop-color="#FF6B9D"/></linearGradient></defs>')
    return defs + app_icon(f'url(#{u}t)', '#FFFFFF', '#C9A6F5')


def a4():
    u = 'a4'
    defs = '<defs>' + grad(f'{u}b', lt(PURPLE, .34), PURPLE) + '</defs>'
    return defs + app_icon('#FFF6E7', f'url(#{u}b)', '#FFFFFF', ring=lt(PURPLE, .45))


def a5():
    u = 'a5'
    defs = (f'<defs><linearGradient id="{u}t" x1=".1" y1="0" x2=".9" y2="1">'
            f'<stop offset="0" stop-color="#6B3FC7"/><stop offset="1" stop-color="#3B1E77"/>'
            f'</linearGradient></defs>')
    return defs + app_icon(f'url(#{u}t)', YELLOW, mk(YELLOW, .68))


def a6():
    u = 'a6'
    defs = '<defs>' + grad(f'{u}t', lt(MINT, .18), MINT, '.9', '1') + '</defs>'
    return defs + app_icon(f'url(#{u}t)', '#FFFFFF', lt(MINT, .30))


APPS = [
    ('A1', '奶油紫脑', '奶白渐变底 + 紫脑，和 App 内首页同一支。', a1),
    ('A2', '紫底白脑', '紫底反白，缩到 48px 仍醒目。', a2),
    ('A3', '紫粉渐变', '紫到粉的对角渐变，最"多巴胺"。', a3),
    ('A4', '米黄底', '暖米黄底 + 紫脑，最柔和。', a4),
    ('A5', '深紫黄脑', '深紫底 + 黄脑，撞色最强，货架上最跳。', a5),
    ('A6', '薄荷底', '薄荷绿底 + 白脑，清爽一支。', a6),
]

if __name__ == '__main__':
    for code, name, desc, fn in BRAINS:
        open(os.path.join(ICONS, f'brain-{code.lower()}.svg'), 'w', encoding='utf-8').write(svg(fn()))
    print('已导出 8 个卡通脑到 icons/')
