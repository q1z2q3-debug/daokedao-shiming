import math
# -*- coding: utf-8 -*-
"""图一：纸本（1328×699），Pillow 分层手绘。
画布 760×400，三倍超采（SS=3），落盘 resize 1328×699。
五色：纸(245,238,222) 墨(52,48,44) 淡(118,112,102) 赭(164,92,48) 白(250,247,240)
用法：python3 scripts/fig/scene.py [n...]
"""
import os, sys, random
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
W, H, SS = 760, 400, 3
KW = 0.95
PAPER = (245, 238, 222)
INK = (52, 48, 44)
FADE = (118, 112, 102)
ZHE = (164, 92, 48)
WHITE = (250, 247, 240)

def canvas():
    img = Image.new('RGB', (int(W * SS), int(H * SS)), PAPER)
    d = ImageDraw.Draw(img)
    rnd = random.Random(20261208)
    for _ in range(int(9000 * KW)):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        c = rnd.randrange(18)
        d.point((x, y), fill=(236 - c, 229 - c, 212 - c))
    for _ in range(240):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        r = rnd.randrange(30, 130) * SS // 3
        d.ellipse([x - r, y - r, x + r, y + r], outline=(238, 231, 214))
    return img, d

def P(x, y):
    return (int(x * SS), int(y * SS))

def ink(d, pts, w=2.2, col=INK, jit=0.7):
    """折线笔触：带轻微抖动，两遍叠画。"""
    rnd = random.Random(hash(tuple(pts[:3])) % 99991)
    for k in range(2):
        pp = []
        for (x, y) in pts:
            pp.append(P(x + rnd.uniform(-jit, jit), y + rnd.uniform(-jit, jit)))
        d.line(pp, fill=col, width=max(1, int(w * SS * 0.7)))

def box(d, x0, y0, x1, y1, w=1.8, col=INK):
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    ink(d, pts, w=w, col=col)

def dot(d, x, y, r=3, col=ZHE):
    d.ellipse([x * SS - r * SS, y * SS - r * SS, x * SS + r * SS, y * SS + r * SS], fill=col)

def txt(d, x, y, s, size=22, col=INK, bold=False, anchor='mm'):
    f = ImageFont.truetype(SERIF_B if bold else SERIF, int(size * SS))
    d.text((x * SS, y * SS), s, font=f, fill=col, anchor=anchor)

def caption(d, x, y, s, size=15, col=FADE):
    """竖排题款，右列先读。"""
    f = ImageFont.truetype(SERIF, int(size * SS))
    for i, ch in enumerate(s):
        d.text((x * SS, (y + i * size * 1.12) * SS), ch, font=f, fill=col, anchor='mt')

def seal(d, x, y, s=26):
    d.rectangle([x * SS, y * SS, (x + s) * SS, (y + s) * SS], fill=ZHE)
    f = ImageFont.truetype(SERIF, int(s * 0.62 * SS))
    d.text(((x + s / 2) * SS, ((y + s * 0.28) * SS)), '潤', font=f, fill=PAPER, anchor='mm')
    d.text(((x + s / 2) * SS, ((y + s * 0.74) * SS)), '澤', font=f, fill=PAPER, anchor='mm')

# ---------- 五个场景 ----------

def sc_gui(d):
    """001 释诂：八字环一训。中央「始」，四周八方各一字，以线连之。"""
    cx, cy = 300, 196
    box(d, cx - 46, cy - 26, cx + 46, cy + 26, w=2.4)
    txt(d, cx, cy, '始', 26, INK, True)
    ring = ['初', '哉', '首', '基', '肇', '祖', '元', '胎']
    import math
    for i, ch in enumerate(ring):
        a = -math.pi / 2 + i * math.pi / 4
        x, y = cx + 150 * math.cos(a), cy + 108 * math.sin(a)
        ink(d, [(cx + 44 * math.cos(a), cy + 26 * math.sin(a)), (x - 17 * math.cos(a), y - 14 * math.sin(a))],
            w=1.5, col=FADE)
        box(d, x - 19, y - 19, x + 19, y + 19, w=1.5, col=FADE)
        txt(d, x, y, ch, 21, INK)
        dot(d, x, y + 26, 2.6)
    caption(d, 600, 96, '釋詁第一　八字一訓　各據一面')
    caption(d, 622, 96, '')
    seal(d, 640, 292)

def sc_yan(d):
    """002 释言：两路一长一短，汇于「返」。"""
    ink(d, [(70, 300), (170, 300), (250, 250), (330, 200), (400, 196)], w=2.2)
    ink(d, [(70, 120), (150, 120), (215, 165), (330, 190), (400, 196)], w=1.6, col=FADE)
    txt(d, 78, 300, '還', 26, INK, True)
    txt(d, 78, 120, '復', 26, INK, True)
    box(d, 400, 172, 476, 220, w=2.4)
    txt(d, 438, 196, '返', 26, INK, True)
    ink(d, [(330, 196), (400, 196)], w=1.4, col=FADE)
    caption(d, 600, 96, '釋言第二　還復同訓　一緩一促')
    seal(d, 640, 292)

def sc_xun(d):
    """003 释训：叠字成影。"""
    box(d, 190, 120, 330, 260, w=1.6, col=FADE)
    box(d, 210, 132, 350, 272, w=2.2, col=INK)
    txt(d, 280, 202, '穆穆', 30, INK, True)
    ink(d, [(350, 150), (400, 120)], w=1.2, col=FADE)
    ink(d, [(350, 250), (400, 280)], w=1.2, col=FADE)
    txt(d, 470, 120, '敬', 24, INK, True)
    txt(d, 470, 280, '敬', 24, INK, True)
    ink(d, [(470, 152), (470, 244)], w=1, col=FADE)
    caption(d, 600, 96, '釋訓第三　一字疊而成貌　穆穆是和之敬')
    seal(d, 640, 292)

def sc_qin(d):
    """004 释亲：一己三党。"""
    cx, cy = 240, 214
    box(d, cx - 26, cy - 20, cx + 26, cy + 20, w=2.2)
    txt(d, cx, cy - 1, '己', 22, INK, True)
    ink(d, [(cx, cy - 20), (cx, 104)], w=2.0)
    ink(d, [(cx - 20, cy + 16), (144, 292)], w=1.8)
    ink(d, [(cx + 20, cy + 16), (352, 292)], w=1.8)
    for x, y, s in ((cx, 90, '宗族'), (110, 300, '母黨'), (370, 300, '妻黨')):
        box(d, x - 34, y - 15, x + 34, y + 15, w=1.4, col=FADE)
        txt(d, x, y, s, 17, INK)
    caption(d, 600, 96, '釋親第四　一己三黨　線盡見位')
    seal(d, 640, 292)

def sc_gong(d):
    """005 宫室：一堂四向的剖面。"""
    ink(d, [(60, 320), (700, 320)], w=1.2, col=FADE)
    # 门
    box(d, 96, 190, 136, 320, w=2.0)
    txt(d, 116, 130, '門', 20, INK)
    # 屏
    box(d, 160, 250, 184, 320, w=1.6, col=FADE)
    txt(d, 172, 232, '屏', 16, FADE)
    # 庭
    ink(d, [(200, 320), (200, 320)], w=1)
    txt(d, 240, 340, '庭', 18, FADE)
    # 堂
    box(d, 300, 150, 520, 320, w=2.4)
    ink(d, [(300, 150), (410, 90), (520, 150)], w=1.8)
    txt(d, 410, 168, '堂', 24, INK, True)
    # 室
    box(d, 520, 190, 640, 320, w=2.0)
    txt(d, 580, 210, '室', 22, INK, True)
    # 六步：门外趋、中庭走、大路上奔
    txt(d, 80, 356, '門外　趨', 14, FADE)
    txt(d, 226, 356, '中庭　走', 14, FADE)
    txt(d, 470, 356, '大路　奔', 14, FADE)
    caption(d, 690, 110, '釋宮第五　以地定步', size=16)
    seal(d, 690, 290)

def sc_qi(d):
    """006 释器：三鼎并列，金分二等。"""
    # 鼐（绝大）
    box(d, 96, 196, 216, 300, w=2.2)
    ink(d, [(100, 196), (104, 170), (132, 170), (136, 196)], w=1.5)
    ink(d, [(176, 196), (180, 170), (208, 170), (212, 196)], w=1.5)
    ink(d, [(110, 300), (104, 326)], w=1.5)
    ink(d, [(156, 300), (156, 328)], w=1.5)
    ink(d, [(202, 300), (208, 326)], w=1.5)
    txt(d, 156, 252, '鼐', 30, INK, True)
    txt(d, 156, 344, '絕大', 14, FADE)
    # 鼒（圆弇上）
    ink(d, [(300, 236), (312, 208), (348, 198), (388, 208), (400, 236)], w=1.9)
    box(d, 300, 236, 400, 300, w=1.9)
    ink(d, [(324, 300), (320, 322)], w=1.3)
    ink(d, [(376, 300), (380, 322)], w=1.3)
    txt(d, 350, 268, '鼒', 26, INK, True)
    txt(d, 350, 344, '圓弇上', 14, FADE)
    # 釴（附耳外）
    box(d, 470, 206, 570, 300, w=1.9)
    box(d, 448, 208, 468, 240, w=1.4, col=ZHE)
    box(d, 572, 208, 592, 240, w=1.4, col=ZHE)
    ink(d, [(492, 300), (488, 324)], w=1.3)
    ink(d, [(548, 300), (552, 324)], w=1.3)
    txt(d, 520, 264, '釴', 26, INK, True)
    txt(d, 520, 344, '附耳外', 14, FADE)
    ink(d, [(96, 366), (560, 366)], w=0.9, col=FADE)
    txt(d, 100, 380, '金　璗／其美者鏐　　銀／其美者鐐', 11, FADE, anchor='lm')
    caption(d, 690, 96, '釋器第六　形質分名', size=16)
    seal(d, 690, 290)

def sc_yue(d):
    """007 释乐：五音两号，大小二鼓，独作四名。"""
    names = [('宮', '重'), ('商', '敏'), ('角', '經'), ('徵', '迭'), ('羽', '柳')]
    for i, (a, b) in enumerate(names):
        x = 70 + i * 96
        box(d, x, 92, x + 76, 148, w=1.6)
        txt(d, x + 38, 120, a, 22, INK, True)
        txt(d, x + 38, 172, b, 16, FADE)
        ink(d, [(x + 38, 148), (x + 38, 160)], w=0.9, col=FADE)
    txt(d, 70, 204, '正名定其位　別名記其用', 12, FADE, anchor='lm')
    # 大鼓 鼖
    ink(d, [(110, 300), (110, 252), (168, 236), (226, 252), (226, 300)], w=2.0)
    ink(d, [(110, 300), (226, 300)], w=2.0)
    txt(d, 168, 280, '鼖', 20, INK, True)
    txt(d, 168, 322, '大鼓', 13, FADE)
    # 小鼓 應
    ink(d, [(276, 300), (276, 268), (306, 258), (336, 268), (336, 300)], w=1.6)
    ink(d, [(276, 300), (336, 300)], w=1.6)
    txt(d, 306, 288, '應', 14, INK, True)
    txt(d, 306, 322, '小者', 13, FADE)
    ink(d, [(380, 366), (640, 366)], w=0.9, col=FADE)
    txt(d, 100, 380, '徒鼓瑟謂之步　徒吹謂之和　徒歌謂之謠　徒擊鼓謂之咢', 10, FADE, anchor='lm')
    caption(d, 690, 96, '釋樂第七　一音兩號', size=16)
    seal(d, 690, 290)

def sc_tian(d):
    """008 释天：一天弧，四时四色，中为玉烛。"""
    import math
    cx, cy, r = 380, 330, 300
    pts = []
    for i in range(41):
        a = math.pi + i * math.pi / 40
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    ink(d, pts, w=1.8, col=FADE)
    txt(d, 380, 150, '蒼', 30, INK, True)
    txt(d, 380, 186, '穹蒼・蒼天', 13, FADE)
    cells = [('青陽', '春', 96, 96), ('朱明', '夏', 540, 96),
             ('白藏', '秋', 96, 268), ('玄英', '冬', 540, 268)]
    for (nm, ss, x, y) in cells:
        box(d, x, y, x + 96, y + 52, w=1.4, col=FADE)
        txt(d, x + 48, y + 22, nm, 19, INK, True)
        txt(d, x + 48, y + 42, ss, 12, FADE)
    dot(d, 380, 262, 3.4)
    txt(d, 380, 284, '玉燭', 15, ZHE)
    txt(d, 380, 306, '四氣和', 11, FADE)
    caption(d, 690, 96, '釋天第八　四時以象', size=16)
    seal(d, 690, 290)

def sc_di(d):
    """009 释地：四水横界，州名散置。"""
    import math
    for y, nm in ((126, '河'), (188, '濟'), (250, '漢'), (312, '江')):
        pts = []
        for k in range(0, 141):
            x = 64 + k * 4
            pts.append((x, y + 3.2 * math.sin(k / 11.0)))
        ink(d, pts, w=1.5, col=FADE)
        txt(d, 640, y, nm, 13, FADE)
    txt(d, 300, 108, '冀', 20, INK, True)
    txt(d, 140, 108, '雝', 18, INK)
    txt(d, 470, 108, '幽', 16, INK)
    txt(d, 200, 170, '豫', 16, INK)
    txt(d, 400, 170, '兗', 16, INK)
    txt(d, 540, 170, '徐', 15, FADE)
    txt(d, 180, 232, '荊', 15, INK)
    txt(d, 360, 336, '楊', 15, INK)
    txt(d, 140, 356, '九名之中八以水界　燕齊以國為界　是變例', 11, FADE, anchor='lm')
    caption(d, 690, 96, '釋地第九　以水為界', size=16)
    seal(d, 690, 290)

def sc_qiu(d):
    """010 释丘：一成、再成、三成，绝高为京。"""
    ink(d, [(70, 330), (700, 330)], w=1.2, col=FADE)
    # 一成 敦丘
    ink(d, [(96, 330), (132, 264), (214, 264), (250, 330)], w=1.8)
    txt(d, 173, 298, '敦丘', 15, INK, True)
    txt(d, 173, 350, '一成', 12, FADE)
    # 再成 融丘（锐上）
    ink(d, [(280, 330), (306, 292), (430, 292), (456, 330)], w=1.8)
    ink(d, [(352, 292), (370, 252), (392, 292)], w=1.8)
    txt(d, 380, 316, '融丘', 13, INK, True)
    txt(d, 388, 350, '再成　銳上', 12, FADE)
    # 三成 昆仑丘
    ink(d, [(486, 330), (506, 294), (536, 294), (536, 264), (562, 264), (562, 234),
            (576, 234), (576, 208), (590, 208), (590, 234), (604, 234), (604, 264),
            (630, 264), (630, 294), (660, 294), (680, 330)], w=1.8)
    txt(d, 584, 302, '崑崙丘', 12, INK, True)
    txt(d, 584, 350, '三成', 12, FADE)
    ink(d, [(92, 366), (660, 366)], w=0.9, col=FADE)
    txt(d, 100, 380, '絕高為京　非人為之丘　　天下名丘五　三在河南其二在河北', 10, FADE, anchor='lm')
    caption(d, 690, 96, '釋丘第十　以形為名', size=15)
    seal(d, 690, 290)

def sc_shan(d):
    """011 释山：五山各形，二戴相对。"""
    # 崧：大而高
    ink(d, [(86, 286), (122, 196), (150, 236), (176, 182), (214, 286)], w=1.9)
    txt(d, 150, 306, '崧　大而高', 13, FADE)
    # 岑：小而高
    ink(d, [(244, 286), (270, 206), (296, 286)], w=1.7)
    txt(d, 270, 306, '岑　小而高', 13, FADE)
    # 峤：锐而高
    ink(d, [(322, 286), (348, 158), (374, 286)], w=1.7)
    txt(d, 348, 306, '嶠　銳而高', 13, FADE)
    # 岿：小而众
    for x0, x1, top in ((404, 440, 238), (448, 486, 216), (492, 530, 242)):
        ink(d, [(x0, 286), ((x0 + x1) // 2, top), (x1, 286)], w=1.5)
    txt(d, 462, 306, '巋　小而眾', 13, FADE)
    # 石戴土 / 土戴石
    ink(d, [(86, 372), (98, 344), (122, 344), (134, 372)], w=1.5)
    ink(d, [(92, 344), (110, 322), (128, 344)], w=1.4, col=FADE)
    txt(d, 110, 388, '石戴土　崔嵬', 11, FADE)
    ink(d, [(176, 372), (188, 344), (212, 344), (224, 372)], w=1.5)
    ink(d, [(174, 344), (186, 330), (214, 330), (226, 344)], w=1.4, col=FADE)
    txt(d, 200, 388, '土戴石　砠', 11, FADE)
    txt(d, 400, 344, '山東曰朝陽　山西曰夕陽', 11, FADE)
    caption(d, 690, 96, '釋山第十一　形與相', size=16)
    seal(d, 690, 290)

def sc_shui(d):
    """012 释水：五级递注，四洲递小。"""
    import math
    pts = [(72, 96), (140, 108), (196, 108), (236, 150), (300, 150), (340, 200),
           (420, 200), (470, 246), (560, 246)]
    ink(d, pts, w=2.0)
    for (x, y, nm) in ((106, 88, '溪'), (168, 96, '谷'), (280, 140, '溝'),
                       (400, 190, '澮'), (515, 236, '瀆')):
        txt(d, x, y, nm, 15, INK, True)
    for (x, y) in ((140, 112), (300, 152), (420, 202), (470, 244)):
        dot(d, x, y + 6, 2.4)
    for (x, y, r, nm) in ((80, 300, 26, '洲'), (150, 300, 17, '渚'),
                          (206, 300, 11, '沚'), (250, 300, 6, '坻')):
        d.ellipse([(x - r) * SS, (y - r * 0.55) * SS, (x + r) * SS, (y + r * 0.55) * SS],
                  outline=FADE, width=max(1, int(1.6 * SS)))
        txt(d, x, y + r * 0.55 + 16, nm, 12, FADE)
    txt(d, 320, 300, '水中可居者曰洲　小洲曰渚　小渚曰沚　小沚曰坻', 11, FADE, anchor='lm')
    caption(d, 690, 96, '釋水第十二　以次為名', size=16)
    seal(d, 690, 290)

def sc_cao(d):
    """013 释草：一荷九名。"""
    ink(d, [(60, 316), (560, 316)], w=1.2, col=FADE)
    # 藕
    d.ellipse([300 * SS, 322 * SS, 452 * SS, 366 * SS], outline=INK, width=int(1.8 * SS))
    txt(d, 376, 346, '藕', 18, INK, True)
    # 本 蔤（根茎上接）
    ink(d, [(376, 322), (376, 300)], w=1.8)
    txt(d, 400, 306, '蔤', 14, FADE)
    # 茎 茄
    ink(d, [(376, 300), (376, 148)], w=2.6)
    txt(d, 394, 210, '茄', 16, FADE)
    # 叶 蕸
    d.ellipse([236 * SS, 176 * SS, 356 * SS, 214 * SS], outline=INK, width=int(1.6 * SS))
    ink(d, [(376, 216), (350, 200)], w=1.2, col=FADE)
    txt(d, 296, 168, '蕸', 16, INK, True)
    # 华 菡萏
    ink(d, [(376, 148), (356, 118), (376, 92), (396, 118), (376, 148)], w=1.6)
    txt(d, 300, 112, '菡萏', 13, INK, True)
    # 实 莲
    d.ellipse([432 * SS, 116 * SS, 484 * SS, 140 * SS], outline=INK, width=int(1.4 * SS))
    txt(d, 458, 108, '蓮', 13, INK, True)
    # 的 / 薏
    dot(d, 458, 128, 2.2, INK)
    txt(d, 500, 132, '的・中薏', 11, FADE, anchor='lm')
    ink(d, [(484, 128), (496, 128)], w=0.9, col=FADE)
    txt(d, 500, 96, '荷　芙蕖', 15, INK, True, anchor='lm')
    caption(d, 690, 96, '釋草第十三　一身九名', size=16)
    seal(d, 690, 290)

def sc_mu(d):
    """014 释木：枞桧相错，三死态。"""
    # 枞：松叶柏身（针簇）
    ink(d, [(110, 288), (110, 150)], w=2.2)
    for i in range(9):
        y = 150 + i * 14
        ink(d, [(110, y), (78 + (i % 2) * 6, y - 16)], w=1.1, col=FADE)
        ink(d, [(110, y), (142 - (i % 2) * 6, y - 16)], w=1.1, col=FADE)
    txt(d, 110, 308, '樅　松葉柏身', 12, FADE)
    # 桧：柏叶松身（层片）
    ink(d, [(272, 288), (272, 168)], w=2.0)
    for y in (150, 176, 202):
        ink(d, [(230, y), (248, y + 8), (272, y + 12), (296, y + 8), (314, y)], w=1.2, col=FADE)
    txt(d, 272, 308, '檜　柏葉松身', 12, FADE)
    txt(d, 194, 210, '相錯而生名', 11, FADE)
    # 三死态
    ink(d, [(400, 288), (400, 226)], w=1.5)
    ink(d, [(400, 226), (388, 210), (412, 210)], w=1.0, col=FADE)
    txt(d, 400, 308, '椔　立死', 11, FADE)
    ink(d, [(452, 288), (492, 288), (516, 264)], w=1.5)
    txt(d, 470, 308, '柛　自斃', 11, FADE)
    ink(d, [(540, 288), (540, 236)], w=1.2, col=FADE)
    ink(d, [(566, 288), (566, 214)], w=1.8)
    txt(d, 546, 308, '翳　蔽者', 11, FADE)
    caption(d, 690, 96, '釋木第十四　葉身相錯', size=15)
    seal(d, 690, 290)

def sc_chong(d):
    """015 释虫：一叶四据，虫豸分界。"""
    # 叶
    ink(d, [(120, 250), (300, 196), (480, 250), (300, 306), (120, 250)], w=1.8)
    ink(d, [(300, 196), (300, 306)], w=1.0, col=FADE)
    ink(d, [(120, 250), (480, 250)], w=0.9, col=FADE)
    txt(d, 300, 176, '螟　食葉', 13, INK, True)
    txt(d, 300, 326, '蟊　食根', 13, INK, True)
    txt(d, 148, 244, '賊', 15, INK, True)
    txt(d, 452, 244, '蟓', 15, INK, True)
    dot(d, 300, 210, 2.6)
    txt(d, 88, 244, '食節', 10, FADE)
    txt(d, 500, 244, '食心', 10, FADE)
    # 虫 / 豸
    d.ellipse([108 * SS, 344 * SS, 142 * SS, 356 * SS], outline=INK, width=int(1.4 * SS))
    for k in range(4):
        ink(d, [(112 + k * 9, 352), (108 + k * 9, 366)], w=1.0, col=FADE)
    txt(d, 96, 392, '有足謂之蟲', 10, FADE, anchor='lm')
    ink(d, [(300, 360), (350, 360)], w=1.4, col=FADE)
    txt(d, 300, 392, '無足謂之豸', 10, FADE, anchor='lm')
    caption(d, 690, 96, '釋蟲第十五　據處立名', size=15)
    seal(d, 690, 290)

def sc_yu(d):
    """016 释鱼：一尾鱼，枕丁尾丙；四名递转。"""
    # 鱼身
    ink(d, [(120, 150), (200, 116), (300, 116), (380, 150), (420, 176)], w=0.001, col=PAPER)
    d.ellipse([120 * SS, 116 * SS, 400 * SS, 186 * SS], outline=INK, width=int(1.8 * SS))
    ink(d, [(400, 138), (452, 116), (452, 186), (400, 166)], w=1.8)
    dot(d, 162, 142, 3.2, INK)
    txt(d, 156, 108, '丁　枕', 13, FADE)
    ink(d, [(456, 150), (472, 150)], w=0.9, col=FADE)
    txt(d, 478, 154, '丙　尾', 13, FADE, anchor='lm')
    # 四名链
    chain = [('蠑螈', 96), ('蜥蜴', 226), ('蝘蜓', 356), ('守宮', 486)]
    for (nm, x) in chain:
        box(d, x, 268, x + 104, 312, w=1.3, col=FADE)
        txt(d, x + 52, 291, nm, 15, INK, True)
    for x in (200, 330, 460):
        ink(d, [(x, 290), (x + 26, 290)], w=1.0, col=FADE)
    txt(d, 96, 340, '四名一鏈　節節相轉　尾落守宮', 11, FADE)
    caption(d, 690, 96, '釋魚第十六　身有位', size=16)
    seal(d, 690, 290)

def sc_niao(d):
    """017 释鸟：二足而羽/四足而毛，一道界。"""
    # 禽（左）
    d.ellipse([110 * SS, 132 * SS, 250 * SS, 208 * SS], outline=INK, width=int(1.8 * SS))
    ink(d, [(110, 170), (66, 190), (60, 214), (104, 196)], w=1.6)
    d.ellipse([238 * SS, 126 * SS, 274 * SS, 156 * SS], outline=INK, width=int(1.5 * SS))
    dot(d, 258, 140, 2.4, INK)
    ink(d, [(196, 206), (196, 248), (180, 262)], w=1.4)
    ink(d, [(210, 206), (214, 248), (232, 262)], w=1.4)
    txt(d, 176, 100, '二足而羽', 14, INK, True, anchor='mm')
    # 界
    ink(d, [(370, 84), (370, 300)], w=1.6, col=ZHE)
    txt(d, 370, 72, '界', 16, ZHE, True)
    # 兽（右）
    ink(d, [(414, 196), (446, 168), (500, 158), (556, 166), (596, 188), (602, 214)], w=1.8)
    ink(d, [(414, 196), (404, 174), (418, 164)], w=1.5)
    ink(d, [(602, 214), (566, 202), (500, 196), (446, 196), (414, 196)], w=1.3, col=FADE)
    for x in (448, 502, 556, 594):
        ink(d, [(x, 199), (x + 3, 258)], w=1.4)
    txt(d, 528, 100, '四足而毛', 14, INK, True, anchor='mm')
    txt(d, 64, 300, '右掩左為雄　左掩右為雌', 11, FADE)
    txt(d, 440, 300, '足有蹼者水禽　掌能縮者林禽', 11, FADE)
    caption(d, 690, 96, '釋鳥第十七　禽獸之界', size=15)
    seal(d, 690, 290)

def sc_shou(d):
    """018 释兽：一狼四名。"""
    ink(d, [(124, 184), (140, 156), (158, 142), (196, 150), (250, 144), (318, 162), (344, 148), (360, 130)], w=2.0)
    ink(d, [(124, 184), (136, 194), (168, 192), (250, 192), (318, 186), (344, 176)], w=1.2, col=FADE)
    for x in (168, 200, 292, 320):
        ink(d, [(x, 190), (x + 1, 256)], w=1.5)
    dot(d, 146, 162, 2.4, INK)
    box(d, 118, 96, 236, 126, w=1.2, col=FADE)
    txt(d, 176, 113, '牡　貛', 12, INK, True, anchor='mm')
    box(d, 372, 100, 492, 130, w=1.2, col=FADE)
    txt(d, 432, 117, '牝　狼', 12, INK, True, anchor='mm')
    box(d, 160, 282, 282, 312, w=1.2, col=FADE)
    txt(d, 220, 299, '子　獥', 12, INK, True, anchor='mm')
    box(d, 380, 232, 502, 262, w=1.2, col=FADE)
    txt(d, 440, 249, '有力　迅', 12, INK, True, anchor='mm')
    txt(d, 96, 356, '一獸四名　各據一端：性・齡・力', 11, FADE)
    caption(d, 690, 96, '釋獸第十八　一獸四名', size=15)
    seal(d, 690, 290)

def sc_chu(d):
    """019 释畜：生数为名，角有俯仰。"""
    groups = [('豵', 3, 110, '生三'), ('師', 2, 240, '生二'), ('特', 1, 370, '生一')]
    for (nm, k, x, note) in groups:
        for i in range(k):
            dot(d, x + i * 22, 200, 7, INK)
            ink(d, [(x + i * 22 - 8, 200), (x + i * 22 - 9, 222)], w=1.0, col=FADE)
            ink(d, [(x + i * 22 + 8, 200), (x + i * 22 + 9, 222)], w=1.0, col=FADE)
        txt(d, x + (k - 1) * 11, 176, nm, 16, INK, True, anchor='mm')
        txt(d, x + (k - 1) * 11, 244, note, 11, FADE, anchor='mm')
    # 牛角一俯一仰
    ink(d, [(520, 260), (556, 226), (596, 232)], w=1.6)
    ink(d, [(520, 260), (556, 244), (596, 276)], w=1.6)
    txt(d, 558, 296, '觭　角一俯一仰', 11, FADE, anchor='mm')
    txt(d, 96, 300, '黑唇曰犉　黑喙曰驪', 11, FADE)
    caption(d, 690, 96, '釋畜第十九　以數以角', size=15)
    seal(d, 690, 290)

def sc_tian_sm(d):
    """释名001 释天：一天弧、星散月阙日实，中怀显字，左右两读。"""
    import math
    cx, cy, r = 380, 330, 300
    pts = []
    for i in range(41):
        a = math.pi + i * math.pi / 40
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    ink(d, pts, w=1.8, col=FADE)
    # 星散：弧内七点
    for (x, y) in ((222, 92), (300, 150), (468, 128), (556, 156), (620, 112), (652, 196), (330, 108)):
        dot(d, x, y, 2.2)
    txt(d, 636, 232, '星散', 11, FADE)
    # 月阙：圆而缺，右下留口
    ring = []
    for i in range(32):
        a = math.radians(-50 + i * 10)   # -50 -> 260，缺口在右下
        ring.append((252 + 18 * math.cos(a), 114 + 18 * math.sin(a)))
    ink(d, ring, w=1.5, col=FADE)
    txt(d, 252, 152, '月闕', 11, FADE)
    # 日实 + 显
    ring = []
    for i in range(37):
        a = i * 2 * math.pi / 36
        ring.append((380 + 48 * math.cos(a), 186 + 48 * math.sin(a)))
    ink(d, ring, w=1.7)
    txt(d, 380, 194, '显', 34, INK, True)
    txt(d, 380, 254, '日在實　光明盛實', 12, FADE)
    txt(d, 380, 274, '天，顯也　在上高顯', 13, ZHE)
    # 两读
    box(d, 96, 292, 296, 350, w=1.3, col=FADE)
    txt(d, 196, 310, '豫司兖冀　舌腹', 12, FADE)
    txt(d, 196, 334, '顯　也', 15, INK, True)
    box(d, 464, 292, 664, 350, w=1.3, col=FADE)
    txt(d, 564, 310, '青徐　舌頭', 12, FADE)
    txt(d, 564, 334, '坦　也', 15, INK, True)
    txt(d, 380, 372, '日實　月闕　星散　宿宿　歲越', 12, FADE)
    caption(d, 690, 96, '釋天第一　聲以顯之', size=16)
    seal(d, 690, 286)

def sc_di_sm(d):
    """释名002 释地：地平线压底，五色土带并陈，中为器底。"""
    ink(d, [(60, 240), (700, 240)], w=1.9)
    # 器形
    box(d, 332, 108, 428, 198, w=1.6)
    ink(d, [(340, 198), (340, 206)], w=1.1, col=FADE)
    ink(d, [(420, 198), (420, 206)], w=1.1, col=FADE)
    txt(d, 380, 168, '底', 30, INK, True)
    txt(d, 380, 224, '地，底也　其體底載萬物', 13, ZHE)
    # 五层土带 248-388，每带 28
    bands = [('土青曰黎', 'dot'), ('土黃細密曰埴', 'v'), ('土赤曰鼠肝', 'dotz'),
             ('土白曰漂', 'sp'), ('土黑曰盧', 'h')]
    y = 248
    for (nm, kind) in bands:
        if kind == 'dot':
            for x in range(70, 488, 9):
                for yy in range(y + 6, y + 26, 9): dot(d, x, yy, 1.0, FADE)
            ink(d, [(60, y), (488, y)], w=0.8, col=FADE)
        elif kind == 'v':
            for x in range(70, 488, 7):
                ink(d, [(x, y + 4), (x, y + 24)], w=0.7, col=FADE, jit=0.3)
            ink(d, [(60, y), (488, y)], w=0.8, col=FADE)
        elif kind == 'dotz':
            for x in range(70, 488, 9):
                for yy in range(y + 6, y + 26, 9): dot(d, x, yy, 1.2, ZHE)
            ink(d, [(60, y), (488, y)], w=0.8, col=FADE)
        elif kind == 'sp':
            for x in range(90, 488, 26): dot(d, x, y + 14, 1.0, FADE)
            ink(d, [(60, y), (488, y)], w=0.8, col=FADE)
        else:
            for yy in range(y + 5, y + 27, 5):
                ink(d, [(64, yy), (484, yy)], w=0.7, col=FADE, jit=0.4)
            ink(d, [(60, y), (488, y)], w=0.8, col=FADE)
        txt(d, 502, y + 15, nm, 11, FADE, anchor='lm')
        y += 28
    ink(d, [(60, 388), (488, 388)], w=1.6)
    caption(d, 690, 84, '釋地第二　以底承物', size=16)
    seal(d, 690, 300)

def sc_shan_sm(d):
    """释名003 释山：三峰一脊，峰头肿起为冢，腰间水脱为垺，山足为麓。"""
    import math
    ridge = [(56, 258), (130, 246), (200, 214), (250, 168), (300, 126), (340, 106),
             (380, 100), (420, 118), (462, 152), (510, 196), (566, 236), (640, 254), (704, 260)]
    ink(d, ridge, w=2.0)
    # 峰头肿胀一点
    dot(d, 380, 96, 3.2)
    txt(d, 380, 76, '冢　腫也　言腫起也', 11, FADE)
    # 山腰水：自右坡脱而下
    wp = []
    for k in range(26):
        y = 168 + k * 5.2
        x = 486 + 7 * math.sin(k / 2.4)
        wp.append((x, y))
    ink(d, wp, w=1.4, col=FADE)
    txt(d, 528, 214, '垺　脫也', 11, FADE)
    # 山足
    ink(d, [(56, 300), (704, 300)], w=1.2, col=FADE)
    txt(d, 604, 286, '麓　陸也', 11, FADE)
    # 山腹：产
    txt(d, 300, 200, '产', 30, INK, True)
    txt(d, 300, 236, '山，產也　產生萬物', 12, ZHE)
    # 阜、陵于左坡
    txt(d, 118, 266, '阜　厚也', 10, FADE)
    txt(d, 214, 288, '陵　隆也', 10, FADE)
    caption(d, 690, 84, '釋山第三　以產為聲', size=16)
    seal(d, 690, 326)

def sc_shui_sm(d):
    """释名004 释水：平流一线为准，上洲下波，右角晦海。"""
    import math
    ink(d, [(60, 200), (700, 200)], w=1.9)
    # 小洲：扁拱
    for (x, y, nm) in ((150, 168, '洲　聚也'), (262, 174, '渚　遮也')):
        arc = []
        for k in range(15):
            t = -1 + k / 7.0
            arc.append((x + 42 * t, y + 8 - 8 * (1 - t * t)))
        ink(d, arc, w=1.4, col=FADE)
        ink(d, [(x - 42, y + 8), (x + 42, y + 8)], w=1.0, col=FADE)
        txt(d, x, y - 26, nm, 10, FADE)
    # 准
    box(d, 306, 84, 414, 168, w=1.7)
    txt(d, 360, 134, '准', 30, INK, True)
    txt(d, 360, 176, '水，準也　準，平也', 11, ZHE)
    txt(d, 360, 66, '天下莫平於水　匠人建國必水地', 11, FADE)
    # 波：澜 长波
    p1 = []
    for k in range(0, 160):
        p1.append((62 + k * 4, 234 + 4.0 * math.sin(k / 9.0)))
    ink(d, p1, w=1.1, col=FADE)
    txt(d, 604, 220, '瀾　連也', 10, FADE)
    # 沦 短波
    p2 = []
    for k in range(0, 80):
        p2.append((62 + k * 8, 272 + 3.4 * math.sin(k / 3.2)))
    ink(d, p2, w=1.0, col=FADE)
    txt(d, 604, 260, '淪　倫也', 10, FADE)
    # 泾 直波
    for k in range(8):
        y0 = 302 + k * 4
        ink(d, [(180, y0), (400, y0 - 10)], w=0.9, col=FADE, jit=0.3)
    txt(d, 440, 330, '涇　俓也', 10, FADE)
    # 海：晦色点阵
    for x in range(600, 668, 6):
        for y in range(104, 148, 6):
            dot(d, x, y, 1.3, FADE)
    box(d, 598, 102, 670, 150, w=0.8, col=FADE)
    txt(d, 634, 166, '海　晦也', 10, FADE)
    caption(d, 690, 84, '釋水第四　以準為聲', size=16)
    seal(d, 690, 360)

def sc_qiu_sm(d):
    """释名005 释丘：三丘层叠，阶数可数（一成／再成／三成）。"""
    import math
    def hill(cx, y0, half, levels):
        h, inset = 24, 16
        ink(d, [(cx - half, y0), (cx + half, y0)], w=1.0, col=FADE)
        for i in range(levels):
            yl = y0 - i * h
            hl = half - i * 14
            ink(d, [(cx - hl, yl), (cx - hl + inset, yl - h),
                    (cx + hl - inset, yl - h), (cx + hl, yl)], w=1.7)
    hill(140, 250, 50, 1)
    hill(310, 250, 66, 2)
    hill(500, 250, 82, 3)
    ink(d, [(60, 250), (700, 250)], w=0.9, col=FADE)
    txt(d, 140, 272, '一成為頓丘', 10, FADE)
    txt(d, 310, 272, '再成為陶丘', 10, FADE)
    txt(d, 500, 272, '三成為昆侖丘', 10, FADE)
    txt(d, 380, 310, '道出其右曰畫丘　道出其前曰載丘　道出其後曰昌丘', 10, FADE)
    txt(d, 380, 332, '水出其前曰址丘　水出其後曰阻丘　水出其右曰沚丘　水出其左曰營丘', 10, FADE)
    txt(d, 380, 356, '當途曰梧丘　澤中曰都丘', 10, FADE)
    caption(d, 690, 84, '釋丘第五　以成為名', size=16)
    seal(d, 690, 360)

def sc_dao_sm(d):
    """释名006 释道：一主道贯中，八岔头标数，路面留迹。"""
    import math
    ink(d, [(70, 236), (690, 236)], w=1.6)
    ink(d, [(70, 252), (690, 252)], w=1.0, col=FADE)
    for x in range(110, 660, 46):
        dot(d, x, 244, 1.8)
    # 八岔头
    labels = ['二', '三', '四', '五', '六', '七', '八', '九']
    for k in range(8):
        x = 130 + k * 68
        ink(d, [(x - 13, 212), (x, 236)], w=1.2, col=FADE)
        ink(d, [(x + 13, 212), (x, 236)], w=1.2, col=FADE)
        txt(d, x, 200, labels[k], 10, FADE)
    txt(d, 82, 210, '一', 10, FADE)
    # 蹈
    box(d, 330, 108, 430, 180, w=1.5)
    txt(d, 380, 152, '蹈', 30, INK, True)
    txt(d, 380, 94, '道，蹈也　路，露也', 12, ZHE)
    txt(d, 380, 300, '一達道路　二達岐旁　三達劇旁　四達衢', 10, FADE)
    txt(d, 380, 322, '五達康　六達莊　七達劇驂　八達崇期　九達逵', 10, FADE)
    txt(d, 380, 350, '人所踐蹈而露見也', 12, ZHE)
    # 蹊、径
    ink(d, [(120, 320), (196, 300)], w=1.0, col=FADE)
    txt(d, 118, 340, '蹊　系也', 10, FADE)
    ink(d, [(566, 300), (642, 320)], w=1.0, col=FADE)
    txt(d, 588, 340, '徑　經也', 10, FADE)
    caption(d, 690, 84, '釋道第六　以蹈為聲', size=16)
    seal(d, 690, 360)

def sc_zhou_sm(d):
    """释名007 释州国：九州环列，豫居中，冀近中。"""
    import math
    cx, cy, R = 380, 172, 122
    states = [('幽', -58, R), ('并', -84, R), ('凉', -118, R), ('雍', -152, R),
              ('益', -208, R), ('荆', -238, R), ('扬', -270, R), ('徐', -320, R),
              ('青', -350, R), ('兖', -22, R), ('冀', -76, 84)]
    for (nm, deg, r) in states:
        x = cx + r * math.cos(math.radians(deg))
        y = cy + r * math.sin(math.radians(deg)) * 0.80
        txt(d, x, y, nm, 17 if nm != '冀' else 15, INK, nm in ('冀',))
        dot(d, x, y + 14, 1.6)
    box(d, 338, 146, 422, 204, w=1.6)
    txt(d, 380, 168, '豫', 22, INK, True)
    txt(d, 380, 192, '九州之中', 10, FADE)
    txt(d, 380, 314, '州，注也　郡國所注仰也', 12, ZHE)
    txt(d, 380, 340, '冀：亂則冀治　弱則冀強　荒則冀豐', 11, FADE)
    txt(d, 380, 364, '南海：欲同四海名，故言南海', 10, FADE)
    caption(d, 690, 84, '釋州國第七　以注以向', size=16)
    seal(d, 690, 360)

def sc_xing_sm(d):
    """释名008 释形体：一身中轴八节，示「体，第也」。"""
    import math
    x = 380
    ink(d, [(x, 116), (x, 356)], w=1.4, col=FADE)
    segs = [('頭', '獨也', 128), ('項', '確也', 164), ('胸', '啌也', 200),
            ('腹', '富也', 236), ('臂', '裨也', 272), ('股', '固也', 300),
            ('膝', '伸也', 328), ('踵', '鍾聚也', 356)]
    for i, (nm, tr, y) in enumerate(segs):
        dot(d, x, y, 2.6)
        side = -1 if i % 2 == 0 else 1
        txt(d, x + side * 54, y - 6, nm, 15, INK, True)
        txt(d, x + side * 54, y + 14, tr, 10, FADE)
    # 轴顶
    box(d, 348, 78, 412, 108, w=1.4)
    txt(d, 380, 99, '第', 18, INK, True)
    txt(d, 380, 62, '體，第也　骨肉毛血表裏大小相次第也', 11, ZHE)
    caption(d, 690, 84, '釋形體第八　以第為序', size=16)
    seal(d, 690, 300)

def foot(d, x, y, s=1.0):
    """足迹印痕：淡赭实印，赭点三趾，掌底触地。"""
    p = lambda a, b: (int(a * SS), int(b * SS))
    d.ellipse([p(x - 6.6 * s, y - 10 * s), p(x + 6.6 * s, y + 10 * s)],
              fill=(224, 210, 186), outline=(176, 122, 88), width=max(1, int(0.9 * SS)))
    for dx, dy, r in [(-5.6, -19.0, 2.5), (-1.2, -21.4, 2.7), (3.2, -19.6, 2.5)]:
        d.ellipse([p(x + dx - r, y + dy - r), p(x + dx + r, y + dy + r)], fill=(176, 122, 88))

def sc_zi_sm(d):
    """释名009 释姿容：地平一线，五足印渐密，示速度即情境。"""
    txt(d, 380, 58, '姿，資也　容，用也　合事宜之用也', 11, ZHE)
    steps = [('行', '抗足而前', 110), ('步', '如有所伺捕', 235),
             ('趨', '赴所至', 335), ('走', '促有所奏', 425), ('奔', '有急變', 505)]
    for nm, tr, x in steps:
        txt(d, x, 132, nm, 17, INK, True)
        txt(d, x, 156, tr, 9.5, FADE)
        foot(d, x, 216, 1.75)
    ink(d, [(62, 234), (620, 234)], w=1.2, col=FADE)
    txt(d, 380, 296, '五等之行，不量其疾徐，而問其何事', 11, FADE)
    caption(d, 690, 88, '釋姿容第九　以用立名', size=16)
    seal(d, 690, 300)

def sc_zhangyou_sm(d):
    """释名010 释长幼：一竖轴自生至老，左岁数右名训。"""
    txt(d, 380, 44, '人始生曰嬰兒　老而不死曰仙', 11, ZHE)
    nodes = [(0, '嬰', '抱之嬰前'), (3, '孺', '濡弱也'), (7, '悼', '隱逃其情'),
             (8, '齔', '毀洗更生'), (15, '童', '未巾冠'), (20, '弱', '柔弱也'),
             (30, '壯', '丁壯也'), (40, '強', '堅強也'), (50, '艾', '斷割不疑'),
             (60, '耆', '指事使人'), (70, '耄', '髮白耄耄'), (80, '耋', '皮黑如鐵'),
             (90, '鮐背', '背有鮐文'), (100, '期頤', '孝子盡養')]
    y0, y1 = 76, 352
    dy = (y1 - y0) / (len(nodes) - 1)
    ink(d, [(306, y0 - 6), (306, y1 + 6)], w=1.2, col=FADE)
    for i, (age, nm, tr) in enumerate(nodes):
        y = y0 + dy * i
        dot(d, 306, y, 2.2)
        txt(d, 292, y, str(age), 11, FADE, False, 'rm')
        txt(d, 324, y, nm, 14, INK, True, 'lm')
        txt(d, 380, y, tr, 9.5, FADE, False, 'lm')
    txt(d, 380, 380, '一生之名，皆以身體一處之變而立', 10.5, FADE)
    caption(d, 690, 80, '釋長幼第十　以變立名', size=15)
    seal(d, 690, 300)

def sc_qinshu_sm(d):
    """释名011 释亲属：一线九世，玄孙来孙之间断为无服。"""
    txt(d, 380, 52, '親，襯也　屬，續也　恩相連續也', 11, ZHE)
    nodes = [('己', '本也'), ('子', '孳也'), ('孫', '遜也'), ('曾孫', '義如曾祖'),
             ('玄孫', '上懸最下'), ('來孫', '呼之乃來'), ('昆孫', '以禮貫連'),
             ('仍孫', '禮仍有之'), ('雲孫', '遠如浮雲')]
    x0, dx = 100, 65
    ink(d, [(78, 160), (642, 160)], w=1.2, col=FADE)
    for i, (nm, tr) in enumerate(nodes):
        x = x0 + dx * i
        dot(d, x, 160, 2.2)
        txt(d, x, 122, nm, 16, INK, True)
        txt(d, x, 142, tr, 9, FADE)
    xb = x0 + dx * 4.5
    ink(d, [(xb, 170), (xb, 236)], w=0.8, col=ZHE)
    txt(d, xb - 8, 218, '五服止於玄孫', 10, FADE, False, 'rm')
    txt(d, xb + 8, 218, '無服之外', 10, ZHE, False, 'lm')
    txt(d, 380, 286, '皆為早娶晚死壽考者言也', 11, FADE)
    caption(d, 690, 80, '釋親屬第十一　以續立名', size=15)
    seal(d, 690, 300)

def sc_yanyu_sm(d):
    """释名012 释言语：八德八方格，抽象皆以一个动词为骨。"""
    txt(d, 380, 52, '道，導也　德，得也　仁，忍也　義，宜也', 11, ZHE)
    cells = [('道', '通導萬物', 156, 86), ('德', '得事宜也', 424, 86),
             ('仁', '好生惡殺', 156, 152), ('義', '裁制合宜', 424, 152),
             ('禮', '得事體也', 156, 218), ('智', '無所不知', 424, 218),
             ('信', '言相申束', 156, 284), ('孝', '愛好父母', 424, 284)]
    for nm, tr, x, y in cells:
        box(d, x, y, x + 150, y + 54, w=1.4)
        txt(d, x + 24, y + 27, nm, 20, INK, True)
        txt(d, x + 58, y + 29, tr, 10, FADE, False, 'lm')
    txt(d, 380, 368, '八德之訓，皆以一動為骨', 10.5, FADE)
    caption(d, 690, 84, '釋言語第十二　以行立名', size=15)
    seal(d, 690, 300)

def sc_yinshi_sm(d):
    """释名013 释饮食：一肉四法，切烤晒酿。"""
    txt(d, 380, 46, '膾，會也　炙，炙於火上　脯，搏也　鮓，葅也', 11, ZHE)
    steps = [('膾', '異切會合', 130), ('炙', '炙於火上', 270),
             ('脯', '乾燥相搏', 410), ('鮓', '鹽米釀之', 550)]
    ink(d, [(84, 224), (620, 224)], w=1.2, col=FADE)
    for nm, tr, x in steps:
        dot(d, x, 224, 2.4)
        txt(d, x, 178, nm, 18, INK, True)
        txt(d, x, 200, tr, 9.5, FADE)
    box(d, 90, 66, 660, 124, w=1.2, col=FADE)
    txt(d, 375, 100, '生肉入火：切之、炙之、搏之、釀之', 12, INK, True)
    txt(d, 380, 290, '一物四法，四法四名，名即其法', 11, FADE)
    caption(d, 690, 84, '釋飲食第十三　以工立名', size=15)
    seal(d, 690, 300)

def sc_caibo_sm(d):
    """释名014 释采帛：墨之五阶代五正色（墨分五色）。"""
    txt(d, 380, 56, '青，生也　赤，赫也　黃，晃也　白，啟也　黑，晦也', 11, ZHE)
    fills = [(124, 138, 130), (168, 96, 52), (212, 190, 142), (245, 238, 222), (52, 48, 44)]
    notes = [('青', '象物生時'), ('赤', '太陽之色'), ('黃', '日光晃晃'),
             ('白', '如冰啟時'), ('黑', '如晦冥時')]
    xs = [130, 250, 370, 490, 610]
    for x, f, (nm, tr) in zip(xs, fills, notes):
        d.rectangle([P(x - 29, 100), P(x + 29, 244)], fill=f, outline=INK, width=int(1.1 * SS))
        txt(d, x, 272, nm, 18, INK, True)
        txt(d, x, 294, tr, 9.5, FADE)
    txt(d, 380, 340, '五色皆取天時物象，不取諸染缸', 11, FADE)
    caption(d, 690, 84, '釋采帛第十四　以象立名', size=15)
    seal(d, 690, 300)

def sc_shoushi_sm(d):
    """释名015 释首饰：五冕垂珠递减，名在画、别在珠。"""
    txt(d, 380, 54, '冕，俛也　玄上纁下　前後垂珠　有文飾也', 11, ZHE)
    items = [('衮冕', '畫卷龍', 5), ('鷩冕', '畫山雞', 4), ('毳冕', '畫水草', 3),
             ('黻冕', '畫紩文', 2), ('玄冕', '無文', 1)]
    xs = [130, 250, 370, 490, 610]
    for (nm, tr, n), x in zip(items, xs):
        ink(d, [(x - 38, 130), (x + 38, 130)], w=1.8)
        ink(d, [(x - 38, 142), (x + 38, 142)], w=1.4)
        ink(d, [(x - 38, 130), (x - 38, 142)], w=1.2)
        ink(d, [(x + 38, 130), (x + 38, 142)], w=1.2)
        for side in (-1, 1):
            for i in range(n):
                dot(d, x + side * 34, 147 + i * 8, 1.8)
        txt(d, x, 114, nm, 15, INK, True)
        txt(d, x, 214, tr, 9.5, FADE)
    txt(d, 380, 282, '五冕之名皆從衣上之畫，其別則在前後垂珠轉減', 10.5, FADE)
    txt(d, 380, 318, '名在畫，別在珠', 14, INK, True)
    caption(d, 690, 84, '釋首飾第十五　以識立名', size=15)
    seal(d, 690, 300)

def sc_yifu_sm(d):
    """释名016 释衣服：上衣下裳，一依一障，礼贯至足。"""
    txt(d, 380, 46, '凡服，上曰衣，下曰裳', 12, ZHE)
    # 衣：上狭下广
    ink(d, [(300, 96), (460, 96), (492, 216), (268, 216), (300, 96)], w=1.6)
    ink(d, [(336, 96), (378, 118), (420, 96)], w=1.4)
    txt(d, 380, 150, '衣，依也', 13, INK, True)
    txt(d, 380, 174, '人所依以芘寒暑', 10, FADE)
    # 裳
    ink(d, [(286, 244), (474, 244), (496, 352), (264, 352), (286, 244)], w=1.6)
    txt(d, 380, 280, '裳，障也', 13, INK, True)
    txt(d, 380, 304, '所以自障蔽也', 10, FADE)
    txt(d, 380, 384, '履，禮也　飾足所以為禮也', 11.5, INK, True)
    caption(d, 690, 84, '釋衣服第十六　以禮立名', size=15)
    seal(d, 690, 300)

def sc_gongshi_sm(d):
    """释名017 释宫室：一室四隅各有其义，中央中溜。"""
    txt(d, 380, 46, '宮，穹也　室，實也', 12, ZHE)
    ink(d, [(252, 88), (508, 88), (508, 320), (252, 320), (252, 88)], w=1.7)
    corners = [('屋漏', '西北　喪禮撤薪', 300, 116), ('奧', '西南　不見戶明', 300, 278),
               ('宧', '東北　陽氣布養', 460, 116), ('窔', '東南　幽冥', 460, 278)]
    for nm, tr, x, y in corners:
        txt(d, x, y, nm, 15, INK, True)
        txt(d, x, y + 20, tr, 9, FADE)
    txt(d, 380, 200, '中溜', 13, INK, True)
    txt(d, 380, 220, '直室之中', 9, FADE)
    txt(d, 380, 358, '一室之內，四角皆有故事', 11, FADE)
    caption(d, 690, 84, '釋宮室第十七　以位立名', size=15)
    seal(d, 690, 300)

def sc_chuangzhang_sm(d):
    """释名018 释床帐：一床之界，同心三重。"""
    txt(d, 380, 44, '床，裝也　席，釋也', 12, ZHE)
    ink(d, [(292, 112), (468, 112), (468, 288), (292, 288), (292, 112)], w=1.0, col=FADE)
    ink(d, [(316, 136), (444, 136), (444, 264), (316, 264), (316, 136)], w=1.2)
    ink(d, [(340, 160), (420, 160), (420, 240), (340, 240), (340, 160)], w=2.0)
    txt(d, 380, 196, '床', 20, INK, True)
    txt(d, 380, 218, '裝也', 9, FADE)
    txt(d, 380, 152, '帳　張也', 10, INK)
    txt(d, 380, 254, '席·簟·褥　貼身', 10, INK)
    txt(d, 380, 104, '承塵·帟　張在人上', 9.5, FADE)
    txt(d, 380, 300, '帖　床前帷，帖帖而垂', 9.5, FADE)
    txt(d, 282, 150, '扆　在後所依倚', 10, INK, anchor='rm')
    txt(d, 282, 254, '屏風　可以障風', 10, INK, anchor='rm')
    txt(d, 478, 150, '帷　圍也，自障圍', 10, INK, anchor='lm')
    txt(d, 478, 254, '幕　在表之稱', 10, INK, anchor='lm')
    txt(d, 380, 356, '貼身者席，張者帳，圍者帷，障者屏風', 11, FADE)
    caption(d, 690, 78, '釋床帳第十八　以界立名', size=15)
    seal(d, 690, 296)

def sc_shuqi_sm(d):
    """释名019 释书契：一契中破，两半合而为信。"""
    txt(d, 380, 46, '筆，述也　紙，砥也', 12, ZHE)
    ink(d, [(196, 110), (378, 110), (378, 300), (196, 300), (196, 110)], w=1.4)
    ink(d, [(382, 110), (564, 110), (564, 300), (382, 300), (382, 110)], w=1.4)
    for y in range(118, 296, 9):
        dot(d, 380, y, 1.1, FADE)
    for ty in (152, 205, 258):
        ink(d, [(366, ty), (378, ty)], w=2.0)
        ink(d, [(382, ty), (394, ty)], w=2.0)
    txt(d, 288, 188, '券', 22, INK, True)
    txt(d, 288, 210, '相約束繾綣', 9.5, FADE)
    txt(d, 473, 188, '莂', 22, INK, True)
    txt(d, 473, 210, '大書中破別之', 9.5, FADE)
    txt(d, 288, 246, '執其左', 9, FADE)
    txt(d, 473, 246, '執其右', 9, FADE)
    txt(d, 380, 336, '契，刻也，刻識其數也', 11, INK)
    txt(d, 380, 360, '合則為信，分則各執其半', 10, FADE)
    caption(d, 690, 76, '釋書契第十九　以信立名', size=15)
    seal(d, 690, 292)

def sc_dianyi_sm(d):
    """释名020 释典艺：一经一纬，织而成文。"""
    txt(d, 380, 46, '經，俓也　緯，圍也', 12, ZHE)
    xs = [248 + i * 37 for i in range(8)]
    for x in xs:
        ink(d, [(x, 140), (x, 278)], w=1.3, col=FADE)
    for y in (140, 186, 232, 278):
        ink(d, [(236, y), (536, y)], w=2.2)
    ink(d, [(536, 140), (528, 186), (536, 232), (528, 278)], w=1.2, col=FADE)
    txt(d, 226, 176, '經', 13, INK, True, anchor='rm')
    txt(d, 226, 196, '俓路', 9, FADE, anchor='rm')
    txt(d, 546, 186, '緯', 13, INK, True, anchor='lm')
    txt(d, 546, 206, '圍繞', 9, FADE, anchor='lm')
    txt(d, 380, 328, '如俓路無所不通，可常用也', 11, INK)
    txt(d, 380, 356, '反覆圍繞，以成經也', 10, FADE)
    caption(d, 690, 76, '釋典藝第二十　以傳立名', size=15)
    seal(d, 690, 292)

def sc_yongqi_sm(d):
    """释名021 释用器：一板四序，斧釿鐁锯。"""
    txt(d, 380, 46, '斧，甫也　甫，始也', 12, ZHE)
    steps = [('斧', '甫・始　代木', 0), ('釿', '謹・滅跡', 1),
             ('鐁', '彌・平高下', 2), ('鋸', '倨・依倨句', 3)]
    for nm, tr, i in steps:
        x0 = 88 + i * 138
        ink(d, [(x0, 128), (x0 + 104, 128), (x0 + 104, 236), (x0, 236), (x0, 128)], w=1.2, col=FADE)
        ink(d, [(x0 + 14, 148), (x0 + 90, 148), (x0 + 90, 216), (x0 + 14, 216), (x0 + 14, 148)], w=1.4)
        if i == 0:
            for k in range(3):
                yy = 158 + k * 20
                pts = [(x0 + 18 + j * 5, yy + (3 if j % 2 else 0)) for j in range(16)]
                ink(d, pts, w=1.3)
        elif i == 1:
            for k in range(5):
                xx = x0 + 22 + k * 14
                ink(d, [(xx, 158), (xx + 8, 208)], w=1.0, col=FADE)
        elif i == 2:
            ink(d, [(x0 + 24, 182), (x0 + 80, 182)], w=1.0, col=FADE)
        else:
            for yy in range(152, 212, 8):
                dot(d, x0 + 64, yy, 1.0, FADE)
            ink(d, [(x0 + 18, 210), (x0 + 88, 154)], w=1.2, col=ZHE)
        txt(d, x0 + 52, 262, nm, 16, INK, True)
        txt(d, x0 + 52, 282, tr, 9.5, FADE)
        if i < 3:
            arrow = None
            ink(d, [(x0 + 110, 182), (x0 + 130, 182)], w=1.2)
            ink(d, [(x0 + 124, 177), (x0 + 130, 182), (x0 + 124, 187)], w=1.2)
    txt(d, 380, 330, '始用斧代木，已乃制之', 11, INK)
    txt(d, 380, 356, '末以鐁彌其上而平之，斧跡乃盡', 10, FADE)
    caption(d, 690, 76, '釋用器第二十一　以作立名', size=15)
    seal(d, 690, 292)

def sc_yueqi_sm(d):
    """释名022 释乐器：八音之目，一器一训，皆以声立名。"""
    txt(d, 380, 46, '鍾，空也　磬，罄也', 12, ZHE)
    items = [('金', '鍾', '空', '內空受氣多'), ('石', '磬', '罄', '聲罄罄然堅致'),
             ('土', '塤', '喧', '聲濁喧喧然'), ('革', '鼓', '郭', '張皮冒之，中空'),
             ('絲', '瑟', '瑟', '施弦張之，瑟瑟然'), ('木', '柷', '始', '柷柷然，作樂'),
             ('匏', '笙', '生', '象物貫地而生'), ('竹', '簫', '肅', '聲肅肅而清')]
    for i, (cai, nm, xun, miao) in enumerate(items):
        col = i % 4
        row = i // 4
        x0 = 64 + col * 148
        y0 = 100 + row * 118
        ink(d, [(x0, y0), (x0 + 128, y0), (x0 + 128, y0 + 98), (x0, y0 + 98), (x0, y0)], w=1.0, col=FADE)
        txt(d, x0 + 12, y0 + 16, cai, 9, ZHE, anchor='lm')
        txt(d, x0 + 30, y0 + 46, nm, 17, INK, True, anchor='lm')
        txt(d, x0 + 30, y0 + 48, '', 9, FADE)
        txt(d, x0 + 88, y0 + 46, xun, 13, ZHE, True, anchor='lm')
        txt(d, x0 + 14, y0 + 78, miao, 8.5, FADE, anchor='lm')
    txt(d, 380, 352, '八音之器，名皆其聲', 11, INK)
    txt(d, 380, 376, '空則受氣，受氣則聲大', 9.5, FADE)
    caption(d, 690, 76, '釋樂器第二十二　以聲立名', size=15)
    seal(d, 690, 292)

def sc_bing_sm(d):
    """释名023 释兵：弓之一身四名。"""
    txt(d, 380, 46, '弓，穹也　弩，怒也', 12, ZHE)
    pts = []
    for t in range(0, 101, 2):
        x = 196 + (368 * t) / 100.0
        y = 186 + 56.0 * (1 - ((t - 50) / 50.0) ** 2)
        pts.append((x, y))
    ink(d, pts, w=3.0)
    ink(d, [(196, 186), (564, 186)], w=1.0, col=FADE)
    for x0, y0, x1, y1 in [(170, 178, 194, 186), (300, 130, 298, 214),
                           (522, 236, 504, 202), (380, 286, 380, 242)]:
        ink(d, [(x0, y0), (x1, y1)], w=0.9, col=FADE)
    txt(d, 166, 172, '弭　以骨為之', 10, INK, anchor='rm')
    txt(d, 300, 122, '淵　言曲宛也', 10, INK, anchor='mm')
    txt(d, 380, 292, '弣　人所持撫', 10, INK, anchor='mm')
    txt(d, 528, 244, '簫　言簫梢也', 10, INK, anchor='lm')
    txt(d, 380, 340, '弓，穹也，張之穹窿然也', 11, INK)
    txt(d, 380, 364, '一身四名：簫・弭・弣・淵　弩機五名：臂・牙・郭・懸刀・機', 9.5, FADE)
    caption(d, 690, 76, '釋兵第二十三　以勢立名', size=15)
    seal(d, 690, 292)

def sc_che_sm(d):
    """释名024 释车：一车之要，轮舆辕盖轴。"""
    txt(d, 380, 44, '車，居也　車，舍也', 12, ZHE)
    cx, cy, r = 230, 262, 54
    ring = [(cx + r * math.cos(a / 12.0 * math.pi), cy + r * math.sin(a / 12.0 * math.pi))
            for a in range(0, 25)]
    ink(d, ring, w=2.4)
    for k in range(8):
        a = k * math.pi / 4
        ink(d, [(cx + 6 * math.cos(a), cy + 6 * math.sin(a)),
                (cx + (r - 3) * math.cos(a), cy + (r - 3) * math.sin(a))], w=1.0, col=FADE)
    dot(d, cx, cy, 2.4, INK)
    ink(d, [(286, 190), (424, 190), (424, 254), (286, 254), (286, 190)], w=1.8)
    ink(d, [(424, 236), (470, 248), (598, 266)], w=1.6)
    lid = [(300 + i * 11, 176 - 12 * math.sin(i / 10.0 * math.pi)) for i in range(11)]
    ink(d, lid, w=1.4)
    ink(d, [(355, 166), (355, 190)], w=1.0, col=FADE)
    ink(d, [(284, 262), (286, 250)], w=1.0, col=FADE)
    txt(d, 230, 330, '輪　綸也，彌綸周匝', 10, INK, anchor='mm')
    txt(d, 355, 274, '輿　舉也', 10, INK, anchor='mm')
    txt(d, 560, 292, '轅　援也，車之大援', 10, INK, anchor='mm')
    txt(d, 355, 136, '蓋　在上覆蓋人', 10, INK, anchor='mm')
    txt(d, 380, 356, '車，聲如居，言行所以居人也', 11, INK)
    txt(d, 380, 378, '軸，抽也　釭，空也　鐧，間也，使不相摩', 9.5, FADE)
    caption(d, 690, 76, '釋車第二十四　以制立名', size=15)
    seal(d, 690, 292)

def sc_chuan_sm(d):
    """释名025 释船：一船之动，椳帆柂橹。"""
    txt(d, 380, 44, '船，循也　舟，周流也', 12, ZHE)
    hull = [(192, 244), (250, 262)]
    for i in range(0, 21):
        x = 250 + i * 13
        hull.append((x, 262 + 24 * (1 - ((x - 380) / 130.0) ** 2)))
    hull += [(556, 248)]
    ink(d, hull, w=2.2)
    ink(d, [(250, 262), (510, 262)], w=1.4)
    ink(d, [(244, 262), (242, 186)], w=1.6)
    ink(d, [(316, 262), (316, 138)], w=1.8)
    ink(d, [(316, 138), (438, 246), (316, 262)], w=1.4)
    ink(d, [(438, 246), (316, 262)], w=1.0, col=FADE)
    ink(d, [(520, 262), (556, 306), (572, 300)], w=1.6)
    ink(d, [(430, 288), (352, 326), (334, 318)], w=1.3)
    txt(d, 242, 172, '椳　巍也，巍巍高貌', 9.5, INK, anchor='mm')
    txt(d, 442, 132, '帆　泛也，隨風張幔', 9.5, INK, anchor='mm')
    txt(d, 600, 300, '柂　拖也', 9.5, INK, anchor='lm')
    txt(d, 604, 322, '弼正船使順流', 9, FADE, anchor='lm')
    txt(d, 326, 340, '櫓　膂也，用膂力', 9.5, INK, anchor='rm')
    txt(d, 380, 358, '船，循也，循水而行也', 11, INK)
    txt(d, 380, 380, '又曰舟，言周流也', 9.5, FADE)
    caption(d, 690, 76, '釋船第二十五　以循立名', size=15)
    seal(d, 690, 292)

def sc_jibing_sm(d):
    """释名026 释疾病：气之四行。"""
    txt(d, 380, 44, '客氣中人　并與正氣', 12, ZHE)
    ring = [(380 + 64 * math.cos(a / 36.0 * math.pi), 198 + 64 * math.sin(a / 36.0 * math.pi))
            for a in range(0, 73)]
    ink(d, ring, w=1.8, jit=0)
    txt(d, 380, 190, '氣', 22, INK, True)
    txt(d, 380, 214, '并與正氣在膚體', 8.5, FADE)
    for a in (90, -90, 0, 180):
        x0 = 380 + 66 * math.cos(a * math.pi / 180)
        y0 = 198 - 66 * math.sin(a * math.pi / 180)
        x1 = 380 + 96 * math.cos(a * math.pi / 180)
        y1 = 198 - 96 * math.sin(a * math.pi / 180)
        ink(d, [(x0, y0), (x1, y1)], w=1.2)
    txt(d, 380, 104, '厥逆　氣從下起，上行入心脅', 9.5, INK)
    txt(d, 380, 300, '隤　氣下隤也', 9.5, INK)
    txt(d, 292, 194, '痞　氣否結也', 9.5, INK, anchor='rm')
    txt(d, 468, 194, '癢　氣在皮中，欲得發揚', 9.5, INK, anchor='lm')
    txt(d, 380, 342, '疾病者，客氣中人急疾也', 11, INK)
    txt(d, 380, 366, '病，并也，并與正氣在膚體中也', 9.5, FADE)
    caption(d, 690, 76, '釋疾病第二十六　以氣立名', size=15)
    seal(d, 690, 292)

def sc_sangzhi_sm(d):
    """释名027 释丧制：丧之一序，七节点。"""
    txt(d, 380, 44, '死，澌也　葬，藏也', 12, ZHE)
    ink(d, [(80, 208), (640, 208)], w=1.0, col=FADE)
    steps = [('死', '澌，就消澌', 80), ('斂', '藏不復見', 172), ('殯', '賓也，稍遠', 264),
             ('葬', '藏也', 356), ('虞', '安神使還', 448), ('祥', '加小善之飾', 540),
             ('禫', '哀思益衰', 632)]
    for nm, tr, x in steps:
        ink(d, [(x, 200), (x, 216)], w=1.2)
        dot(d, x, 208, 2.6, INK)
        txt(d, x, 186, nm, 15, INK, True, anchor='mm')
        txt(d, x, 232, tr, 9, FADE, anchor='mm')
    txt(d, 380, 318, '丧制者，非死之谓，乃尽之谓', 11, INK)
    txt(d, 380, 342, '柩，究也，送终随身之制皆究备也', 9.5, FADE)
    txt(d, 380, 366, '禫，孝子之意澹然，哀思益衰也', 9.5, FADE)
    caption(d, 690, 76, '釋喪制第二十七　以盡立名', size=15)
    seal(d, 690, 292)

SCENES = {1: sc_tian_sm, 2: sc_di_sm, 3: sc_shan_sm, 4: sc_shui_sm, 5: sc_qiu_sm, 6: sc_dao_sm, 7: sc_zhou_sm, 8: sc_xing_sm, 9: sc_zi_sm, 10: sc_zhangyou_sm, 11: sc_qinshu_sm, 12: sc_yanyu_sm, 13: sc_yinshi_sm, 14: sc_caibo_sm, 15: sc_shoushi_sm, 16: sc_yifu_sm, 17: sc_gongshi_sm, 18: sc_chuangzhang_sm, 19: sc_shuqi_sm, 20: sc_dianyi_sm, 21: sc_yongqi_sm, 22: sc_yueqi_sm, 23: sc_bing_sm, 24: sc_che_sm, 25: sc_chuan_sm, 26: sc_jibing_sm, 27: sc_sangzhi_sm}

def build(n):
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'fig1')
    os.makedirs(out, exist_ok=True)
    img, d = canvas()
    SCENES[n](d)
    img = img.resize((1328, 699), Image.LANCZOS)
    p = os.path.join(out, '%03da-tu1.jpg' % n)
    img.save(p, quality=92)
    print('fig1', n, '->', p)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(SCENES)
    for n in ns:
        if n in SCENES:
            build(n)
