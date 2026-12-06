# -*- coding: utf-8 -*-
"""落地用户选型：首页大图标 = K8（奶白脑），App 图标 = P1（奶油底粉脑）。

产出：
  icons/logo.svg / logo-{512,1024}.png   首页 .app-logo（K8，带奶油圆角底 + 轻投影）
  icons/brand.svg / icon.svg             App 图标（P1，rx22 + 细描边）
  icons/brand-maskable.svg               满版奶油底 + 安全区内图形
  icons/icon-*.png                       各尺寸 PNG（favicon / apple-touch / PWA）
                                         其中 16/32 用紧凑版，脸占更多像素
"""
import os
import kawaii as K
import raster

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ICONS = os.path.join(ROOT, 'icons')

# ---------------------------------------------------------------- 首页大图标
LOGO_BG = '#FFF1E4'
LOGO_RX = 26


def logo():
    """K8：奶白脑 + 小短腿 + 两侧彩星。

    脑身是 #FFFDF8，压在奶油底上几乎同色，所以给脑身（不含腿）挂一层
    暖色柔投影，把轮廓托起来；腿保持干净细线。
    """
    shadow = ('<defs><filter id="lg" x="-30%" y="-30%" width="170%" height="170%">'
              '<feDropShadow dx="0" dy="1.8" stdDeviation="2.8" '
              'flood-color="#B9825A" flood-opacity=".34"/></filter></defs>')
    cloud = f'<g filter="url(#lg)">{K.body("#FFFDF8", "dotopen")}</g>'
    return K.svg(K.tile(LOGO_BG, LOGO_RX) + shadow
                 + K.spark4(22, 20, 6, K.PINK)
                 + K.spark4(78, 18, 5, K.PURPLE, .95)
                 + cloud + K.legs())


# ---------------------------------------------------------------- App 图标
APP_BG = '#FFF6E7'
APP_RX = 22
APP_RING = '#F0DFC6'


def app_icon():
    return K.svg(K.p1())


def app_maskable(spread=.97):
    """满版无圆角；图形缩到安全圆内，避开 Android 各家裁剪"""
    return K.svg(f'<rect x="0" y="0" width="100" height="100" fill="{APP_BG}"/>'
                 f'<g transform="translate(50,50) scale({spread}) translate(-50,-47)">'
                 + K.body(K.PINK, 'happy') + '</g>')


def favicon_tiny():
    """16px 专用：去掉脑沟和小短腿，只留「粉圆 + 两只眼 + 笑」，
    16 像素下才分得清是张脸。"""
    return K.svg(
        f'<rect x="0" y="0" width="100" height="100" rx="{APP_RX}" fill="{APP_BG}"/>'
        f'<circle cx="50" cy="52" r="34" fill="{K.PINK}"/>'
        f'<ellipse cx="37" cy="44" rx="6.4" ry="7.4" fill="{K.INK}"/>'
        f'<ellipse cx="63" cy="44" rx="6.4" ry="7.4" fill="{K.INK}"/>'
        f'<path d="M43,66 Q50,73 57,66" fill="none" stroke="{K.INK}" stroke-width="5.4" '
        f'stroke-linecap="round"/>')


def app_small(spread=1.06):
    """favicon 小尺寸：脑放大一点，让五官多占几个像素"""
    return K.svg(f'<rect x="0" y="0" width="100" height="100" rx="{APP_RX}" fill="{APP_BG}"/>'
                 f'<rect x="1.2" y="1.2" width="97.6" height="97.6" rx="{APP_RX - 1.2}" '
                 f'fill="none" stroke="{APP_RING}" stroke-width="2.2"/>'
                 f'<g transform="translate(50,52) scale({spread}) translate(-50,-46)">'
                 + K.body(K.PINK, 'happy') + '</g>')


def write(name, text):
    p = os.path.join(ICONS, name)
    open(p, 'w', encoding='utf-8').write(text)
    return p


def main():
    write('logo.svg', logo())
    write('brand.svg', app_icon())
    write('icon.svg', app_icon())
    write('brand-maskable.svg', app_maskable())
    write('favicon-small.svg', app_small())
    write('favicon-tiny.svg', favicon_tiny())

    n = 0
    for s in raster.BRAND_SIZES:
        src = 'favicon-tiny.svg' if s <= 16 else ('favicon-small.svg' if s == 32 else 'brand.svg')
        raster.render(src, s, os.path.join(ICONS, f'icon-{s}.png'))
        n += 1
    for s in (192, 512):
        raster.render('brand-maskable.svg', s, os.path.join(ICONS, f'icon-{s}-maskable.png'))
        n += 1
    for s in (512, 1024):
        raster.render('logo.svg', s, os.path.join(ICONS, f'logo-{s}.png'))
        n += 1
    raster.render('brand.svg', 1024, os.path.join(ICONS, 'brain-1024.png'))
    raster.render('brand.svg', 1024, os.path.join(ICONS, 'icon-1024.png'))
    n += 2

    # 清掉测试中间件
    for junk in ('t_logo.svg', 't_s.svg', 't_s16.png', 't_s32.png', 't_logo512.png'):
        p = os.path.join(ICONS, junk)
        if os.path.exists(p):
            os.remove(p)
    print(f'K8/P1 已落地：{n} 张 PNG + 5 个 SVG')


if __name__ == '__main__':
    main()
