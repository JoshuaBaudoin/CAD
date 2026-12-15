import sys
from shells import *

FR = {
    1: [(350, 155), (1752, 152), (358, 1250), (1752, 1245)],
    2: [(335, 170), (1752, 113), (380, 1255), (1762, 1230)],
    3: [(335, 165), (1750, 115), (375, 1250), (1755, 1228)],
    4: [(345, 160), (1748, 145), (365, 1255), (1755, 1240)],
    5: [(340, 150), (1748, 150), (358, 1255), (1752, 1245)],
    6: [(355, 155), (1750, 165), (345, 1250), (1745, 1260)],
    7: [(325, 165), (1745, 128), (370, 1255), (1762, 1220)],
}
R = lambda s: '{\\C1;%s}' % s


def top_y(pg):   # field y of frame top / bottom at mid x
    return (pg.TL[1] + pg.TR[1]) / 2


def bot_y(pg):
    return (pg.BL[1] + pg.BR[1]) / 2


# ----------------------------------------------------------------- page 1
def page1():
    pg = Page(FR[1]); d = new_shell(2, 'SHELL COURSES 16 & 15', True)
    T, B = top_y(pg), bot_y(pg)
    seam(d, pg, 700)
    note(d, pg, 1050, 690, 'C-16', att=8, h=LBL)
    course_dims(d, pg, [('COURSE 16\\P(CONICAL)\\P8\'-2 7/8"', T, 700), ('COURSE 15\\P8\'-1 1/2"', 700, B)])
    for x, n in [(470, 'S16AB'), (705, 'S16BB'), (940, 'S16CB'), (1230, 'S16DB'), (1440, 'S16EB'), (1715, 'S16FB')]:
        bar(d, pg, x, T, 700, top=False, label=n + '\\PMT OK', lpos=(x + 15, 600))
    nozzle(d, pg, 975, 545, 2, 'N-?', name_red=True)
    note(d, pg, 560, 640, R('PIT .110" RW-1.180"'), att=4)
    note(d, pg, 1330, 450, '.250" PIT RW-1.040"\\PDEEP GAUGE', att=4)
    note(d, pg, 590, 345, 'LIMITER', att=5)
    # course 15
    bar(d, pg, 820, 700, B, label='S15A', lpos=(835, 980))
    note(d, pg, 835, 765, 'S15AT MT OK', att=4); note(d, pg, 805, 1205, 'S15AB MT OK', att=6)
    bar(d, pg, 1580, 700, B, label='S15B', lpos=(1595, 980))
    note(d, pg, 1595, 765, 'S15BT MT OK', att=4); note(d, pg, 1565, 1205, 'S15BB MT OK', att=6)
    note(d, pg, 1640, 840, 'BLISTER HEAVY', att=4)
    nozzle(d, pg, 548, 760, 10, 'K1000A'); note(d, pg, 620, 760, 'TOP', att=4)
    nozzle(d, pg, 510, 940, 10, 'K1000B'); note(d, pg, 580, 940, 'MIDDLE', att=4)
    X, Y = pg.P(1310, 715); d.circle(X, Y, 0.03, layer='ISSUES')
    note(d, pg, 1315, 845, '.160" PIT RW-1.107"', leader=(1315, 722))
    note(d, pg, 1075, 950, 'GENERAL CR/PITS %%P.07" WITH\\PSCATTERED HIGHER PITS', att=5)
    note(d, pg, 1060, 1110, R('RW-1.069"'), att=5)
    note(d, pg, 1250, 1110, R('PITTING .195"\\P.125" PITTING'), att=5)
    note(d, pg, 1460, 1150, R('PITTING .110" RW\\P.08" PIT'), att=5)
    note(d, pg, 1660, 1130, R('.125"\\P1.255"\\PPIT .120"'), att=5)
    note(d, pg, 420, 1130, 'MT-100%', leader=(420, 1240))
    for (x1, x2, lab, lx) in [(450, 560, 'R-1 LINEAR\\PINDICATION 11"', 505), (965, 1000, 'R-2 LIND 14"\\P(DIAM 3/16")', 985),
                              (1145, 1400, 'R-3 LIND 90"', 1270)]:
        issue_box(d, pg, x1, 1238, x2, 1262)
        note(d, pg, lx, 1225, lab, kind='i', att=8)
    X, Y = pg.P(1615, 745); d.circle(X, Y, 0.05, layer='ISSUES')
    note(d, pg, 1600, 330, 'R-5 TWO ATTACHMENT\\PWELDS DETACHED\\PTO CATHODE', kind='i', att=5, leader=(1615, 735))
    legend(d, ['MT'])
    d.save(OUT + '/22-0018_Shell_Dwg2.dxf')


# ----------------------------------------------------------------- page 2
def page2():
    pg = Page(FR[2]); d = new_shell(3, 'SHELL COURSES 14 - 11', True)
    T, B = top_y(pg), bot_y(pg)
    for y, lab in [(530, 'C-14'), (655, 'C-13'), (1045, 'C-12')]:
        seam(d, pg, y)
    course_dims(d, pg, [('COURSE 14\\P8\'-1 1/2"', T, 530), ('C13 2\'-2"', 530, 655),
                        ('COURSE 12\\P9\'-10"', 655, 1045), ('COURSE 11\\P(PARTIAL)', 1045, B)])
    for x in (500, 1220):
        bar(d, pg, x, T, 535, label='MT OK', lpos=(x + 15, 470))
    nozzle(d, pg, 590, 215, 10, 'K1000C')
    note(d, pg, 800, 260, 'CR/PITS .100" RW-1.110"', att=4)
    note(d, pg, 490, 300, R('.100" PITTING\\PRW-1.194"'), att=6)
    note(d, pg, 600, 360, R('PITTING .07" RW-1.140"'), att=4)
    note(d, pg, 925, 470, 'GENERAL PITTING/CR %%P.07" WITH\\PSCATTERED DEEPER PITS', att=5)
    note(d, pg, 1080, 300, '.125" RW-1.060"', att=4)
    note(d, pg, 1180, 390, 'PITS .115" RW-1.125"', att=4)
    note(d, pg, 1290, 210, R('INDICATION X .130"\\PCR/PITS'), att=4)
    note(d, pg, 1350, 310, '.187" CR/PITTING\\PRW-1.060"', att=4)
    note(d, pg, 1740, 430, R('.125" PIT RW-1.100"'), att=6)
    for x in (380, 655, 855, 1080, 1340, 1580):
        bar(d, pg, x, 535, 650, mt=True)
    d.mtext(RR + 0.06, pg.Y(592), 'COURSE 13\\P(CONICAL)\\PALL BARS MT OK', h=0.055, att=4)
    note(d, pg, 960, 595, 'SCATTERED PITS/CORROSION', att=5, h=0.055)
    note(d, pg, 1210, 610, R('UP TO .130"\\PALLOWABLE T-MIN?'), att=5, h=0.045)
    seam(d, pg, 775, layer='GRAY', ltype='HIDDEN2'); seam(d, pg, 940, layer='GRAY', ltype='HIDDEN2')
    screen_row(d, pg, 655, 775, 'C/S BLANKS', squares=False)
    screen_row(d, pg, 775, 940, 'UPPER UPPER\\PCOOK SCREENS', opens=(2,), pt=(2,))
    w = (RR - RL) / 12
    x8 = RL + 7.5 * w; Y8 = pg.Y(855)
    d.rect(x8 - 0.33, pg.Y(940) + 0.01, x8 + 0.29, pg.Y(775) - 0.13, layer='ISSUES')
    d.mtext(x8, Y8 + 0.02, 'R-4 MT OK\\PLOW UT PIT .210"\\PRW-.965"', h=0.05, att=5, layer='ISSUES')
    screen_row(d, pg, 940, 1045, 'LOWER UPPER\\PCOOK SCREENS', numbers=False, opens=(5, 11), pt=(8, 11),
               notes={2: 'MT OK SEAM', 8: R('LOW UT .210"\\PRW-.965"'), 12: R('WASHOUT\\PNOZZLES')})
    screen_row(d, pg, 1045, B, 'S/S BLANKS', opens=(4, 8, 11), squares=False, pt=(4, 8, 12),
               notes={11: 'MT OK SEAM'})
    note(d, pg, 1790, 240, R('PT OK ALL\\PNOZZLES\\PPT OK WASHOUT\\PNOZZLES (36?)\\PNO MT DUE TO\\PCLEANLINESS\\P(WASHOUT\\PNOZZLES)'),
         att=1, h=0.05)
    note(d, pg, 1690, 1190, R('SC-11 APPROACHING\\PT-MIN 1.098"\\P4\'x4\''), kind='i', att=5, h=0.045)
    legend(d, ['MT', 'PT'])
    d.save(OUT + '/22-0018_Shell_Dwg3.dxf')


# ----------------------------------------------------------------- page 3
def page3():
    pg = Page(FR[3]); d = new_shell(4, 'SHELL COURSES 11 - 8', True)
    T, B = top_y(pg), bot_y(pg)
    for y, lab in [(385, 'C-11'), (760, 'C-10'), (1000, 'C-9')]:
        seam(d, pg, y)
    course_dims(d, pg, [('COURSE 11\\P(PARTIAL)', T, 385), ('COURSE 10\\P9\'-10"', 385, 760),
                        ('COURSE 9\\P9\'-10"', 760, 1000), ('COURSE 8\\P(PARTIAL)', 1000, B)])
    screen_row(d, pg, T, 385, 'UPPER LOWER\\PCOOK SCREENS', opens=(5, 11), notes={5: 'MT OK SEAM', 11: 'MT OK'})
    Yw = pg.Y(340); d.line(RL, Yw, RR, Yw, layer='GRAY', ltype='HIDDEN2')
    note(d, pg, 1050, 335, R('MT OK AT WASHOUT NOZZLE'), att=8, h=0.055)
    seam(d, pg, 625, layer='GRAY', ltype='HIDDEN2')
    screen_row(d, pg, 385, 625, 'LOWER LOWER\\PCOOK SCREENS', opens=(2, 8), notes={2: 'SEAM MT OK', 8: 'SEAM MT OK'})
    for x, n in [(500, 'V10A'), (1200, 'V10B')]:
        bar(d, pg, x, 630, 760, top=False, label=n + ' MT OK', lpos=(x + 15, 690))
    for x, n in [(745, 'V9A'), (1525, 'V9B')]:
        bar(d, pg, x, 765, 998, label=n + ' MT OK', lpos=(x + 15, 880))
    for p in [(695, 820), (885, 815), (915, 815), (1725, 975)]:
        pt_spot(d, pg, *p)
    for x, n in [(530, 'V8A'), (1215, 'V8B')]:
        bar(d, pg, x, 1003, B, label=n + ' MT OK', lpos=(x + 15, 1120))
    for y in (760, 1000):
        a, b = pg.P(RL, y), None
        Ya, Yb = pg.Y(y) + 0.06, pg.Y(y) - 0.06
        d.rect(RL + 0.01, Yb, RR - 0.01, Ya, layer='ISSUES', ltype='HIDDEN2')
    note(d, pg, 1790, 880, 'R-6 EROSION AT\\PHAZ CAUSING\\PTOE-NAILING\\P(C-10, C-9 &\\PBAR WELDS)', kind='i', h=0.055)
    legend(d, ['MT', 'PT'])
    d.save(OUT + '/22-0018_Shell_Dwg4.dxf')


# ----------------------------------------------------------------- page 4
def page4():
    pg = Page(FR[4]); d = new_shell(5, 'SHELL COURSES 7 - 4', True)
    T, B = top_y(pg), bot_y(pg)
    for y in (435, 500, 1207):
        seam(d, pg, y)
    course_dims(d, pg, [('COURSE 7\\P9\'-9 1/8"', T, 435), ('C6 2\'-2"', 435, 500),
                        ('COURSE 5\\P9\'-7 5/8"', 500, 1207), ('C4', 1207, B)])
    for x, n in [(655, 'V7A'), (1360, 'V7B')]:
        bar(d, pg, x, T, 435, label=n + ' MT OK', lpos=(x + 15, 300))
    pt_spot(d, pg, 1675, 235)
    Ya, Yb = pg.Y(435) + 0.06, pg.Y(435) - 0.06
    d.rect(RL + 0.01, Yb, RR - 0.01, Ya, layer='ISSUES', ltype='HIDDEN2')
    note(d, pg, 1050, 380, 'R-6 EROSION AT HAZ CAUSING TOE-NAILING', kind='i', att=8)
    note(d, pg, 1050, 468, 'VERTICAL WELDS NOT VISIBLE - SC-6', att=5, h=0.055)
    seam(d, pg, 715, layer='GRAY', ltype='HIDDEN2'); seam(d, pg, 975, layer='GRAY', ltype='HIDDEN2')
    screen_row(d, pg, 500, 715, 'EXTRACTION\\PS/S BLANKS', squares=False)
    screen_row(d, pg, 715, 975, 'UPPER\\PEXTRACTION\\PSCREENS', opens=(6, 12), pt=(1, 6, 12), squares=(1, 7, 9, 10))
    screen_row(d, pg, 975, B, 'LOWER\\PEXTRACTION\\PSCREENS', numbers=True, opens=(5, 11), pt=(1, 7, 9), squares=(1, 7, 9),
               notes={5: 'SEAM', 11: 'SEAM'})
    legend(d, ['MT', 'PT'])
    d.save(OUT + '/22-0018_Shell_Dwg5.dxf')


# ----------------------------------------------------------------- page 5
def page5():
    pg = Page(FR[5]); d = new_shell(6, 'SHELL COURSES 4 - 2', True)
    T, B = top_y(pg), bot_y(pg)
    for y in (390, 830):
        seam(d, pg, y)
    course_dims(d, pg, [('COURSE 4\\P(PARTIAL)', T, 390), ('COURSE 3\\P9\'-7 5/8"', 390, 830),
                        ('COURSE 2\\P9\'-7 5/8"', 830, B)])
    seam(d, pg, 630, layer='GRAY', ltype='HIDDEN2'); seam(d, pg, 1030, layer='GRAY', ltype='HIDDEN2')
    rows = [(T, 390), (390, 630), (630, 830), (830, 1030), (1030, B)]
    for i, (a, b) in enumerate(rows):
        screen_row(d, pg, a, b, 'WASH S/S\\PBLANKS', squares=False, off=19)
    note(d, pg, 1050, B - 30, 'NO ISSUES NOTED', att=8)
    d.save(OUT + '/22-0018_Shell_Dwg6.dxf')


# ----------------------------------------------------------------- page 6
def page6():
    pg = Page(FR[6]); d = new_shell(7, 'SHELL COURSE 1', True)
    T, B = top_y(pg), bot_y(pg)
    Yb = pg.Y(705)
    seam(d, pg, 705)
    note(d, pg, 1050, 700, 'BOTTOM TANGENT LINE', att=8, h=0.055)
    course_dims(d, pg, [('COURSE 1\\P' + R('9\'-7 1/4"'), T, 705)])
    seam(d, pg, 480, layer='GRAY', ltype='HIDDEN2')
    screen_row(d, pg, T, 480, 'WASH\\PSCREENS', opens=(1, 7), pt=tuple(c for c in range(1, 13) if c not in (1, 7)), off=20)
    note(d, pg, 1050, 497, 'PT OK - CATHODE REMOVED - PT AT BASE METAL - PT OK', att=5, h=0.055)
    for x in (385, 420, 600, 780, 950, 1130, 1305, 1480, 1665):
        pt_spot(d, pg, x, 660)
    # manway half circles
    for side in (RL, RR):
        Yc = pg.Y(597)
        a1, a2 = (270, 90) if side == RL else (90, 270)
        d.arc(side, Yc, 0.15, a1, a2)
    note(d, pg, 420, 580, 'M/W & PT OK', att=4)
    note(d, pg, 1680, 580, 'M/W & PT OK', att=6)
    note(d, pg, 1050, 575, 'CATHODE REMOVED TO BE REPLACED SC-1 / WELD OVERLAY', kind='i', att=5)
    # bottom head outline below the tangent
    L1 = [(352, 720), (380, 790), (440, 880), (540, 990), (620, 1070), (700, 1125), (800, 1155), (955, 1185), (955, 1250)]
    L2 = [(1130, 1250), (1130, 1185), (1250, 1170), (1380, 1130), (1500, 1060), (1600, 970), (1680, 860), (1745, 720)]
    for L in (L1, L2):
        P = [pg.P(x, y) for x, y in L]
        P = [(max(RL, min(RR, X)), max(RB, Y)) for X, Y in P]
        d.pline(P)
    note(d, pg, 1045, 1000, 'BOTTOM HEAD (H1)', att=5, h=LBL)
    note(d, pg, 1043, 1220, 'OUTLET', att=5, h=0.055)
    legend(d, ['PT'])
    d.save(OUT + '/22-0018_Shell_Dwg7.dxf')


# ----------------------------------------------------------------- page 7
def page7():
    pg = Page(FR[7]); d = new_shell(8, 'EXTERNAL SHELL', True, external=True)
    T, B = top_y(pg), bot_y(pg)
    course_dims(d, pg, [(R('6\'-3"'), T, B)])
    for x in (505, 690, 865, 1045, 1220, 1395, 1570, 1735):
        ut_dot(d, pg, x, 185)
    for x in (515, 698, 893, 1048, 1235, 1400, 1617, 1732):
        ut_dot(d, pg, x, 610)
    for x, y, s in [(450, 283, 1), (868, 265, 2), (1588, 330, 2), (1476, 400, 8), (470, 748, 1)]:
        nozzle(d, pg, x, y, s, 'N-?', name_red=True)
        X, Y = pg.P(x, y); d.mtext(X + NOZ_R[s] + 0.03, Y, 'PT OK', h=0.05, att=4)
    nozzle(d, pg, 892, 1140, 12, 'N-?', name_red=True)
    X, Y = pg.P(892, 1140); d.mtext(X + 0.16, Y, 'PT OK', h=0.05, att=4)
    for side in (RL, RR):
        Yc = pg.Y(760); a1, a2 = (270, 90) if side == RL else (90, 270)
        d.arc(side, Yc, 0.5, a1, a2)
    d.mtext(RL + 0.04, pg.Y(760), 'M/W 20"\\PPT OK', h=TXT, att=4)
    d.mtext(RR - 0.04, pg.Y(760), 'M/W 20"\\PPT OK', h=TXT, att=6)
    note(d, pg, 1040, 690, 'INNER CONE', att=5)
    note(d, pg, 1700, 140, R('#2"'), att=6, h=0.055)
    d.pline([pg.P(530, 1240), pg.P(895, 650), pg.P(1215, 640), pg.P(1590, 1205)], ltype='HIDDEN2')
    X, Y = pg.P(1060, 825); d.circle(X, Y, 0.24, ltype='HIDDEN2')
    note(d, pg, 1060, 825, R('INNER CONE\\PM/W'), att=5, h=0.05)
    xa, xb = pg.X(1020, 1200), pg.X(1125, 1200)
    rr = (xb - xa) / 2; yt = pg.Y(1140) - rr
    d.line(xa, RB, xa, yt); d.line(xb, RB, xb, yt); d.arc((xa + xb) / 2, yt, rr, 0, 180)
    d.line(xa - 0.02, pg.Y(1140) + 0.1, xb + 0.02, pg.Y(1140) + 0.1, ltype='HIDDEN2')
    note(d, pg, 1670, 1110, 'FALSE FLOOR', leader=(1670, 1215))
    note(d, pg, 1790, 580, 'CENTER', att=4)
    legend(d, ['UT'])
    d.save(OUT + '/22-0018_Shell_Dwg8.dxf')


if __name__ == '__main__':
    for f in (page1, page2, page3, page4, page5, page6, page7):
        f(); print('ok', f.__name__)
