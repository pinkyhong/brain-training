# -*- coding: utf-8 -*-
"""从 index.html 提取多语言词条底表。

提取口径（**必须与运行时匹配口径一致**）：
  1. 只要含中日韩汉字的片段；
  2. 空白折叠成单个空格，**不 strip**——保留首尾空格，这样
     `'已邀请 ' + n + ' 人'` 这种拼接片段换语言时字序才对得上；
  3. 跳过 <script>/<style> 内容、跳过纯符号/纯数字。

产物 i18n/strings.json：{"keys":[...], "attrs":[...]}
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'index.html')
OUT = os.path.join(HERE, 'strings.json')

CJK = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff]')
WS = re.compile(r'\s+')


def norm(s):
    return WS.sub(' ', s)


def from_static_html(html):
    """<script>/<style> 之外的所有标签间文本 + 提示类属性"""
    body = re.sub(r'<script(?![^>]*src=)[^>]*>.*?</script>', '', html, flags=re.S)
    body = re.sub(r'<style.*?</style>', '', body, flags=re.S)
    body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    out = []
    for t in re.findall(r'>([^<>]+)<', body):
        t = norm(t)
        if CJK.search(t):
            out.append(t)
    return out


def from_js_literals(html):
    """JS 字面量：去标签后剩下的文字部分（拼接片段天然被引号切开）"""
    lits = set(re.findall(r"'([^'\\\n]{0,300})'", html))
    lits |= set(re.findall(r'"([^"\\\n]{0,300})"', html))
    out = []
    for s in lits:
        if 'http' in s:
            continue
        t = re.sub(r'<[^>]*>', '', s)          # 去掉嵌在字符串里的标签
        t = t.replace('\\n', ' ').replace('\\u3000', ' ')
        t = norm(t)
        if not CJK.search(t):
            continue
        if not re.search(r'[\u4e00-\u9fff]', t) and len(t) <= 2:
            continue                            # 单个假名之类不单独收
        out.append(t)
    return out


def from_attrs(html):
    out = set()
    for a, v in re.findall(r'(placeholder|alt|title|aria-label)="([^"]*)"', html):
        v = norm(v)
        if CJK.search(v):
            out.add(v)
    return sorted(out)


def main():
    html = open(SRC, encoding='utf-8').read()
    items = from_static_html(html) + from_js_literals(html)
    keys = sorted({k for k in items if k.strip()})
    data = {'keys': keys, 'attrs': from_attrs(html)}
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('词条', len(keys), '| 属性词', len(data['attrs']))
    print('字符量', sum(len(k) for k in keys))


if __name__ == '__main__':
    main()
