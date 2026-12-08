# -*- coding: utf-8 -*-
"""图二：义理 SVG，viewBox 760×400，纸墨五色，一图一断语。
用法：python3 scripts/fig/fig2.py [n...]
"""
import os, sys

PAPER = '#F5EEDE'
INK = '#34302C'
FADE = '#766C62'
ZHE = '#A45C30'

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')

def T(x, y, s, size=18, col=INK, anchor='start', bold=False, weight=None):
    w = ' font-weight="700"' if bold else ''
    return ('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'
            % (x, y, size, col, anchor, w, esc(s)))

def R(x, y, w, h, sw=1.4, col=INK):
    return '<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, col, sw)

def L(x1, y1, x2, y2, sw=1.2, col=FADE, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, col, sw, d)

def DOT(x, y, r=3, col=ZHE):
    return '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r, col)

def arrow(x1, y1, x2, y2, col=FADE, sw=1.2):
    return L(x1, y1, x2, y2, sw, col) + '<path d="M%d,%d l-7,-3 l0,6 z" fill="%s"/>' % (x2, y2, col)

def frame():
    out = ['<rect x="0" y="0" width="760" height="400" fill="%s"/>' % PAPER]
    out.append(R(30, 20, 700, 360, 1.2, ZHE))
    out.append(R(38, 28, 684, 344, 0.6, ZHE))
    return out

def title_block(t):
    y = 62
    parts = []
    for ch in t:
        parts.append(T(700, y, ch, 17, FADE, 'middle'))
        y += 21
    return [''.join(parts)], y

def concl(y, s):
    return [L(120, y - 8, 640, y - 8, 0.6, ZHE), T(380, y + 22, s, 19, ZHE, 'middle', True)]

def seal():
    return ('<rect x="672" y="322" width="26" height="26" fill="%s"/>'
            '<text x="685" y="336" font-size="11" fill="%s" text-anchor="middle">潤</text>'
            '<text x="685" y="347" font-size="11" fill="%s" text-anchor="middle">澤</text>' % (ZHE, PAPER, PAPER))

# ---------- 五帧 ----------

def f1():
    s, _ = title_block('釋詁第一　八字一訓')
    s += [R(300, 150, 160, 56, 2.0), T(380, 186, '始', 26, INK, 'middle', True)]
    cells = [('一年之始', '哉・胎', 96, 74), ('一物之始', '初・基', 530, 74),
             ('一位之始', '祖・元', 96, 252), ('一動之始', '肇・首', 530, 252)]
    for (lb, zh, x, y) in cells:
        s += [R(x, y, 134, 62, 1.3, FADE), T(x + 67, y + 24, lb, 13, FADE, 'middle'),
              T(x + 67, y + 48, zh, 18, INK, 'middle', True)]
    s += [L(240, 105, 300, 150, 1.0), L(530, 105, 460, 150, 1.0),
          L(240, 283, 300, 206, 1.0), L(530, 283, 460, 206, 1.0)]
    s += concl(316, '始者，非一義之共名，乃八面之合訓')
    s += [seal()]
    return s

def f2():
    s, _ = title_block('釋言第二　還復同訓')
    s += [R(120, 96, 200, 60, 1.4), T(220, 132, '還　（緩）', 18, INK, 'middle')]
    s += [R(120, 226, 200, 60, 1.4), T(220, 262, '復　（促）', 18, INK, 'middle')]
    s += [R(400, 152, 140, 66, 2.0), T(470, 193, '返', 26, INK, 'middle', True)]
    s += [arrow(320, 126, 400, 172), arrow(320, 256, 400, 200)]
    s += [T(560, 150, '義同？', 15, FADE), T(560, 186, '用同？', 15, FADE), T(560, 222, '聲轉？', 15, FADE)]
    s += [L(548, 228, 548, 138, 0.8, ZHE), DOT(548, 138), DOT(548, 186), DOT(548, 222)]
    s += concl(316, '言者，非義之謂，乃語之通用')
    s += [seal()]
    return s

def f3():
    s, _ = title_block('釋訓第三　疊而成貌')
    s += [R(140, 120, 150, 120, 1.3, FADE), R(160, 136, 150, 120, 2.0, INK)]
    s += [T(235, 210, '穆穆', 26, INK, 'middle', True)]
    s += [T(390, 120, '一不可拆', 15, INK), T(390, 150, '二不可望文', 15, INK), T(390, 180, '三不可抹其別', 15, INK)]
    s += [L(320, 200, 380, 112, 0.8), L(320, 210, 380, 142, 0.8), L(320, 220, 380, 172, 0.8)]
    s += [T(120, 286, '穆穆：和之敬', 14, FADE), T(560, 286, '肅肅：嚴之敬', 14, FADE)]
    s += concl(316, '訓者，非字之謂，乃貌之定')
    s += [seal()]
    return s

def f4():
    s, _ = title_block('釋親第四　一己三黨')
    s += [R(340, 190, 80, 50, 2.0), T(380, 222, '己', 22, INK, 'middle', True)]
    s += [R(110, 96, 130, 48, 1.3, FADE), T(175, 126, '宗族', 16, INK, 'middle')]
    s += [R(110, 268, 130, 48, 1.3, FADE), T(175, 298, '母黨', 16, INK, 'middle')]
    s += [R(520, 268, 130, 48, 1.3, FADE), T(585, 298, '妻黨', 16, INK, 'middle')]
    s += [L(380, 190, 380, 144, 1.2), L(340, 214, 240, 292, 1.2), L(420, 214, 520, 292, 1.2)]
    s += [T(246, 100, '婚', 14, ZHE, 'middle'), T(512, 100, '姻', 14, ZHE, 'middle'),
          L(260, 108, 496, 108, 1.0, ZHE)]
    s += concl(344, '親者，非情之謂，乃位之謂')
    s += [seal()]
    return s

def f5():
    s, _ = title_block('釋宮第五　以地定步')
    steps = [('門', 120), ('庭', 220), ('堂', 330), ('室', 460)]
    for (lb, x) in steps:
        s += [R(x, 120, 78, 130, 1.3), T(x + 39, 150, lb, 20, INK, 'middle', True)]
    s += [L(198, 186, 220, 186, 0.9), L(298, 186, 330, 186, 0.9), L(408, 186, 460, 186, 0.9)]
    s += [L(110, 276, 620, 276, 1.0, ZHE)]
    for (x, lb) in ((150, '門外・趨'), (250, '中庭・走'), (520, '大路・奔')):
        s += [DOT(x, 276, 3), T(x, 296, lb, 13, FADE, 'middle')]
    s += concl(330, '宮室者，非物之謂，乃位之謂')
    s += [seal()]
    return s

def f6():
    s, _ = title_block('釋器第六　四路命名')
    s += [R(300, 148, 160, 58, 2.0), T(380, 184, '器名', 22, INK, 'middle', True)]
    cells = [('形', '鼐・鼒・釴', 96, 76), ('質', '豆・籩・登', 526, 76),
             ('美惡', '璗／鏐　銀／鐐', 96, 224), ('有無', '弓／弭', 526, 224)]
    for (lb, ex, x, y) in cells:
        s += [R(x, y, 140, 66, 1.3, FADE), T(x + 70, y + 24, lb, 15, FADE, 'middle'),
              T(x + 70, y + 48, ex, 15, INK, 'middle', True)]
    s += [L(236, 110, 300, 160, 1.0), L(526, 110, 460, 160, 1.0),
          L(236, 258, 300, 196, 1.0), L(526, 258, 460, 196, 1.0)]
    s += concl(316, '器者，非物之謂，乃制之謂')
    s += [seal()]
    return s

def f7():
    s, _ = title_block('釋樂第七　一音兩號')
    names = [('宮', '重'), ('商', '敏'), ('角', '經'), ('徵', '迭'), ('羽', '柳')]
    for i, (a, b) in enumerate(names):
        x = 92 + i * 96
        s += [R(x, 96, 70, 50, 1.4), T(x + 35, 130, a, 20, INK, 'middle', True),
              T(x + 35, 172, b, 15, FADE, 'middle')]
    s += [L(92, 196, 640, 196, 0.8, ZHE)]
    s += [T(96, 224, '大者小者各名　眾者寡者各名　徒作亦各名', 14, INK),
          T(96, 252, '瑟洒琴離　鼓鼖應　鐘鏞　笙巢和　簫言筊', 13, FADE),
          T(96, 278, '鼓瑟曰步　吹曰和　歌曰謠　擊鼓曰咢', 13, FADE)]
    s += [R(496, 222, 202, 62, 1.6, ZHE), T(597, 252, '和樂謂之節', 12, ZHE, 'middle', True)]
    s += [arrow(660, 214, 640, 224)]
    s += concl(316, '樂者，非器之謂，乃和之謂')
    s += [seal()]
    return s

def f8():
    s, _ = title_block('釋天第八　名由象立')
    s += [R(310, 140, 140, 54, 2.0), T(380, 174, '穹蒼', 22, INK, 'middle', True)]
    cells = [('青陽', '春', 96, 82), ('朱明', '夏', 524, 82),
             ('白藏', '秋', 96, 214), ('玄英', '冬', 524, 214)]
    for (nm, ss, x, y) in cells:
        s += [R(x, y, 142, 56, 1.3, FADE), T(x + 71, y + 24, nm, 17, INK, 'middle', True),
              T(x + 71, y + 46, ss, 12, FADE, 'middle')]
    s += [DOT(380, 236, 3), T(380, 262, '玉燭', 15, ZHE, 'middle', True)]
    s += [T(96, 296, '四氣和　玉燭　　四時和　通正・景風　　月陽十月干　月名十二月', 12, FADE)]
    s += concl(316, '天者，非體之謂，乃象之謂')
    s += [seal()]
    return s

def f9():
    s, _ = title_block('釋地第九　名由界立')
    for y, nm in ((96, '河'), (140, '濟'), (184, '漢'), (228, '江')):
        s += [L(76, y, 430, y, 1.0, FADE)]
        s += [T(434, y + 5, nm, 13, FADE)]
    s += [T(240, 84, '冀', 15, INK, 'middle'), T(120, 128, '豫', 14, INK, 'middle'),
          T(340, 128, '兗', 14, INK, 'middle'), T(140, 216, '荊', 14, INK, 'middle'),
          T(320, 258, '楊', 14, INK, 'middle')]
    rows = [('以水界', '冀・豫・雝・荊・楊・兗', 96), ('以日界', '丹穴・空桐・太平・大蒙', 160),
            ('以地界', '醫無閭之珣玗琪', 224)]
    for (lb, ex, y) in rows:
        s += [R(470, y, 190, 52, 1.3, FADE), T(480, y + 22, lb, 14, ZHE),
              T(480, y + 42, ex, 11, INK)]
    s += [T(76, 296, '九州之中八以水界　燕與齊以國　是為變例', 12, FADE)]
    s += concl(316, '地者，非土之謂，乃界之謂')
    s += [seal()]
    return s

def f10():
    s, _ = title_block('釋丘第十　名由形立')
    s += [L(76, 250, 420, 250, 1.0, FADE)]
    s += [L(76, 250, 96, 206, 1.6), L(96, 206, 146, 206, 1.6), L(146, 206, 166, 250, 1.6)]
    s += [L(196, 250, 216, 206, 1.6), L(216, 206, 242, 206, 1.6), L(242, 206, 248, 176, 1.6),
          L(248, 176, 268, 176, 1.6), L(268, 176, 274, 206, 1.6), L(274, 206, 300, 206, 1.6),
          L(300, 206, 320, 250, 1.6)]
    s += [L(350, 250, 366, 220, 1.6), L(366, 220, 386, 220, 1.6), L(386, 220, 390, 196, 1.6),
          L(390, 196, 404, 196, 1.6), L(404, 196, 410, 220, 1.6), L(410, 220, 430, 220, 1.6),
          L(430, 220, 446, 250, 1.6)]
    s += [T(121, 238, '敦', 13, INK, 'middle'), T(258, 238, '融', 12, INK, 'middle'),
          T(398, 238, '崑崙', 11, INK, 'middle')]
    s += [T(96, 278, '一成・再成銳上・三成　絕高為京非人為', 11, FADE)]
    rows = [('成數', 96), ('所據', 130), ('面勢', 164), ('人為', 198)]
    for (lb, y) in rows:
        s += [R(470, y, 190, 28, 1.2, FADE), T(480, y + 19, lb, 13, INK),
              T(530, y + 19, {'成數': '敦・融・崑崙', '所據': '泥・都・宛', '面勢': '咸・阿・後下', '人為': '非人為之丘'}[lb], 11, FADE)]
    s += concl(316, '丘者，非高之謂，乃形之謂')
    s += [seal()]
    return s

def f11():
    s, _ = title_block('釋山第十一　名生於相')
    s += [R(300, 146, 160, 56, 2.0), T(380, 182, '山名', 22, INK, 'middle', True)]
    cells = [('位', '河南華・河西岳', 88, 72), ('形', '崧・岑・嶠・扈・巋', 520, 72),
             ('相包', '垣／霍', 88, 132), ('土石', '崔嵬／砠', 520, 132),
             ('夾', '澗／澞', 88, 192), ('日光', '朝陽／夕陽', 520, 192)]
    for (lb, ex, x, y) in cells:
        s += [R(x, y, 152, 46, 1.2, FADE), T(x + 8, y + 18, lb, 13, ZHE),
              T(x + 8, y + 38, ex, 10, INK)]
    for (x, y) in ((240, 95), (520, 95), (240, 155), (520, 155), (240, 215), (520, 215)):
        s += [L(x, y, 300 if x < 380 else 460, 174, 0.8)]
    s += concl(316, '山者，非高之謂，乃相之謂')
    s += [seal()]
    return s

def f12():
    s, _ = title_block('釋水第十二　以次第名')
    chains = [('遞注', ['溪', '谷', '溝', '澮', '瀆'], 84),
              ('大小', ['洲', '渚', '沚', '坻'], 182),
              ('人次', ['造舟', '維舟', '方舟', '特舟', '泭'], 268)]
    for (lb, items, y) in chains:
        s += [T(70, y + 6, lb, 13, ZHE)]
        for i, it in enumerate(items):
            x = 124 + i * 94
            s += [R(x, y - 16, 64, 34, 1.2, FADE), T(x + 32, y + 6, it, 12, INK, 'middle')]
            if i < len(items) - 1:
                s += [L(x + 66, y, x + 92, y, 0.8, FADE)]
    s += [T(70, 306, '江出為沱　河出為灉　濟出為濋　汶出為灛　深則厲　淺則揭', 11, FADE)]
    s += concl(316, '水者，非流之謂，乃次之謂')
    s += [seal()]
    return s

def f13():
    s, _ = title_block('釋草第十三　一身多名')
    s += [R(310, 82, 140, 50, 2.0), T(380, 114, '荷・芙蕖', 17, INK, 'middle', True)]
    row1 = [('蕸', '葉', 96), ('菡萏', '華', 264), ('蓮', '實', 432), ('薏', '中薏', 600)]
    row2 = [('藕', '根', 96), ('蔤', '本', 264), ('茄', '莖', 432), ('的', '中', 600)]
    for row, y in ((row1, 172), (row2, 244)):
        for (nm, pos, x) in row:
            s += [R(x - 4, y - 18, 96, 44, 1.1, FADE), T(x + 6, y, nm, 13, INK),
                  T(x + 6, y + 16, pos, 9, FADE)]
    s += [T(96, 148, '一株之内　逐處立名', 12, FADE)]
    s += [T(96, 292, '芣苢・馬舄・車前　一名三號', 11, FADE),
          T(380, 292, '華・榮・秀・英　以狀態分', 11, FADE)]
    s += concl(316, '草者，非類之謂，乃體之謂')
    s += [seal()]
    return s

def f14():
    s, _ = title_block('釋木第十四　葉身相錯')
    s += [R(86, 96, 116, 44, 1.3, FADE), T(144, 124, '松葉', 14, INK, 'middle')]
    s += [R(86, 150, 116, 44, 1.3, FADE), T(144, 178, '柏葉', 14, INK, 'middle')]
    s += [R(330, 96, 116, 44, 1.3, FADE), T(388, 124, '柏身', 14, INK, 'middle')]
    s += [R(330, 150, 116, 44, 1.3, FADE), T(388, 178, '松身', 14, INK, 'middle')]
    s += [T(240, 124, '×', 18, ZHE, 'middle')]
    s += [L(216, 160, 264, 190, 1.0, ZHE), L(216, 190, 264, 160, 1.0, ZHE)]
    s += [R(474, 96, 96, 44, 1.6, ZHE), T(522, 124, '樅', 18, ZHE, 'middle', True)]
    s += [R(474, 150, 96, 44, 1.6, ZHE), T(522, 178, '檜', 18, ZHE, 'middle', True)]
    s += [L(446, 118, 474, 118), L(446, 172, 474, 172)]
    s += [T(86, 232, '樅　松葉柏身　　檜　柏葉松身', 12, FADE)]
    s += [T(86, 262, '椔立死　柛自斃　翳蔽者　　灌木叢　喬木高', 11, FADE)]
    s += concl(316, '木者，非種之謂，乃交之謂')
    s += [seal()]
    return s

def f15():
    s, _ = title_block('釋蟲第十五　據處立名')
    s += [L(110, 200, 380, 130, 1.4), L(380, 130, 650, 200, 1.4),
          L(650, 200, 380, 270, 1.4), L(380, 270, 110, 200, 1.4)]
    s += [L(110, 200, 650, 200, 0.9), L(380, 130, 380, 270, 1.0)]
    s += [T(380, 116, '螟　食葉', 13, INK, 'middle', True), T(380, 290, '蟊　食根', 13, INK, 'middle', True),
          T(96, 196, '賊　食節', 12, INK, 'end'), T(606, 172, '蟓　食心', 12, INK, 'middle')]
    s += [T(86, 322, '有足謂之蟲　無足謂之豸　不過・長踦各取一徵', 11, FADE)]
    s += concl(344, '蟲者，非族之謂，乃據之謂')
    s += [seal()]
    return s

def f16():
    s, _ = title_block('釋魚第十六　類與位')
    s += [R(300, 92, 160, 50, 2.0), T(380, 124, '魚', 20, INK, 'middle', True)]
    s += [R(86, 92, 150, 46, 1.2, FADE), T(96, 112, '鱗屬', 12, ZHE), T(96, 130, '蠑螈入魚', 10, INK)]
    s += [R(524, 92, 150, 46, 1.2, FADE), T(534, 112, '身位', 12, ZHE), T(534, 130, '枕丁・尾丙', 10, INK)]
    s += [L(236, 116, 300, 118), L(474, 118, 524, 116)]
    s += [T(86, 176, '遞轉之鏈', 12, ZHE)]
    for i, nm in enumerate(['蠑螈', '蜥蜴', '蝘蜓', '守宮']):
        x = 86 + i * 148
        s += [R(x, 190, 108, 42, 1.2, FADE), T(x + 54, 217, nm, 13, INK, 'middle')]
        if i < 3:
            s += [T(x + 110, 217, '-', 12, FADE, 'start')]
    s += [T(86, 258, '一物四名　節節相轉　不可斷', 11, FADE)]
    s += concl(316, '魚者，非水之謂，乃類之謂')
    s += [seal()]
    return s

def f17():
    s, _ = title_block('釋鳥第十七　禽獸之界')
    s += [R(96, 92, 200, 60, 1.4), T(196, 118, '二足而羽', 15, INK, 'middle', True), T(196, 140, '禽', 12, ZHE, 'middle')]
    s += [R(420, 92, 200, 60, 1.4), T(520, 118, '四足而毛', 15, INK, 'middle', True), T(520, 140, '獸', 12, ZHE, 'middle')]
    s += [L(360, 80, 360, 240, 1.6, ZHE), T(360, 72, '界', 14, ZHE, 'middle', True)]
    s += [R(96, 176, 244, 56, 1.2, FADE), T(104, 198, '雌雄辨', 12, ZHE),
          T(104, 220, '右掩左為雄　左掩右為雌', 11, INK)]
    s += [R(420, 176, 200, 56, 1.2, FADE), T(428, 198, '足分群', 12, ZHE),
          T(428, 220, '蹼者水禽　縮者林禽', 11, INK)]
    s += [T(96, 264, '不以飛走分　只以足與羽分', 11, FADE)]
    s += concl(316, '禽者，非飛之謂，乃羽之謂')
    s += [seal()]
    return s

def f18():
    s, _ = title_block('釋獸第十八　一獸四名')
    s += [R(304, 152, 152, 56, 2.0), T(380, 186, '狼', 22, INK, 'middle', True)]
    cells = [('牡　貛', '據其性', 96, 92), ('牝　狼', '據其性', 96, 152),
             ('子　獥', '據其齡', 96, 212), ('有力　迅', '據其力', 520, 152)]
    for (nm, note, x, y) in cells:
        s += [R(x, y, 152, 50, 1.2, FADE), T(x + 76, y + 22, nm, 13, INK, 'middle', True),
              T(x + 76, y + 40, note, 9, FADE, 'middle')]
    s += [L(248, 177, 304, 177), L(248, 118, 304, 168), L(248, 236, 304, 192), L(520, 176, 456, 182)]
    s += [T(96, 292, '寓屬・鼠屬・齸屬　以屬分群在前', 11, FADE)]
    s += concl(316, '獸者，非形之謂，乃屬之謂')
    s += [seal()]
    return s

def f19():
    s, _ = title_block('釋畜第十九　名從人來')
    s += [R(96, 96, 200, 56, 1.4, FADE), T(196, 118, '野　為獸', 13, INK, 'middle'), T(196, 140, '四足而毛', 9, FADE, 'middle')]
    s += [T(316, 128, '→', 14, ZHE, 'middle')]
    s += [R(360, 96, 200, 56, 1.4, ZHE), T(460, 118, '家　為畜', 13, INK, 'middle', True), T(460, 140, '人所畜', 9, FADE, 'middle')]
    s += [T(96, 186, '以數名', 12, ZHE)]
    for i, (nm, n) in enumerate([('豵', '三'), ('師', '二'), ('特', '一')]):
        x = 96 + i * 120
        s += [R(x, 200, 96, 44, 1.2, FADE), T(x + 48, 222, nm, 14, INK, 'middle', True),
              T(x + 48, 238, '生' + n, 9, FADE, 'middle')]
    s += [T(476, 186, '以色以角名', 12, ZHE)]
    s += [T(476, 214, '黑唇　犉', 11, INK), T(476, 238, '黑喙　驪', 11, INK), T(476, 262, '角一俯一仰　觭', 11, INK)]
    s += concl(316, '畜者，非獸之謂，乃人之謂')
    s += [seal()]
    return s

def sm1():
    s, _ = title_block('釋天第一　以聲立訓')
    s += [R(332, 158, 96, 56, 2.0), T(380, 194, '天', 26, INK, 'middle', True)]
    # 左右两读
    s += [R(196, 166, 70, 40, 1.3, FADE), T(231, 192, '顯', 20, INK, 'middle', True)]
    s += [R(494, 166, 70, 40, 1.3, FADE), T(529, 192, '坦', 20, INK, 'middle', True)]
    s += [arrow(266, 186, 332, 186), arrow(494, 186, 428, 186)]
    s += [T(231, 224, '在上高顯', 11, FADE, 'middle'), T(529, 224, '坦然高遠', 11, FADE, 'middle')]
    cells = [('日　實', '光明盛實', 96, 70), ('月　闕', '滿則闕也', 530, 70),
             ('星　散', '列位布散', 96, 254), ('歲　越', '越故限也', 530, 254)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 134, 58, 1.2, FADE), T(x + 67, y + 24, lb, 16, INK, 'middle', True),
              T(x + 67, y + 46, note, 11, FADE, 'middle')]
    s += [T(380, 148, '聲近則義通', 11, FADE, 'middle')]
    s += concl(316, '天者，非高之謂，乃顯之謂')
    s += [seal()]
    return s

def sm2():
    s, _ = title_block('釋地第二　以底承物')
    s += [R(332, 158, 96, 56, 2.0), T(380, 194, '地', 26, INK, 'middle', True)]
    s += [R(340, 100, 80, 40, 1.3, FADE), T(380, 126, '底', 18, INK, 'middle', True)]
    s += [R(340, 232, 80, 40, 1.3, FADE), T(380, 258, '諦', 18, INK, 'middle', True)]
    s += [arrow(380, 140, 380, 158), arrow(380, 232, 380, 214)]
    s += [T(430, 126, '其位：在萬物之下', 10, FADE), T(430, 258, '其性：五土信諦', 10, FADE)]
    cells = [('原　元', '如元氣廣大', 96, 104), ('陸　漉', '水流漉而去', 96, 236),
             ('隰　蟄', '蟄，濕意也', 536, 104), ('鹵　爐', '如爐火處', 536, 236)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 134, 56, 1.2, FADE), T(x + 67, y + 24, lb, 15, INK, 'middle', True),
              T(x + 67, y + 44, note, 10, FADE, 'middle')]
    s += concl(316, '地者，非載之謂，乃底之謂')
    s += [seal()]
    return s

def sm3():
    s, _ = title_block('釋山第三　以產為聲')
    s += [R(332, 156, 96, 56, 2.0), T(380, 192, '山', 26, INK, 'middle', True)]
    s += [R(186, 164, 80, 40, 1.3, FADE), T(226, 190, '產', 18, INK, 'middle', True)]
    s += [R(494, 164, 80, 40, 1.3, FADE), T(534, 190, '宣', 18, INK, 'middle', True)]
    s += [arrow(266, 184, 332, 184), arrow(494, 184, 428, 184)]
    s += [T(226, 224, '釋名：產，生物也', 10, FADE, 'middle'), T(534, 224, '說文：宣氣散生', 10, FADE, 'middle')]
    cells = [('阜　厚', '言高厚也', 96, 70), ('陵　隆', '體高隆也', 530, 70),
             ('冢　腫', '言腫起也', 96, 254), ('麓　陸', '水流順陸', 530, 254)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 134, 56, 1.2, FADE), T(x + 67, y + 24, lb, 15, INK, 'middle', True),
              T(x + 67, y + 44, note, 10, FADE, 'middle')]
    s += [T(380, 148, '兩訓相照', 11, FADE, 'middle')]
    s += concl(316, '山者，非高之謂，乃產之謂')
    s += [seal()]
    return s

def sm4():
    s, _ = title_block('釋水第四　以準為聲')
    s += [R(332, 156, 96, 56, 2.0), T(380, 192, '水', 26, INK, 'middle', True)]
    s += [R(336, 96, 88, 40, 1.3, FADE), T(380, 122, '準，平也', 14, INK, 'middle', True)]
    s += [R(336, 232, 88, 40, 1.3, FADE), T(380, 258, '匠人水地', 13, INK, 'middle', True)]
    s += [arrow(380, 136, 380, 156), arrow(380, 232, 380, 212)]
    s += [R(196, 164, 80, 40, 1.3, FADE), T(236, 190, '說文', 13, INK, 'middle', True)]
    s += [R(484, 164, 80, 40, 1.3, FADE), T(524, 190, '釋名', 13, INK, 'middle', True)]
    s += [arrow(276, 184, 332, 184), arrow(484, 184, 428, 184)]
    s += [T(236, 224, '象眾水並流', 10, FADE, 'middle'), T(524, 224, '準平物也', 10, FADE, 'middle')]
    cells = [('瀆　獨', '各獨出其所', 96, 70), ('江　公', '小水流入', 530, 70),
             ('洲　聚', '人所聚息', 96, 254), ('渚　遮', '體高遮水', 530, 254)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 134, 56, 1.2, FADE), T(x + 67, y + 24, lb, 15, INK, 'middle', True),
              T(x + 67, y + 44, note, 10, FADE, 'middle')]
    s += concl(316, '水者，非流之謂，乃準之謂')
    s += [seal()]
    return s

def sm5():
    s, _ = title_block('釋丘第五　以成為名')
    s += [R(332, 156, 96, 56, 2.0), T(380, 192, '丘', 26, INK, 'middle', True)]
    s += [R(330, 96, 100, 40, 1.3, FADE), T(380, 122, '成：一／再／三', 12, INK, 'middle', True)]
    s += [R(330, 232, 100, 40, 1.3, FADE), T(380, 258, '方位：前後左右', 12, INK, 'middle', True)]
    s += [arrow(380, 136, 380, 156), arrow(380, 232, 380, 212)]
    cells = [('頓', '一成而無殺', 96, 70), ('陶', '一重如陶', 530, 70),
             ('宛', '中下如偃器', 96, 246), ('乘', '四馬之形', 530, 246)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 134, 56, 1.2, FADE), T(x + 67, y + 24, lb, 16, INK, 'middle', True),
              T(x + 67, y + 44, note, 10, FADE, 'middle')]
    s += concl(316, '丘者，非高之謂，乃成之謂')
    s += [seal()]
    return s

def sm6():
    s, _ = title_block('釋道第六　以蹈為聲')
    s += [R(332, 160, 96, 56, 2.0), T(380, 196, '道', 26, INK, 'middle', True)]
    s += [R(190, 168, 84, 40, 1.3, FADE), T(232, 194, '蹈', 18, INK, 'middle', True)]
    s += [R(486, 168, 84, 40, 1.3, FADE), T(528, 194, '導', 18, INK, 'middle', True)]
    s += [arrow(274, 188, 332, 188), arrow(486, 188, 428, 188)]
    s += [T(232, 228, '人所踐蹈而露見', 10, FADE, 'middle'), T(528, 228, '通導萬物（別訓）', 10, FADE, 'middle')]
    cells = [('衢', '四達，似四齒杷', 96, 66), ('康', '五達，車步充盛', 530, 66),
             ('劇驂', '七達，比驂馬', 96, 246), ('逵', '九達，齊魯語', 530, 246)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 134, 54, 1.2, FADE), T(x + 67, y + 24, lb, 15, INK, 'middle', True),
              T(x + 67, y + 43, note, 9, FADE, 'middle')]
    s += [T(380, 132, '一達至九達：以數立名', 10, FADE, 'middle')]
    s += concl(318, '道者，非通之謂，乃蹈之謂')
    s += [seal()]
    return s

def sm7():
    s, _ = title_block('釋州國第七　以注以向')
    s += [R(332, 156, 96, 56, 2.0), T(380, 192, '州', 26, INK, 'middle', True)]
    s += [R(330, 96, 100, 40, 1.3, FADE), T(380, 122, '注：眾所注仰', 11, INK, 'middle', True)]
    s += [R(330, 232, 100, 40, 1.3, FADE), T(380, 258, '向：眾所向', 11, INK, 'middle', True)]
    s += [arrow(380, 136, 380, 156), arrow(380, 232, 380, 212)]
    cells = [('冀', '亂則冀治', 96, 66), ('魯', '民性朴魯', 530, 66),
             ('吳', '虞其志也', 96, 246), ('鄉', '眾所向也', 530, 246)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 134, 54, 1.2, FADE), T(x + 67, y + 24, lb, 16, INK, 'middle', True),
              T(x + 67, y + 43, note, 10, FADE, 'middle')]
    s += concl(318, '州國者，非疆域之謂，乃所向之謂')
    s += [seal()]
    return s

def sm8():
    s, _ = title_block('釋形體第八　以第為序')
    s += [R(332, 156, 96, 56, 2.0), T(380, 192, '人', 26, INK, 'middle', True)]
    s += [R(330, 96, 100, 40, 1.3, FADE), T(380, 122, '仁：仁生物也', 11, INK, 'middle', True)]
    s += [R(330, 232, 100, 40, 1.3, FADE), T(380, 258, '第：相次第也', 11, INK, 'middle', True)]
    s += [arrow(380, 136, 380, 156), arrow(380, 232, 380, 212)]
    cells = [('心　纖', '識纖微', 96, 66), ('肝　干', '木有枝干', 530, 66),
             ('腎　引', '引水灌脈', 96, 246), ('踵　鍾', '上體所聚', 530, 246)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 134, 54, 1.2, FADE), T(x + 67, y + 24, lb, 14, INK, 'middle', True),
              T(x + 67, y + 43, note, 10, FADE, 'middle')]
    s += concl(318, '人者，非血肉之謂，乃第之謂')
    s += [seal()]
    return s

def sm9():
    s, _ = title_block('釋姿容第九　以用立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '用', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '姿：取為資本', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '容：合事宜之用', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('步　捕', '如有所伺捕', 96, 86), ('捧　逢', '兩手相逢', 530, 86),
             ('拜　跌', '屈折下就', 96, 240), ('抱　保', '相親保也', 530, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 134, 52, 1.2, FADE), T(x + 67, y + 23, lb, 14, INK, 'middle', True),
              T(x + 67, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '姿容者，非儀貌之謂，乃用之謂')
    s += [seal()]
    return s

def sm10():
    s, _ = title_block('釋長幼第十　以變立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '變', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '嬰：抱之嬰前', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '仙：遷入山也', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('齔　洗', '毀齒更生', 92, 86), ('童　未冠', '牛羊無角', 522, 86),
             ('耋　鐵', '皮黑如鐵', 92, 240), ('齯　小齒', '齒落更生', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '長幼者，非年齒之謂，乃變之謂')
    s += [seal()]
    return s

def sm11():
    s, _ = title_block('釋親屬第十一　以續立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '續', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '親：相隱襯也', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '屬：恩相連續', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('雲孫　浮雲', '去己遠矣', 92, 86), ('來孫　呼來', '無服之外', 522, 86),
             ('甥　男生', '男旁作生', 92, 240), ('孤　顧', '顧望無見', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '親屬者，非血脈之謂，乃續之謂')
    s += [seal()]
    return s

def sm12():
    s, _ = title_block('釋言語第十二　以行立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '行', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '道：通導萬物', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '德：得事宜也', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('仁　忍', '好生惡殺', 92, 86), ('義　宜', '裁制合宜', 522, 86),
             ('勇　踊', '遇敵踴躍', 92, 240), ('怯　脅', '見敵恐脅', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '言語者，非口舌之謂，乃行之謂')
    s += [seal()]
    return s

def sm13():
    s, _ = title_block('釋飲食第十三　以工立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '和', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '飲：以口奄引', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '食：所以自生殖', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('膾　會', '異切會合', 92, 86), ('豉　嗜', '五味調和', 522, 86),
             ('虀　濟', '諸味相濟', 92, 240), ('漿　將', '與體將順', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '飲食者，非口腹之謂，乃和之謂')
    s += [seal()]
    return s

def sm14():
    s, _ = title_block('釋采帛第十四　以象立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '象', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '青：物生時色', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '黑：如晦冥時', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('赤　赫', '太陽之色', 92, 86), ('黃　晃', '日光晃晃', 522, 86),
             ('紫　疵', '五色之疵', 92, 240), ('錦　金', '價如金也', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '采帛者，非色之謂，乃象之謂')
    s += [seal()]
    return s

def sm15():
    s, _ = title_block('釋首飾第十五　以識立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '識', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '冠：貫韜髮也', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '瑱：不欲妄聽', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('冕　垂珠', '前後轉減', 92, 86), ('巾　謹', '庶人自謹', 522, 86),
             ('璫　錘', '本出蠻夷', 92, 240), ('勺　灼', '灼然為識', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '首飾者，非飾之謂，乃識之謂')
    s += [seal()]
    return s

def sm16():
    s, _ = title_block('釋衣服第十六　以禮立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '禮', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '衣：依以芘寒暑', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '裳：所以自障蔽', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('領　壅頸', '領為端首', 92, 86), ('襟　禁', '禁御風寒', 522, 86),
             ('韠　蔽膝', '田家巨巾', 92, 240), ('履　禮', '飾足為禮', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '衣服者，非蔽體之謂，乃禮之謂')
    s += [seal()]
    return s

def sm17():
    s, _ = title_block('釋宮室第十七　以位立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '位', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '宮：屋見垣上', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '室：人物實滿', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('奧　秘奧', '不見戶明', 92, 86), ('屋漏　撤薪', '喪禮所由', 522, 86),
             ('陛　高卑', '納人言之階', 92, 240), ('階　等差', '如梯有等', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '宮室者，非棟宇之謂，乃位之謂')
    s += [seal()]
    return s

def sm18():
    s, _ = title_block('釋床帳第十八　以界立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '界', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '床：自裝載', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '席：可卷可釋', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('帷　圍也', '自障圍', 92, 86), ('幕　在表', '表之稱', 522, 86),
             ('慊　廉也', '障蔽為廉恥', 92, 240), ('屏風　障風', '可以屏障風', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '床帳者，非臥具之謂，乃界之謂')
    s += [seal()]
    return s

def sm19():
    s, _ = title_block('釋書契第十九　以信立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '信', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '筆：述事而書', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '紙：平滑如砥', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('璽　徙也', '可轉徙不可發', 92, 86), ('印　信也', '封物為信驗', 522, 86),
             ('券　綣也', '約束以為限', 92, 240), ('契　刻也', '刻識其數', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '書契者，非文辭之謂，乃信之謂')
    s += [seal()]
    return s

def sm20():
    s, _ = title_block('釋典藝第二十　以傳立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '傳', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '經：俓路無不通', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '碑：引棺而後立', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('易　變易', '言變易也', 92, 86), ('禮　體也', '得其事體', 522, 86),
             ('詩　之也', '志之所之', 92, 240), ('春秋　成歲', '卒歲而究備', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '典藝者，非簡冊之謂，乃傳之謂')
    s += [seal()]
    return s

def sm21():
    s, _ = title_block('釋用器第二十一　以作立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '作', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '斧：甫，始也', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '鋤：去穢助苗', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('犁　利也', '發土絕草根', 92, 86), ('耜　似也', '似齒之斷物', 522, 86),
             ('銍　聲也', '斷穗銍銍然', 92, 240), ('鐁　彌也', '平斧跡', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '用器者，非鐵木之謂，乃作之謂')
    s += [seal()]
    return s

def sm22():
    s, _ = title_block('釋樂器第二十二　以聲立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '聲', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '鍾：空則聲大', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '歌：如柯有葉', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('磬　罄也', '罄罄然堅致', 92, 86), ('簫　肅也', '肅肅而清', 522, 86),
             ('塤　喧也', '聲濁喧喧', 92, 240), ('篪　啼也', '如嬰兒啼', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '樂器者，非器之謂，乃聲之謂')
    s += [seal()]
    return s

def sm23():
    s, _ = title_block('釋兵第二十三　以勢立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '勢', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '弓：張之穹隆', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '弩：有勢而怒', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('戈　過也', '決過與弗得過', 92, 86), ('刀　到也', '斬伐到其所', 522, 86),
             ('盾　遯也', '跪其後避', 92, 240), ('劍　檢也', '防檢非常', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '兵者，非鐵刃之謂，乃勢之謂')
    s += [seal()]
    return s

def sm24():
    s, _ = title_block('釋車第二十四　以制立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '制', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '車：行所以居人', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '御：在口中之言', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('靽　半也', '拘使半行', 92, 86), ('韁　疆也', '不得出疆限', 522, 86),
             ('轄　害也', '車之禁害', 92, 240), ('鐧　間也', '使不相摩', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '車者，非輪輿之謂，乃制之謂')
    s += [seal()]
    return s

def sm25():
    s, _ = title_block('釋船第二十五　以循立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '循', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '椳：前柱巍巍', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '柂：弼正使順流', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('帆　泛也', '隨風張幔', 92, 86), ('櫓　膂也', '用膂力乃行', 522, 86),
             ('櫂　濯也', '濯於水中', 92, 240), ('筰　作也', '起舟使動', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '船者，非木舟之謂，乃循之謂')
    s += [seal()]
    return s

def sm26():
    s, _ = title_block('釋疾病第二十六　以氣立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '氣', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '疾：客氣中人', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '病：并與正氣', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('痛　通也', '通在膚脈', 92, 86), ('癢　揚也', '欲得發揚', 522, 86),
             ('痞　否也', '氣否結', 92, 240), ('注　灌注', '一死一得', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '疾病者，非身之謂，乃氣之謂')
    s += [seal()]
    return s

def sm27():
    s, _ = title_block('釋喪制第二十七　以盡立名')
    s += [R(332, 152, 96, 58, 2.0), T(380, 190, '盡', 26, INK, 'middle', True)]
    s += [R(330, 92, 100, 40, 1.3, FADE), T(380, 117, '死：澌，就消澌', 11, INK, 'middle', True)]
    s += [R(330, 226, 100, 40, 1.3, FADE), T(380, 251, '考：槁乃成', 11, INK, 'middle', True)]
    s += [arrow(380, 132, 380, 152), arrow(380, 226, 380, 210)]
    cells = [('斂　藏也', '藏不復見', 92, 86), ('殯　賓也', '待之稍遠', 522, 86),
             ('葬　藏也', '藏于空曠', 92, 240), ('禫　澹然', '哀思益衰', 522, 240)]
    for (lb, note, x, y) in cells:
        s += [R(x, y, 130, 52, 1.2, FADE), T(x + 65, y + 23, lb, 14, INK, 'middle', True),
              T(x + 65, y + 41, note, 10, FADE, 'middle')]
    s += concl(330, '喪制者，非死之謂，乃盡之謂')
    s += [seal()]
    return s

FIGS = {1: sm1, 2: sm2, 3: sm3, 4: sm4, 5: sm5, 6: sm6, 7: sm7, 8: sm8, 9: sm9, 10: sm10, 11: sm11, 12: sm12, 13: sm13, 14: sm14, 15: sm15, 16: sm16, 17: sm17, 18: sm18, 19: sm19, 20: sm20, 21: sm21, 22: sm22, 23: sm23, 24: sm24, 25: sm25, 26: sm26, 27: sm27}

def build(n):
    out = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'fig2')
    os.makedirs(out, exist_ok=True)
    body = frame() + FIGS[n]()
    svg = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400" width="760" height="400">'
           + ''.join(body) + '</svg>')
    p = os.path.join(out, '%03d.svg' % n)
    open(p, 'w', encoding='utf-8').write(svg)
    print('fig2', n, '->', p)

if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or list(FIGS)
    for n in ns:
        build(n)
