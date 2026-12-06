# -*- coding: utf-8 -*-
"""把水果牌面换成 F1（奶糖实心），卡背换成第 5 款（糖果同心弧）。"""
import json
import re
import sys
from urllib.parse import quote

import fruits

ROOT = '/Users/pinkyhong/codearts/2026-12-02-11-02-20/brain-training'
HTML = ROOT + '/index.html'

SKIN = 'candy'          # F1 奶糖实心

# ---------------------------------------------------------------- 水果


def build_symbols():
    out = []
    for k in fruits.ORDER:
        body = fruits.fruit(k, SKIN).replace('id="cf', 'id="mfc').replace('url(#cf', 'url(#mfc')
        out.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + body + '</svg>')
    return out


# ---------------------------------------------------------------- 卡背 5
def spark_uri():
    a, b = 46, 46 * 0.30
    d = (f'M50,{50 - a} C{50 + 46 * 0.16},{50 - b} {50 + b},{50 - 46 * 0.16} {50 + a},50 '
         f'C{50 + b},{50 + 46 * 0.16} {50 + 46 * 0.16},{50 + b} 50,{50 + a} '
         f'C{50 - 46 * 0.16},{50 + b} {50 - b},{50 + 46 * 0.16} {50 - a},50 '
         f'C{50 - b},{50 - 46 * 0.16} {50 - 46 * 0.16},{50 - b} 50,{50 - a} Z')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
           f'<path d="{d}" fill="#7B4CDB" fill-opacity=".90"/></svg>')
    return 'data:image/svg+xml,' + quote(svg, safe='')


BACK_CSS = (
    "  .mface.back{background:url(\"%s\") center/44%% no-repeat,"
    "radial-gradient(circle at 50%% 118%%,rgba(155,93,229,.16) 0 22%%,transparent 23%%),"
    "radial-gradient(circle at 50%% 118%%,rgba(255,201,60,.22) 0 38%%,transparent 39%%),"
    "radial-gradient(circle at 50%% 118%%,rgba(255,107,157,.16) 0 54%%,transparent 55%%),"
    "linear-gradient(180deg,#FFFCF4,#FFF0DC);"
    "box-shadow:inset 0 -5px rgba(0,0,0,.05),inset 0 4px rgba(255,255,255,.85),0 6px 14px rgba(90,70,140,.14);}"
)


def back_css():
    return BACK_CSS % spark_uri()


def main(write=False):
    s = open(HTML, encoding='utf-8').read()
    log = []

    # 1) 水果数组
    i = s.index('var MEM_SYMBOLS=[')
    j = s.index('];', i) + 2
    syms = build_symbols()
    new = 'var MEM_SYMBOLS=' + json.dumps(syms, ensure_ascii=False, separators=(',', ':')) + ';'
    s = s[:i] + new + s[j:]
    log.append(f'MEM_SYMBOLS 替换 {len(syms)} 个水果（F1 奶糖实心）')

    # 2) 卡背
    s, n = re.subn(r'  \.mface\.back\{[^\n]*\n', back_css() + '\n', s)
    log.append(f'.mface.back 换卡背 5 ×{n}')
    s, n = re.subn(r"  \.mface\.back::after\{content:'\?';[^\n]*\n", '', s)
    log.append(f'去掉问号 ::after ×{n}')

    # 3) 牌面水果占比（新字形留白更多，放大一点）
    s, n = re.subn(r'\.mface\.front svg\{width:60%;height:60%;\}',
                   '.mface.front svg{width:70%;height:70%;}', s)
    log.append(f'牌面水果放大到 70% ×{n}')

    if write:
        open(HTML, 'w', encoding='utf-8').write(s)
        log.append('已写入 index.html')
    print('\n'.join(log))


if __name__ == '__main__':
    main('--write' in sys.argv)
