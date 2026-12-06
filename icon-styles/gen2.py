# -*- coding: utf-8 -*-
"""生成「水果 4 套 + 卡背 6 款」可选预览页（A 皮肤体系内）。"""
import os
import build as ib
import fruits

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND_HUE = ('#9B5DE5', '#FF6B9D', '#FFC93C')


def spark_path(cx, cy, r, k=0.30):
    a, b = r, r * k
    return (f'M{cx},{cy-a} C{cx+r*0.16},{cy-b} {cx+b},{cy-r*0.16} {cx+a},{cy} '
            f'C{cx+b},{cy+r*0.16} {cx+r*0.16},{cy+b} {cx},{cy+a} '
            f'C{cx-r*0.16},{cy+b} {cx-b},{cy+r*0.16} {cx-a},{cy} '
            f'C{cx-b},{cy-r*0.16} {cx-r*0.16},{cy-b} {cx},{cy-a} Z')


def spark(color, opacity=1.0, sw=0):
    d = spark_path(50, 50, 46)
    return (f'<svg class="motif" viewBox="0 0 100 100"><path d="{d}" fill="{color}" '
            f'opacity="{opacity}"/></svg>')


# ---------------------------------------------------------------- 卡背
def back_style(n):
    """返回 (背景 CSS, 中心图形 HTML)"""
    cream = 'linear-gradient(160deg,#FFFCF3,#FFEFD9)'
    if n == 1:      # 奶糖光斑
        bg = ('radial-gradient(ellipse 120% 58% at 10% 106%,rgba(155,93,229,.26) 0 56%,transparent 58%),'
              'radial-gradient(ellipse 108% 52% at 74% 110%,rgba(255,107,157,.20) 0 56%,transparent 58%),' + cream)
        return bg, spark('#9B5DE5', .92)
    if n == 2:      # 星点
        bg = ('radial-gradient(circle at 18% 22%,rgba(155,93,229,.22) 0 6%,transparent 7%),'
              'radial-gradient(circle at 78% 34%,rgba(255,201,60,.55) 0 5%,transparent 6%),'
              'radial-gradient(circle at 32% 78%,rgba(255,107,157,.28) 0 5%,transparent 6%),'
              'radial-gradient(circle at 84% 82%,rgba(78,205,196,.30) 0 4.5%,transparent 5.5%),'
              'radial-gradient(circle at 56% 56%,rgba(155,93,229,.10) 0 40%,transparent 41%),' + cream)
        return bg, spark('#9B5DE5', .88)
    if n == 3:      # 斜纹
        bg = ('repeating-linear-gradient(135deg,rgba(155,93,229,.11) 0 9px,transparent 9px 24px),'
              'linear-gradient(160deg,#FFFAF0,#FFEEDA)')
        return bg, spark('#7B4CDB', .90)
    if n == 4:      # 大圆点
        bg = ('radial-gradient(circle at 50% 50%,rgba(155,93,229,.16) 0 17%,transparent 18.5%) 0 0/30px 30px,'
              'radial-gradient(circle at 0 0,rgba(255,107,157,.14) 0 15%,transparent 16.5%) 15px 15px/30px 30px,'
              + cream)
        return bg, spark('#9B5DE5', .92)
    if n == 5:      # 糖果同心弧
        bg = ('radial-gradient(circle at 50% 118%,rgba(155,93,229,.16) 0 22%,transparent 23%),'
              'radial-gradient(circle at 50% 118%,rgba(255,201,60,.22) 0 38%,transparent 39%),'
              'radial-gradient(circle at 50% 118%,rgba(255,107,157,.16) 0 54%,transparent 55%),'
              'linear-gradient(180deg,#FFFCF4,#FFF0DC)')
        return bg, spark('#7B4CDB', .90)
    # n == 6 糖格
    bg = ('radial-gradient(ellipse 100% 46% at 50% -10%,rgba(78,205,196,.18) 0 60%,transparent 62%),'
          'linear-gradient(160deg,#FFFCF4,#FFF1DE)')
    return bg, ('<svg class="motif" viewBox="0 0 100 100"><g fill="none" stroke="#9B5DE5" '
                'stroke-opacity=".75" stroke-width="6" stroke-linejoin="round">'
                '<rect x="14" y="14" width="30" height="30" rx="8"/>'
                '<rect x="56" y="14" width="30" height="30" rx="8"/>'
                '<rect x="14" y="56" width="30" height="30" rx="8"/>'
                '<rect x="56" y="56" width="30" height="30" rx="8" stroke-dasharray="6 7"/>'
                '</g></svg>')


BACKS = [
    (1, '奶糖光斑', '暖奶油底 + 两团柔和色光，中心放品牌火花。最稳，和首页同气质。'),
    (2, '星点', '底色上加 4 颗彩色小星，中心火花。热闹一点，翻牌时不至于糊。'),
    (3, '蜜糖斜纹', '细斜纹打底，中心火花。纹理最轻，整片牌墙很干净。'),
    (4, '大圆点', '交替两色的大圆点在背后若隐若现，中心火花。触感最"糖"。'),
    (5, '糖果同心弧', '底部三层同心弧，像晒着的糖果盘。中心火花。'),
    (6, '糖格', '四宫格线稿 + 一格虚线，呼应 App 图标。最具识别度。'),
]


def back_html(n, big=False):
    bg, motif = back_style(n)
    cls = 'bk big' if big else 'bk'
    return f'<div class="{cls}" style="background:{bg}">{motif}</div>'


def grid_html(n):
    """4×4 牌墙：一半背面一半正面，模拟真实观感"""
    cells = []
    for i in range(16):
        if i in (5, 6, 9, 10):
            sym = ['apple', 'grape', 'strawberry', 'banana'][(i * 7) % 4]
            cells.append(f'<div class="gc face">{fruit_svg(sym, 40)}</div>')
        else:
            bg, motif = back_style(n)
            cells.append(f'<div class="gc" style="background:{bg}">{motif}</div>')
    return '<div class="wall">' + ''.join(cells) + '</div>'


def fruit_svg(key, size=56, skin='candy'):
    return (f'<svg viewBox="0 0 100 100" width="{size}" height="{size}" '
            f'xmlns="http://www.w3.org/2000/svg">{fruits.fruit(key, skin)}</svg>')


SKIN_KEY = {'F1': 'candy', 'F2': 'sticker', 'F3': 'puffy', 'F4': 'jelly', 'F5': 'line'}

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#F6EEDD;color:#2A2440;
 font-family:'Nunito','PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;-webkit-text-size-adjust:100%}
.wrap{max-width:1060px;margin:0 auto;padding:26px 14px 60px}
h1{font-size:clamp(21px,4.6vw,30px);font-weight:900;text-align:center;margin:4px 0 6px}
.lead{text-align:center;color:#6B6480;font-weight:700;font-size:13px;line-height:1.7;margin:0 0 18px}
.lead b{color:#9B5DE5}
.sec{margin:22px 0 0;background:#fff;border-radius:24px;padding:18px 15px 20px;box-shadow:0 12px 30px rgba(90,70,140,.10)}
.head{display:flex;align-items:baseline;gap:9px;flex-wrap:wrap}
.tag{font-size:12px;font-weight:900;color:#fff;background:#9B5DE5;border-radius:9px;padding:3px 9px}
.head h2{font-size:18.5px;font-weight:900;margin:0}
.desc{font-size:12.5px;color:#6B6480;font-weight:700;line-height:1.55;margin:6px 0 14px}
.fruits{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
@media(min-width:600px){.fruits{grid-template-columns:repeat(4,1fr)}}
@media(min-width:820px){.fruits{grid-template-columns:repeat(6,1fr)}}
.fc{background:#FBF7F0;border-radius:16px;padding:8px 6px 7px;text-align:center}
.fc .big{height:56px;display:flex;align-items:center;justify-content:center}
.fc .nm{font-size:11.5px;font-weight:900;color:#5b4a86;margin-top:2px}
.tiny{display:flex;align-items:center;gap:9px;flex-wrap:wrap;margin-top:12px;padding-top:12px;border-top:1px dashed #EDE3D2}
.tiny .rl{font-size:11px;font-weight:900;color:#9C93AE;width:100%}
.tiny .cell{background:#FBF7F0;border-radius:12px;padding:5px 7px;display:flex;align-items:center;gap:6px}
.bk{width:100%;aspect-ratio:1;border-radius:16px;display:flex;align-items:center;justify-content:center;
 box-shadow:0 6px 16px rgba(90,70,140,.16);overflow:hidden}
.bk .motif{width:44%;height:44%;filter:drop-shadow(0 2px 5px rgba(90,70,140,.16))}
.bk.big{border-radius:22px;box-shadow:0 14px 30px rgba(90,70,140,.22)}
.bk.big .motif{width:56%;height:56%}
.backs{display:grid;grid-template-columns:1fr;gap:16px}
@media(min-width:700px){.backs{grid-template-columns:1fr 1fr}}
.bcase{background:#FBF7F0;border-radius:20px;padding:13px}
.brow{display:flex;gap:14px;align-items:flex-start}
.brow .one{width:104px;flex:none}
.wall{display:grid;grid-template-columns:repeat(4,1fr);gap:5px;width:100%}
.gc{aspect-ratio:1;border-radius:9px;display:flex;align-items:center;justify-content:center;
 box-shadow:0 3px 7px rgba(90,70,140,.13);overflow:hidden}
.gc .motif{width:48%;height:48%}
.gc.face{background:#FFF6E7}
.bname{font-size:13.5px;font-weight:900;margin:0 0 3px}
.bdesc{font-size:11.5px;color:#6B6480;font-weight:700;line-height:1.5;margin:0}
.note{background:#fff;border-radius:18px;padding:15px 17px;font-size:13px;color:#5b4a86;font-weight:700;
 line-height:1.75;box-shadow:0 10px 24px rgba(90,70,140,.10);margin-top:20px}
.note code{background:#F2EFF8;padding:1px 6px;border-radius:6px;font-size:12px}
.icons{display:flex;gap:9px;flex-wrap:wrap;align-items:center}
.icons img,.icons svg{width:52px;height:52px;border-radius:14px;display:block}
.uig{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.uig .u{width:58px;text-align:center;color:#6E4FD0}
.uig .u span{display:block;font-size:9px;color:#9C93AE;font-weight:800;margin-top:2px}
.darkbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;background:#6E4FD0;border-radius:14px;
 padding:10px 12px;color:#fff;margin-top:10px}
"""


def build():
    h = [f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
         '<meta name="viewport" content="width=device-width,initial-scale=1">'
         '<title>水果与卡背方案 · 多巴胺脑力锻炼营</title>'
         f'<style>{CSS}</style></head><body><div class="wrap">'
         '<h1>水果图标 · 卡背</h1>'
         '<p class="lead">水果 4 套、卡背 6 款，都沿用你选的 <b>A 奶油硬糖</b> 语言。<br>'
         '回复编号即可（如 <b>水果 F2 · 卡背 3</b>）。</p>']

    # 已定图标一览
    h.append('<div class="sec"><div class="head"><span class="tag">已定</span><h2>A · 奶油硬糖</h2></div>'
             '<p class="desc">14 个功能图标 + App 图标的正式导出效果（可并要求微调）。</p><div class="icons">')
    for k in ['slide', 'memory', 'link', 'merge', 'schulte', 'flash', 'sudoku',
              'math', 'maze', 'pattern', 'stroop', 'iron3', 'iron5', 'iron8']:
        h.append(f'<img src="../icons/{"iron" + k[4:] if k.startswith("iron") else "proj-" + k}.svg" alt="">')
    h.append('<img src="../icons/brand.svg" alt="brand">')
    h.append('</div></div>')

    # UI 图标（已替换 emoji）
    line_keys = ['refresh', 'pencil', 'bulb', 'floppy', 'check', 'cross', 'trophy', 'flag',
                 'players', 'mega', 'equal', 'spark', 'retry', 'party']
    h.append('<section class="sec"><div class="head"><span class="tag">UI</span>'
             '<h2>界面图标 · 已全部替换 emoji</h2></div>'
             '<p class="desc">按钮里用线稿（颜色跟随按钮文字），结算/大厅大图标用软底彩色版；'
             '原来 14 处 emoji 全部清空。</p><div class="uig">')
    for k in line_keys:
        h.append(f'<div class="u">{ib.line_svg(k, 34)}<span>{k}</span></div>')
    h.append('</div><div class="uig">')
    for k in ib.BADGE:
        h.append(f'<div class="u">{ib.badge_svg(k, 34)}<span>{k}</span></div>')
    h.append('</div><div class="darkbar">')
    for k in ['refresh', 'pencil', 'bulb', 'floppy', 'check', 'cross', 'trophy', 'flag', 'players']:
        h.append(ib.line_svg(k, 22))
    h.append('<span style="font-size:11px;font-weight:800;opacity:.85">深色/主色按钮上的反白效果</span>'
             '</div></section>')

    # 水果 4 套
    for code, name, desc in fruits.SKINS:
        skin = SKIN_KEY[code]
        h.append(f'<section class="sec"><div class="head"><span class="tag">{code}</span>'
                 f'<h2>{name}</h2></div><p class="desc">{desc}</p><div class="fruits">')
        for k in fruits.ORDER:
            h.append(f'<div class="fc"><div class="big">{fruit_svg(k, 56, skin)}</div>'
                     f'<div class="nm">{fruits.NAMES[k]}</div></div>')
        h.append('</div><div class="tiny"><span class="rl">缩到 34 / 26 px 还分得清吗（牌面实际尺寸附近）</span>')
        for k in ['apple', 'watermelon', 'grape', 'kiwi', 'cherry', 'banana']:
            h.append(f'<div class="cell">{fruit_svg(k, 34, skin)}{fruit_svg(k, 26, skin)}</div>')
        h.append('</div></section>')

    # 卡背
    h.append('<section class="sec"><div class="head"><span class="tag">卡背</span>'
             '<h2>6 款牌背</h2></div><p class="desc">左边单张，右边 4×4 牌墙（混入 4 张已翻开的牌，'
             '看整体会不会打架）。</p><div class="backs">')
    for n, name, desc in BACKS:
        h.append(f'<div class="bcase"><div class="brow"><div class="one">{back_html(n, True)}</div>'
                 f'<div style="flex:1">{grid_html(n)}</div></div>'
                 f'<p class="bname" style="margin-top:10px">{n}. {name}</p>'
                 f'<p class="bdesc">{desc}</p></div>')
    h.append('</div></section>')

    h.append('<div class="note"><b>怎么回：</b>例如 <code>水果 F2，卡背 3</code>。'
             '选定后我会把 12 个水果写进 <code>MEM_SYMBOLS</code>、卡背换成对应 CSS，'
             '连同 A 套图标一起跑回归、四通道发版。</div>')
    h.append('</div></body></html>')
    return ''.join(h)


if __name__ == '__main__':
    p = os.path.join(HERE, 'fruits-backs.html')
    out = build()
    open(p, 'w', encoding='utf-8').write(out)
    print('written', p, len(out))
