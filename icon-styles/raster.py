# -*- coding: utf-8 -*-
"""把 icons/*.svg 光栅化成各尺寸 PNG（PWA / favicon / apple-touch / 安卓壳用）。

用系统 Chrome 无头截图，先放大 4 倍再 LANCZOS 缩小，边缘比直接渲染干净。
"""
import os
import subprocess
import tempfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ICONS = os.path.join(ROOT, 'icons')
CHROME = os.environ.get('CHROME_PATH', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')

BRAND_SIZES = [16, 32, 40, 60, 76, 87, 120, 152, 167, 180, 192, 512, 1024]
TILES = ['slide', 'memory', 'link', 'merge', 'schulte', 'flash', 'sudoku',
         'math', 'maze', 'pattern', 'stroop', 'cube', 'reverse', 'memo', 'view',
         'shadow', 'balance', 'focus', 'add']


def render(svg_name, size, out_png):
    scale = 4 if size <= 256 else (2 if size <= 512 else 1)
    px = min(size * scale, 1024)
    html = (f'<!doctype html><meta charset="utf-8">'
            f'<style>html,body{{margin:0;padding:0;background:transparent}}'
            f'img{{width:{px}px;height:{px}px;display:block}}</style>'
            f'<img src="{svg_name}">')
    fd, path = tempfile.mkstemp(suffix='.html', dir=ICONS)
    os.write(fd, html.encode())
    os.close(fd)
    try:
        subprocess.run([CHROME, '--headless', '--disable-gpu', '--no-sandbox', '--hide-scrollbars',
                        f'--screenshot={out_png}', f'--window-size={px},{px}',
                        '--default-background-color=00000000', f'file://{path}'],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        os.remove(path)
    im = Image.open(out_png).convert('RGBA')
    if im.size != (size, size):
        im = im.resize((size, size), Image.LANCZOS)
        im.save(out_png, optimize=True)
    return out_png


def main():
    made = []
    for s in BRAND_SIZES:
        made.append(render('brand.svg', s, os.path.join(ICONS, f'icon-{s}.png')))
    made.append(render('brand.svg', 1024, os.path.join(ICONS, 'brain-1024.png')))
    made.append(render('brand.svg', 1024, os.path.join(ICONS, 'icon-1024.png')))
    for t in TILES:
        made.append(render(f'proj-{t}.svg', 192, os.path.join(ICONS, f'proj-{t}.png')))
        made.append(render(f'proj-{t}.svg', 512, os.path.join(ICONS, f'proj-{t}-512.png')))
    for t in ['iron3', 'iron5', 'iron8']:
        made.append(render(f'{t}.svg', 192, os.path.join(ICONS, f'{t}.png')))
        made.append(render(f'{t}.svg', 512, os.path.join(ICONS, f'{t}-512.png')))
    print('rendered', len(made))


if __name__ == '__main__':
    main()
