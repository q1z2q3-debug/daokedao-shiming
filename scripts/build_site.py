# -*- coding: utf-8 -*-
"""构建《释名》站点：book/k/*.md -> docs/k/NNN.html + 首页/叙/总目/待补。"""
import json, os, re, html

ROOT = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.join(ROOT, '..', 'book')
DOCS = os.path.join(ROOT, '..', 'docs')
K = os.path.join(DOCS, 'k')
SITE = 'https://q1z2q3-debug.github.io/daokedao-shiming'
VER = open(os.path.join(ROOT, '..', 'VERSION'), encoding='utf-8').read().strip()

CSS = '''
:root{--paper:#F7F4EE;--ink:#25211D;--zhe:#994433;--fade:#7C6D5C;--line:#D9CFBF}
body{background:var(--paper);color:var(--ink);font-family:"Noto Serif SC","Songti SC","Source Han Serif SC",serif;
margin:0;padding:0;line-height:1.95;font-size:17px}
.page{max-width:780px;margin:0 auto;padding:44px 26px 96px}
h1{font-size:26px;font-weight:700;letter-spacing:2px;line-height:1.6;margin:0 0 6px}
h2{font-size:17px;font-weight:700;letter-spacing:3px;color:var(--zhe);margin:38px 0 10px;
padding-left:12px;border-left:3px solid var(--zhe)}
p{margin:0 0 1.05em;text-align:justify;text-indent:0}
.meta{text-align:center;color:var(--fade);font-size:13px;letter-spacing:1.5px;margin:6px 0 26px}
figure{margin:26px 0 30px;text-align:center}
figure img{max-width:100%;border:1px solid var(--line);background:#fff}
figcaption{color:var(--fade);font-size:13px;letter-spacing:1px;margin-top:8px}
.foot{text-align:center;color:var(--fade);font-size:14px;margin-top:46px;
padding-top:18px;border-top:1px solid var(--line)}
.toc p{margin:0 0 6px}
.toc a{color:var(--ink);text-decoration:none;border-bottom:1px dotted var(--line)}
em{font-style:normal;color:var(--zhe);font-weight:700}
strong{font-weight:700;color:var(--ink)}
ul{margin:0 0 1.05em;padding-left:1.6em}
ul li{margin:0 0 .4em}
hr{border:0;border-top:1px solid var(--line);margin:30px 0}
.juan{margin:22px 0 0;color:var(--fade);font-size:13px;letter-spacing:2px}
'''

SHELL = '''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<style>{css}</style></head>
<body><div class="page">
{body}
<div class="foot">{foot}</div>
</div></body></html>
'''

def load_ch():
    return json.load(open(os.path.join(BOOK, 'chapters.json'), encoding='utf-8'))['items']

def load27():
    return json.load(open(os.path.join(BOOK, '27.json'), encoding='utf-8'))['items']

def inline(s):
    s = html.escape(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return s

def md2html(md):
    lines = md.split('\n')
    out, ul = [], []
    def flush():
        nonlocal ul
        if ul:
            out.append('<ul>%s</ul>' % ''.join('<li>%s</li>' % inline(x) for x in ul))
            ul = []
    for ln in lines:
        s = ln.rstrip()
        if s.startswith('# '):
            flush(); out.append('<h1>%s</h1>' % inline(s[2:].strip()))
        elif s.startswith('## '):
            flush(); out.append('<h2>%s</h2>' % inline(s[3:].strip()))
        elif s.startswith('- '):
            ul.append(s[2:].strip())
        elif s.strip().startswith('> '):
            flush(); out.append('<p class="quote">%s</p>' % inline(s[2:].strip()))
        elif s.strip():
            flush(); out.append('<p>%s</p>' % inline(s.strip()))
        else:
            flush()
    flush()
    return '\n'.join(out)

def zi_of(c):
    """田字格字：篇名首字（释天 -> 天）。"""
    return c['key'][1:] if len(c['key']) > 1 else c['key']

def build_ke():
    os.makedirs(K, exist_ok=True)
    chs = load_ch()
    cnt = 0
    for c in chs:
        p = os.path.join(BOOK, 'k', c['file'])
        if not os.path.exists(p):
            continue
        md = open(p, encoding='utf-8').read()
        body = md2html(md)
        n = c['no']
        fig1 = 'assets/fig1/%03da-tu1.jpg' % n
        fig2 = 'assets/fig2/%03d.svg' % n
        tian = 'assets/tian/%03d.png' % n
        fig = ('<figure><img src="../%s" alt="图一 纸本"><figcaption>图一　纸本（所训之象）</figcaption></figure>'
               % fig1)
        tail = ('<figure><img src="../%s" alt="图二 义理"><figcaption>图二　义理（所立之界）</figcaption></figure>'
                '<figure><img src="../%s" alt="田字格" style="max-width:300px"><figcaption>田字格 正字「%s」</figcaption></figure>'
                % (fig2, tian, zi_of(c)))
        i = body.find('<h2>')
        body = body[:i] + fig + body[i:] if i > 0 else body + fig
        body += tail
        foot = '%s　第 %d 课' % (c['title'], n)
        open(os.path.join(K, '%03d.html' % n), 'w', encoding='utf-8').write(
            SHELL.format(title='第%03d课　%s ｜ 润泽说 道可道之释名' % (n, c['title']),
                         desc='润泽说 道可道之释名 · 二十七篇逐篇读',
                         canonical=SITE + '/k/%03d.html' % n, css=CSS, body=body, foot=foot))
        cnt += 1
    return cnt, chs

def build_pages(cnt, chs):
    # 叙
    md = open(os.path.join(BOOK, '叙.md'), encoding='utf-8').read()
    open(os.path.join(DOCS, 'intro.html'), 'w', encoding='utf-8').write(
        SHELL.format(title='叙 ｜ 润泽说 道可道之释名', desc='说文以形、尔雅以类之后，为什么读释名',
                     canonical=SITE + '/intro.html', css=CSS, body=md2html(md),
                     foot='润泽说 道可道之释名 · v' + VER))
    items = load27()
    done_nos = set(c['no'] for c in chs if os.path.exists(os.path.join(K, '%03d.html' % c['no'])))
    # 总目：八卷分组
    rows, cur = [], None
    for it in items:
        if it['juan'] != cur:
            cur = it['juan']
            rows.append('<p class="juan">%s</p>' % cur)
        nm = it['name'] + '第' + it['num']
        if it['no'] in done_nos:
            rows.append('<p><a href="k/%03d.html">第%03d课　%s</a></p>' % (it['no'], it['no'], nm))
        else:
            rows.append('<p style="color:#7C6D5C">第%03d课　%s　（待补）</p>' % (it['no'], nm))
    mulu = ('<h1>二十七篇总目</h1><div class="meta">八卷二十七篇　以声立训　共二十七课</div>'
            '<p>由天地山川而州国形体，而姿容亲属，而言语饮食，而衣服宫室，而床帐书契，'
            '而器用兵车船，而疾病丧制——由外而内，由生而死。一篇一导读，一名一问声。</p>'
            '<div class="toc">%s</div>') % ''.join(rows)
    open(os.path.join(DOCS, 'mulu.html'), 'w', encoding='utf-8').write(
        SHELL.format(title='总目 ｜ 润泽说 道可道之释名', desc='二十七篇总目', canonical=SITE + '/mulu.html',
                     css=CSS, body=mulu, foot='润泽说 道可道之释名 · v' + VER))
    # 待补
    pend = [it for it in items if it['no'] not in done_nos]
    if not pend:
        dbody = ('<h1>待补</h1><div class="meta">导读 27／27 篇　·　逐条读本 0 条</div>'
                 '<p style="text-align:center;color:#7C6D5C">二十七篇导读已全部落齐，双图与田字格齐备。</p>'
                 '<p style="text-align:center;color:#7C6D5C">下一阶段：一篇之内逐条读（一条一课，依原本次第，不跳条、不并条）。此列尚未开卷。</p>')
    else:
        dbody = ('<h1>待补</h1><div class="meta">已落 %d 篇／共 27 篇</div><p>%s</p>'
                 % (27 - len(pend), '、'.join(it['name'] + '第' + it['num'] for it in pend)))
    open(os.path.join(DOCS, 'daihu.html'), 'w', encoding='utf-8').write(
        SHELL.format(title='待补 ｜ 润泽说 道可道之释名', desc='待补之篇', canonical=SITE + '/daihu.html',
                     css=CSS, body=dbody, foot='润泽说 道可道之释名 · v' + VER))
    # 首页
    recent = ''.join('<p><a href="k/%03d.html">第%03d课　%s</a></p>' % (c['no'], c['no'], c['title'])
                     for c in chs if os.path.exists(os.path.join(K, '%03d.html' % c['no'])))
    body = ('<h1>润泽说 道可道之释名</h1>'
            '<div class="meta">八卷 · 二十七篇 · 以声立训 · 卷一至卷五已全十七篇，卷六已全四篇，卷七已全五篇，卷八开篇 · v%s</div>'
            '<p style="text-align:center;font-size:14px"><a href="intro.html">叙</a> · '
            '<a href="mulu.html">二十七篇总目</a> · <a href="daihu.html">待补</a> · '
            '已落 <em>%d</em> 课</p>%s<hr><div class="toc">%s</div>') % (VER, cnt, apk_block(VER), recent)
    open(os.path.join(DOCS, 'index.html'), 'w', encoding='utf-8').write(
        SHELL.format(title='润泽说 道可道之释名', desc='二十七篇逐篇读：以声求名，以名见道',
                     canonical=SITE + '/', css=CSS, body=body,
                     foot='润泽说 道可道之释名 · v%s · CC BY-NC-SA 4.0' % VER))

def apk_block(ver):
    """首页下载块：包在才出块（<!-- apk-dl:start --> 包住，灌 APK 资产时剥除）。"""
    name = 'daokedao-shiming-v%s.apk' % ver
    path = os.path.join(DOCS, 'dl', name)
    if not os.path.exists(path):
        return ''
    size = '%.1f MB' % (os.path.getsize(path) / 1048576.0)
    return ('<!-- apk-dl:start --><p style="text-align:center;font-size:14px;margin:10px 0">'
            '安卓版：<a href="dl/%s">下载 APK（%s，离线可读 · 零权限）</a></p><!-- apk-dl:end -->'
            % (name, size))


def main():
    cnt, chs = build_ke()
    build_pages(cnt, chs)
    print('built %d ke; version %s' % (cnt, VER))

if __name__ == '__main__':
    main()
