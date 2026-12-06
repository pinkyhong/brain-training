# -*- coding: utf-8 -*-
"""把 t/*.txt 的译文按序号对齐到 keys.json，校验后注入 index.html。

译文件格式：`序号<TAB>译文`（一行一条，序号必须与 keys.json 一致）。
校验不通过直接报错退出，避免把错位词条写进页面。

运行：python3 i18n/build.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'index.html')
TDIR = os.path.join(HERE, 't')

LANGS = ['zh-Hant', 'en', 'ja']
START = '<!--I18N-START-->'
END = '<!--I18N-END-->'


def load_keys():
    return json.load(open(os.path.join(HERE, 'keys.json'), encoding='utf-8'))['keys']


def load_lang(code):
    """读该语言所有分片，返回 {序号: 译文}"""
    out = {}
    for fn in sorted(os.listdir(TDIR)):
        if not fn.startswith(code + '-') or not fn.endswith('.txt'):
            continue
        for ln, line in enumerate(open(os.path.join(TDIR, fn), encoding='utf-8'), 1):
            line = line.rstrip('\n')
            if not line.strip():
                continue
            if '\t' not in line:
                sys.exit(f'[错误] {fn}:{ln} 缺少制表符：{line[:40]}')
            idx, val = line.split('\t', 1)
            if not idx.strip().isdigit():
                sys.exit(f'[错误] {fn}:{ln} 序号不是数字：{idx[:20]}')
            i = int(idx)
            if i in out:
                sys.exit(f'[错误] {fn}:{ln} 序号 {i} 重复')
            out[i] = val
    return out


def main():
    keys = load_keys()
    n = len(keys)
    dicts = {}
    bad = False
    for code in LANGS:
        got = load_lang(code)
        missing = [i for i in range(n) if i not in got]
        extra = [i for i in got if i >= n or i < 0]
        if missing:
            print(f'[错误] {code} 缺少 {len(missing)} 条：{missing[:12]}')
            bad = True
        if extra:
            print(f'[错误] {code} 多出序号：{extra[:12]}')
            bad = True
        dicts[code] = got
    if bad:
        sys.exit(1)

    payload = {code: {keys[i]: dicts[code][i] for i in range(n)} for code in LANGS}
    # 词条本身相同的丢掉，减小体积
    slim = {}
    for code, m in payload.items():
        slim[code] = {k: v for k, v in m.items() if v != k}

    html = open(SRC, encoding='utf-8').read()
    js = (START + '\n<script>window.I18N_DICT='
          + json.dumps(slim, ensure_ascii=False, separators=(',', ':'))
          + ';</script>\n' + END)
    if START in html:
        html = re.sub(re.escape(START) + r'.*?' + re.escape(END), js, html, flags=re.S)
    else:
        sys.exit('[错误] index.html 里没有 I18N 标记，请先手工加上')

    open(SRC, 'w', encoding='utf-8').write(html)
    kept = {c: len(slim[c]) for c in LANGS}
    print(f'注入完成：{n} 条词条 × {len(LANGS)} 种语言')
    print('  实际写入（与原文相同的不写）:', kept)
    print('  index.html 体积: %.0f KB' % (len(html.encode()) / 1024))


if __name__ == '__main__':
    main()
