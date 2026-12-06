# -*- coding: utf-8 -*-
"""把 A 皮肤图标 + 统一 UI 图标集写进 index.html（幂等，逐项断言）。

用法：python3 patch_icons.py        # 只看会改什么
      python3 patch_icons.py --write
"""
import os
import re
import sys
import build

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INDEX = os.path.join(ROOT, 'index.html')

JS_ANCHOR = 'function showWin(emoji,title,sub,buttons,opt){'
CSS_ANCHOR = '  .win-card .we{font-size:52px;line-height:1;}'


def js_block():
    icons = {}
    for k in ['refresh', 'pencil', 'bulb', 'floppy', 'check', 'cross', 'trophy', 'flag', 'players']:
        icons[k] = build.line_svg(k, 20).replace('currentColor', 'currentColor')
    glyphs = {k: build.badge_svg(k, 52) for k in build.BADGE}
    def dump(name, d):
        items = ','.join(f"{k}:'{v}'" for k, v in d.items())
        return f'var {name}={{{items}}};'
    return ('/* ===== 统一 UI 图标（SVG，替代 emoji；线稿随文字色，大图标带软底） ===== */\n'
            + dump('ICON', icons) + '\n' + dump('GLYPH', glyphs) + '\n')


def css_block():
    return (
        '  .win-card .we svg{width:52px;height:52px;display:block;margin:0 auto;}\n'
        '  .sd-act .ic svg{width:17px;height:17px;vertical-align:-3px;}\n'
        '  .icon-btn.save-mini svg{width:20px;height:20px;}\n'
        '  #flPrompt svg{width:19px;height:19px;vertical-align:-3px;margin-right:4px;}\n'
        '  .tut-demo-ic{width:40px;height:40px;display:inline-block;vertical-align:-9px;}\n'
        '  .tut-demo-ar{color:#9C93AE;font-weight:900;margin:0 6px;}\n'
    )


def base64_map(s):
    """把 5 段唯一 base64 换成对应 svg 文件（按最近的 data-ng / data-mode 判定）"""
    out = s
    seen = {}
    for m in re.finditer(r'data:image/svg\+xml;base64,[A-Za-z0-9+/=]+', s):
        blob = m.group(0)
        if blob in seen:
            continue
        head = s[max(0, m.start() - 400):m.start()]
        g = re.findall(r'data-ng="(\w+)"', head)
        d = re.findall(r'data-mode="(\w+)"', head)
        if d and (not g or head.rfind('data-mode') > head.rfind('data-ng')):
            seen[blob] = 'icons/iron8.svg'
        elif g:
            seen[blob] = f'icons/proj-{g[-1]}.svg'
        else:
            raise SystemExit('无法判定 base64 归属：' + head[-80:])
    for blob, path in seen.items():
        out = out.replace(blob, path)
    return out, seen


def main(write=False):
    s = open(INDEX, encoding='utf-8').read()
    orig_len = len(s)
    log = []

    # 1) 游戏 / 铁人图标 -> svg 文件
    s, seen = base64_map(s)
    log.append(f'base64 -> svg：{len(seen)} 段')
    for t in ['slide', 'memory', 'link', 'merge', 'schulte', 'flash']:
        n = s.count(f'icons/proj-{t}.png')
        s = s.replace(f'icons/proj-{t}.png', f'icons/proj-{t}.svg')
        log.append(f'proj-{t}.png -> svg ×{n}')
    for t in ['iron3', 'iron5']:
        n = s.count(f'icons/{t}.png')
        s = s.replace(f'icons/{t}.png', f'icons/{t}.svg')
        log.append(f'{t}.png -> svg ×{n}')

    # 2) 刷新图标 -> 新线稿
    old_refresh = re.search(r'<svg viewBox="0 0 24 24" width="22" height="22".*?</svg>', s, re.S)
    assert old_refresh, '找不到旧刷新图标'
    old = old_refresh.group(0)
    new = build.line_svg('refresh', 22)
    n = s.count(old)
    s = s.replace(old, new)
    log.append(f'刷新图标替换 ×{n}')

    # 3) 注入 ICON / GLYPH
    assert JS_ANCHOR in s
    if 'var GLYPH=' not in s:
        s = s.replace(JS_ANCHOR, js_block() + JS_ANCHOR, 1)
        log.append('注入 ICON / GLYPH')
    if '.win-card .we svg' not in s:
        s = s.replace(CSS_ANCHOR, CSS_ANCHOR + '\n' + css_block(), 1)
        log.append('注入图标尺寸 CSS')

    # 4) showWin 调用点的 emoji -> GLYPH
    pairs = [
        ("showWin('🎉'", 'showWin(GLYPH.party'),
        ("showWin('🏁'", 'showWin(GLYPH.flag'),
        ("showWin('🔁'", 'showWin(GLYPH.retry'),
        ("showWin('✅'", 'showWin(GLYPH.check'),
        ("showWin('💪'", 'showWin(GLYPH.spark'),
        ("showWin(win?'🏆':(tie?'🤝':'💪')", "showWin(win?GLYPH.trophy:(tie?GLYPH.equal:GLYPH.spark)"),
        ("showWin(w?'🏆':(tie?'🤝':'💪')", "showWin(w?GLYPH.trophy:(tie?GLYPH.equal:GLYPH.spark)"),
        ("showWin(win?'🏆':(tie?'🤝':'💪')", "showWin(win?GLYPH.trophy:(tie?GLYPH.equal:GLYPH.spark)"),
    ]
    for a, b in pairs:
        n = s.count(a)
        if n:
            s = s.replace(a, b)
            log.append(f'{a[:34]}… -> GLYPH ×{n}')

    # 4b) PK 结算标题里的奖杯（图标已在左侧，文字里去掉）
    n = s.count("win?'🏆 你更快！'")
    if n:
        s = s.replace("win?'🏆 你更快！'", "win?'你更快！'")
        log.append(f'结算标题去掉 🏆 ×{n}')

    # 5) 大厅卡片里的 we 图标
    for emo, key in [('🏅', 'players'), ('📣', 'mega'), ('🏁', 'flag')]:
        a = f'<div class="we">{emo}</div>'
        b = f"' + GLYPH.{key} + '"
        n = s.count(a)
        if n:
            s = s.replace(a, b.replace("' + ", "'+").replace(" + '", "+'"))
            log.append(f'we {emo} -> GLYPH.{key} ×{n}')

    # 6) 快闪提示文字：textContent -> innerHTML + 图标
    fl = [
        ("$('#flPrompt').textContent='✅ 正确';",
         "$('#flPrompt').innerHTML=ICON.check+'正确';"),
        ("$('#flPrompt').textContent='❌ 答错了，本题重来';",
         "$('#flPrompt').innerHTML=ICON.cross+'答错了，本题重来';"),
        ("$('#flPrompt').textContent='❌ 正确是 '+F.seqs[F.q];",
         "$('#flPrompt').innerHTML=ICON.cross+'正确是 '+F.seqs[F.q];"),
    ]
    for a, b in fl:
        assert a in s, a
        s = s.replace(a, b)
        log.append('快闪提示图标 ×1')

    # 7) 数独操作按钮的 iconfont emoji -> svg
    for emo, key in [('✎', 'pencil'), ('💡', 'bulb'), ('💾', 'floppy')]:
        a = f'<span class="ic">{emo}</span>'
        assert a in s, a
        s = s.replace(a, f'<span class="ic">{build.line_svg(key, 17)}</span>')
        log.append(f'数独按钮 {emo} -> {key}')

    # 8) 存档小按钮的 emoji
    a = "b.title='保存进度'; b.textContent='💾';"
    assert a in s
    s = s.replace(a, "b.title='保存进度'; b.innerHTML=ICON.floppy;")
    a2 = "nb.title='保存进度'; nb.textContent='💾';"
    assert a2 in s
    s = s.replace(a2, "nb.title='保存进度'; nb.innerHTML=ICON.floppy;")
    log.append('存档按钮 💾 -> ICON.floppy ×2')

    # 9) 迷宫教程里的 🐰 → 🍎
    if "'🐰 → 🍎'" in s:
        s = s.replace("'🐰 → 🍎'", "'{{RABBIT_APPLE}}'")
        old2 = """  else { mini.innerHTML='<div style="font-size:34px">'+t.demo+'</div>'; }"""
        assert old2 in s
        s = s.replace(old2, """  else if(t.demo==='{{RABBIT_APPLE}}'){
    mini.innerHTML='<div style="font-size:34px">'
      +'<span class="tut-demo-ic">'+NG_RABBIT_SVG+'</span>'
      +'<span class="tut-demo-ar">→</span>'
      +'<span class="tut-demo-ic">'+NG_APPLE_SVG+'</span></div>';
  }
  else { mini.innerHTML='<div style="font-size:34px">'+t.demo+'</div>'; }""")
        log.append('迷宫教程 emoji -> 图形')

    left = re.findall(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]', s)
    log.append(f'剩余 emoji：{len(left)} 个 -> {"".join(sorted(set(left)))}')
    log.append(f'体积 {orig_len} -> {len(s)}')

    print('\n'.join(log))
    if write:
        open(INDEX, 'w', encoding='utf-8').write(s)
        print('written', INDEX)
    else:
        print('\n(dry-run，加 --write 落盘)')


if __name__ == '__main__':
    main('--write' in sys.argv)
