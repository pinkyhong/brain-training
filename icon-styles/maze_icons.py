# -*- coding: utf-8 -*-
"""迷宫起终点图标候选生成器（兔子 / 胡萝卜）。

为什么单独做：迷宫原来的兔子是 36 网格手绘扁平图，苹果却是「软糖水果」家族
（12 枚、100 网格、平涂 + 彩色软投影），两套视觉语言贴在一起就显脏。
另外兔子追胡萝卜比追苹果更符合直觉，所以终点一并给胡萝卜方案。

三个风格方向，各出一对（兔子 + 胡萝卜），统一 100 网格：
  A 软糖平涂   平涂色块 + 彩色软投影 —— 与 MEM_SYMBOLS 水果家族同族，换掉苹果也不违和
  B 几何极简   2~3 块纯色、无描边无投影 —— 28px 抗缩小最好，最不容易糊
  D 徽章       彩色圆底 + 白色剪影 —— 读作「棋子」，起点终点的语义最直白

设计约束（格子里的真实尺寸约 28~30px）：
  · 轮廓优先，细节在 28px 必须消失得干净，不能糊成一坨
  · 白格子上要有足够对比：粉色系取 #FFE6EF/#FF9FBC，胡萝卜取 #FF9E52
  · 圆底直径 92，留 4 边距，避免贴边长成「方块」

用法：
  python3 icon-styles/maze_icons.py               # 生成候选到 icon-options/maze/
  python3 icon-styles/maze_icons.py --apply R-A C-A   # 落到 icons/maze-*.svg（还需改 index.html 常量）
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'icon-options', 'maze')

INK = '#3A2F3E'
INK_SOFT = '#2F2438'
PINK = '#FF9FBC'
PINK_D = '#E8658E'
PINK_L = '#FFD0E2'      # A 套主体：淡粉在白格子上会糊，这里压深一档
PINK_IN = '#FFA3C0'
CREAM = '#FFF1E4'
CARROT = '#FF9E52'
CARROT_D = '#E8792F'
LEAF = '#5CBE88'
LEAF_D = '#4FAE78'


def svg(inner, shadow=None):
    """包一层 SVG；shadow=(dy, blur, color, opacity) 时套软投影，和水果家族一致。"""
    if shadow:
        dy, bl, col, op = shadow
        defs = (f'<defs><filter id="mz" x="-30%" y="-30%" width="170%" height="180%">'
                f'<feDropShadow dx="0" dy="{dy}" stdDeviation="{bl}" '
                f'flood-color="{col}" flood-opacity="{op}"/></filter></defs>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
                f'{defs}<g filter="url(#mz)">{inner}</g></svg>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{inner}</svg>'


# ============ A 软糖平涂 ============

def rabbit_a():
    """粉奶油兔脸：宽耳 + 大眼高光 + Y 字嘴，投影与水果同款。"""
    inner = (
        # 耳朵（先画，被头压住下缘，接缝自然）
        f'<g transform="rotate(-12 37 31)"><ellipse cx="37" cy="31" rx="9.6" ry="18" fill="{PINK_L}"/>'
        f'<ellipse cx="37" cy="32.5" rx="4.7" ry="11.4" fill="{PINK_IN}"/></g>'
        f'<g transform="rotate(12 63 31)"><ellipse cx="63" cy="31" rx="9.6" ry="18" fill="{PINK_L}"/>'
        f'<ellipse cx="63" cy="32.5" rx="4.7" ry="11.4" fill="{PINK_IN}"/></g>'
        # 头
        f'<ellipse cx="50" cy="62" rx="25.6" ry="23.6" fill="{PINK_L}"/>'
        # 腮红
        f'<ellipse cx="32.4" cy="68.4" rx="5.2" ry="3.5" fill="{PINK}" opacity=".45"/>'
        f'<ellipse cx="67.6" cy="68.4" rx="5.2" ry="3.5" fill="{PINK}" opacity=".45"/>'
        # 眼 + 双高光
        f'<circle cx="40.8" cy="58.6" r="4.2" fill="{INK}"/><circle cx="39.6" cy="57.2" r="1.5" fill="#fff"/>'
        f'<circle cx="42.2" cy="60.2" r=".8" fill="#fff"/>'
        f'<circle cx="59.2" cy="58.6" r="4.2" fill="{INK}"/><circle cx="58" cy="57.2" r="1.5" fill="#fff"/>'
        f'<circle cx="60.6" cy="60.2" r=".8" fill="#fff"/>'
        # 鼻（圆角三角）
        f'<path d="M47,65.6 C48.4,64.7 51.6,64.7 53,65.6 C52.3,68.4 51.2,69.6 50,69.6 '
        f'C48.8,69.6 47.7,68.4 47,65.6 Z" fill="{PINK_D}"/>'
        # Y 字嘴
        f'<path d="M50,69.6 L50,71.6" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linecap="round"/>'
        f'<path d="M50,71.4 Q48,74.6 45.4,74" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linecap="round"/>'
        f'<path d="M50,71.4 Q52,74.6 54.6,74" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linecap="round"/>'
    )
    return svg(inner, (2.4, 2.6, '#9E5B70', '.24'))


def carrot_a():
    """软糖平涂胡萝卜：三片叶先画、身体压在上面（叶子根部藏在身后，不会在橘色身上留绿斜条）。"""
    inner = (
        # 三片叶（先画，被身体压住根部）
        f'<path d="M49,26 C43,24.6 37.6,19 36,11.4 C42.6,11.8 48.2,18.4 49,26 Z" fill="{LEAF_D}"/>'
        f'<path d="M51,26 C57,24.6 62.4,19 64,11.4 C57.4,11.8 51.8,18.4 51,26 Z" fill="{LEAF_D}"/>'
        f'<path d="M50,26.6 C48.4,17.6 50,8.6 53.6,3.8 C57.6,8.8 55.8,19.6 50,26.6 Z" fill="{LEAF}"/>'
        # 身体
        f'<path d="M50,90 C46,73 39.2,52 37.2,38.4 C35.4,29.4 41.6,24.6 50,24.6 '
        f'C58.4,24.6 64.6,29.4 62.8,38.4 C60.8,52 54,73 50,90 Z" fill="{CARROT}"/>'
        # 筋（两道短竖，只在身体中段；不要加白色高光，和筋叠在一起像划痕）
        f'<path d="M44.8,42 C44,45.6 44.4,48.6 45.6,51" fill="none" stroke="{CARROT_D}" '
        f'stroke-width="2.4" stroke-linecap="round" opacity=".45"/>'
        f'<path d="M55,54 C54.2,57.6 53.6,60 53,62" fill="none" stroke="{CARROT_D}" '
        f'stroke-width="2.4" stroke-linecap="round" opacity=".45"/>'
    )
    return svg(inner, (2.4, 2.6, '#9E5B2E', '.24'))


# ============ B 几何极简 ============

def rabbit_b():
    """几何版：圆头 + 圆角矩形耳 + 点眼，纯色无投影，28px 最不容易糊。"""
    inner = (
        f'<g transform="rotate(-9 37 30)"><rect x="29" y="10" width="16" height="37" rx="8" fill="{PINK}"/>'
        f'<rect x="34" y="17" width="6.4" height="23" rx="3.2" fill="#FFD3E0"/></g>'
        f'<g transform="rotate(9 63 30)"><rect x="55" y="10" width="16" height="37" rx="8" fill="{PINK}"/>'
        f'<rect x="59.6" y="17" width="6.4" height="23" rx="3.2" fill="#FFD3E0"/></g>'
        f'<circle cx="50" cy="62" r="26" fill="{PINK}"/>'
        f'<circle cx="40.4" cy="59" r="4.2" fill="{INK_SOFT}"/><circle cx="39.2" cy="57.6" r="1.4" fill="#fff"/>'
        f'<circle cx="59.6" cy="59" r="4.2" fill="{INK_SOFT}"/><circle cx="58.4" cy="57.6" r="1.4" fill="#fff"/>'
        f'<path d="M46.6,66.6 C48.2,65.6 51.8,65.6 53.4,66.6 C52.6,69.6 51.4,70.8 50,70.8 '
        f'C48.6,70.8 47.4,69.6 46.6,66.6 Z" fill="#C6426B"/>'
        f'<path d="M50,70.8 L50,72.6" fill="none" stroke="{INK_SOFT}" stroke-width="2.6" stroke-linecap="round"/>'
        f'<path d="M50,72.4 Q48,75.4 45.6,74.8" fill="none" stroke="{INK_SOFT}" stroke-width="2.6" '
        f'stroke-linecap="round"/>'
        f'<path d="M50,72.4 Q52,75.4 54.4,74.8" fill="none" stroke="{INK_SOFT}" stroke-width="2.6" '
        f'stroke-linecap="round"/>'
    )
    return svg(inner)


def carrot_b():
    """几何版胡萝卜：倒锥身 + 三片扇形叶，无投影。"""
    inner = (
        f'<path d="M50,92 C42.4,72 35.6,48 35.2,38 C34.8,30.6 41.4,26.4 50,26.4 '
        f'C58.6,26.4 65.2,30.6 64.8,38 C64.4,48 57.6,72 50,92 Z" fill="{CARROT}"/>'
        f'<path d="M45.6,50 C44.8,54.6 45.6,57.6 47,60" fill="none" stroke="{CARROT_D}" '
        f'stroke-width="3" stroke-linecap="round" opacity=".4"/>'
        f'<ellipse cx="39.8" cy="15.2" rx="6.2" ry="10.6" fill="{LEAF_D}" transform="rotate(-30 39.8 15.2)"/>'
        f'<ellipse cx="60.2" cy="15.2" rx="6.2" ry="10.6" fill="{LEAF_D}" transform="rotate(30 60.2 15.2)"/>'
        f'<ellipse cx="50" cy="10.2" rx="6.4" ry="11" fill="{LEAF}"/>'
    )
    return svg(inner)


# ============ D 徽章 ============

def rabbit_d():
    """徽章版：粉圆底 + 白色兔剪影 + 粉色五官，读作「玩家棋子」。"""
    inner = (
        f'<circle cx="50" cy="50" r="46" fill="#FFD9E6"/>'
        f'<circle cx="50" cy="50" r="46" fill="none" stroke="#FFC2D6" stroke-width="2.4"/>'
        f'<g fill="#FFFFFF">'
        f'<g transform="rotate(-12 38 32)"><rect x="31.4" y="14" width="13.2" height="36" rx="6.6"/></g>'
        f'<g transform="rotate(12 62 32)"><rect x="55.4" y="14" width="13.2" height="36" rx="6.6"/></g>'
        f'<circle cx="50" cy="64" r="21.6"/>'
        f'</g>'
        f'<circle cx="41.6" cy="61" r="3.8" fill="{PINK_D}"/><circle cx="58.4" cy="61" r="3.8" fill="{PINK_D}"/>'
        f'<ellipse cx="34.6" cy="68" rx="4" ry="2.7" fill="#FFB3CC" opacity=".8"/>'
        f'<ellipse cx="65.4" cy="68" rx="4" ry="2.7" fill="#FFB3CC" opacity=".8"/>'
        f'<path d="M47.4,68 C48.6,67.3 51.4,67.3 52.6,68 C52,70.2 51.1,71.2 50,71.2 '
        f'C48.9,71.2 48,70.2 47.4,68 Z" fill="{PINK_D}"/>'
        f'<path d="M50,71.2 L50,72.8" fill="none" stroke="{PINK_D}" stroke-width="2.3" stroke-linecap="round"/>'
        f'<path d="M50,72.6 Q48.4,75 46.4,74.6" fill="none" stroke="{PINK_D}" stroke-width="2.3" '
        f'stroke-linecap="round"/>'
        f'<path d="M50,72.6 Q51.6,75 53.6,74.6" fill="none" stroke="{PINK_D}" stroke-width="2.3" '
        f'stroke-linecap="round"/>'
    )
    return svg(inner)


def carrot_d():
    """徽章版胡萝卜：奶油圆底 + 橙萝卜（橙压在浅底上，比白剪影对比高得多）。"""
    inner = (
        f'<circle cx="50" cy="50" r="46" fill="#FFF0DC"/>'
        f'<circle cx="50" cy="50" r="46" fill="none" stroke="#FFD9B0" stroke-width="2.4"/>'
        f'<path d="M50,88 C44.4,71 38.8,53 37.4,45.6 C35.8,37 41.6,33 50,33 '
        f'C58.4,33 64.2,37 62.6,45.6 C61.2,53 55.6,71 50,88 Z" fill="{CARROT}"/>'
        f'<path d="M46,50 C45.4,53.6 46,56 47,58" fill="none" stroke="{CARROT_D}" '
        f'stroke-width="2.6" stroke-linecap="round" opacity=".4"/>'
        f'<path d="M50,34.5 C44.6,32.4 40.4,27 39.6,20.4 C45.4,21 49.6,26.6 50,34.5 Z" fill="{LEAF_D}"/>'
        f'<path d="M50,34.5 C55.6,32.6 60.2,27.6 61.4,21 C65.4,26.4 56.6,33.6 50,34.5 Z" fill="{LEAF}"/>'
        f'<path d="M50,35 C48.8,27 50,19.6 53.2,15.4 C56.4,19.6 55,29 50,35 Z" fill="{LEAF}"/>'
    )
    return svg(inner)


CANDIDATES = {
    'R-A': ('兔子 · A 软糖平涂（与水果同族）', rabbit_a()),
    'R-B': ('兔子 · B 几何极简（最抗缩小）', rabbit_b()),
    'R-D': ('兔子 · D 徽章（棋子感）', rabbit_d()),
    'C-A': ('胡萝卜 · A 软糖平涂', carrot_a()),
    'C-B': ('胡萝卜 · B 几何极简', carrot_b()),
    'C-D': ('胡萝卜 · D 徽章', carrot_d()),
}


def main():
    apply = '--apply' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    for k, (label, s) in CANDIDATES.items():
        with open(os.path.join(OUT, f'{k}.svg'), 'w', encoding='utf-8') as f:
            f.write(s)
        print(f'  {k:4s} {label}')
    print(f'\n{len(CANDIDATES)} 个候选 → {OUT}')
    if apply:
        want = [a for a in sys.argv[1:] if not a.startswith('--')]
        pair = {'start': want[0], 'goal': want[1]} if len(want) == 2 else {}
        if not pair:
            sys.exit('用法：--apply R-D C-D（先兔子后胡萝卜）')
        icons = os.path.join(ROOT, 'icons')
        for role, key in pair.items():
            src = CANDIDATES[key][1]
            dst = os.path.join(icons, f'maze-{role}.svg')
            with open(dst, 'w', encoding='utf-8') as f:
                f.write(src)
            print(f'  → icons/maze-{role}.svg  ({key})   {len(src)} B')


if __name__ == '__main__':
    main()
