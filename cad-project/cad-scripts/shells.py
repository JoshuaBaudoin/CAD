import sys, math
from dxflib import Doc, pts_of
from config import *

TEMPLATE = str(SHELL_TEMPLATE)
OUT = str(OUT)
RL, RR, RT, RB = 31.762, 38.962, 21.666, 16.060
TXT = 0.0625      # notes
LBL = 0.07        # vessel labels

NOZ_R = {1: 0.0592443070156392, 2: 0.0649640329183647, 3: 0.0706837588210902, 4: 0.0764034847238158,
         5: 0.0821232106265413, 6: 0.0878429365292668, 7: 0.0935626624319923, 8: 0.0992823883347178,
         9: 0.1050021142374433, 10: 0.1107218401401688, 11: 0.1164415660428943, 12: 0.1221612919456199,
         20: 0.1450401955565219}


class Page:
    def __init__(self, corners):
        self.TL, self.TR, self.BL, self.BR = corners

    def uv(self, x, y):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = self.TL, self.TR, self.BL, self.BR
        u = (x - x0) / (x1 - x0)
        for _ in range(4):
            yt = y0 + (y1 - y0) * u
            yb = y2 + (y3 - y2) * u
            v = (y - yt) / (yb - yt)
            xl = x0 + (x2 - x0) * v
            xr = x1 + (x3 - x1) * v
            u = (x - xl) / (xr - xl)
        return u, v

    def P(self, x, y):
        u, v = self.uv(x, y)
        return RL + u * (RR - RL), RT - v * (RT - RB)

    def Y(self, y, x=1050):
        return self.P(x, y)[1]

    def X(self, x, y=700):
        return self.P(x, y)[0]


def outside(e):
    xs, ys = pts_of(e)
    return any(x > 40.1 for x in xs) or any(y > 22.5 for y in ys)


def legend_item(e):
    xs, ys = pts_of(e)
    ys = [y for y in ys if y > 10]
    t = Doc.get(e, '1', '') or ''
    if t.startswith('= '):
        return True
    lay = Doc.get(e, '8')
    if lay in ('MT', 'PT', 'UT & NOZZLES', 'GRAY', 'MFE', 'VACUUM BOX') and ys and max(ys) < 16.0:
        return True
    return False


def clean_template(doc, extra=None):
    def keep(e):
        typ = Doc.etype(e)
        if Doc.get(e, '8') == 'GRID LINES':
            return False
        if typ == 'DIMENSION':
            return False
        if outside(e) or legend_item(e):
            return False
        if extra and not extra(e):
            return False
        return True
    doc.keep(keep)


def find_text(doc, s):
    for e in doc.ents:
        if Doc.etype(e) in ('TEXT', 'MTEXT') and (Doc.get(e, '1') or '') == s:
            return e
    raise KeyError(s)


def title_block(doc, sheet, section, sec_red=False):
    e = find_text(doc, [Doc.get(x, '1') for x in doc.ents if Doc.etype(x) == 'MTEXT'
                        and (Doc.get(x, '1') or '').startswith('22-0018')][0])
    sec = '{\\C1;%s}' % section if sec_red else section
    doc.set_value(e, '1', '22-0018\\PKAMYR DIGESTER\\P' + sec)
    for x in doc.ents:
        if Doc.etype(x) == 'TEXT' and re.match(r'^\d+ OF \d+$', Doc.get(x, '1') or ''):
            doc.set_value(x, '1', '%d OF 10' % sheet)
            doc.set_color(x, 1)


import re


# ---------------------------------------------------------------- drawing helpers
def course_dims(doc, pg, courses):
    """courses: list of (label, y_top, y_bot) in field coords (mid x). Drawn on the left."""
    xd = RL - 0.22
    for lab, yt, yb in courses:
        Yt, Yb = pg.Y(yt), pg.Y(yb)
        for Yv in (Yt, Yb):
            doc.line(RL - 0.04, Yv, xd - 0.05, Yv)
        doc.line(xd, Yt, xd, Yb)
        doc.arrow(xd, (Yt + Yb) / 2, xd, Yt, size=0.05)
        doc.arrow(xd, (Yt + Yb) / 2, xd, Yb, size=0.05)
        h = 0.07 if abs(Yt - Yb) > 0.5 else 0.055
        doc.mtext(xd - 0.05, (Yt + Yb) / 2, lab, h=h, att=6)


def seam(doc, pg, y, ltype=None, layer='0'):
    doc.line(RL, pg.Y(y, 400), RR, pg.Y(y, 1700), layer=layer, ltype=ltype) if False else \
        doc.line(RL, pg.Y(y), RR, pg.Y(y), layer=layer, ltype=ltype)


def screen_row(doc, pg, yt, yb, label, numbers=True, squares=True, opens=(), circles=(), dividers=True,
               pt=(), notes=None, off=0.0):
    Yt, Yb = pg.Y(yt), pg.Y(yb)
    w = (RR - RL) / 12
    o = off / 30.0 * w
    if dividers:
        for k in range(0 if o else 1, 12):
            x = RL + o + k * w
            if RL < x < RR:
                doc.line(x, Yt, x, Yb, layer='GRAY', ltype='HIDDEN2')
    if o and numbers:     # column 1 wraps past 0 deg: repeat its number at the right edge
        doc.mtext((RR + RL + o + 11 * w) / 2, Yt - 0.05, '1', h=LBL, att=2)
    for c in range(1, 13):
        xm = RL + o + (c - 1.5) * w if o else RL + (c - 0.5) * w
        if o and c == 1:
            xm = RL + o / 2
        if numbers:
            doc.mtext(xm, Yt - 0.05, str(c), h=LBL, att=2)
        if c in opens:
            doc.mtext(xm, Yt - 0.17 if Yt - Yb > 0.45 else Yt - 0.14, 'OPEN', h=LBL, att=2, layer='ISSUES')
        if squares:
            if c in circles or (c in opens and squares == 'circle-open'):
                doc.circle(xm, Yb + 0.0405 + 0.035, 0.0405)
            elif c not in opens and (squares is True or c in squares):
                doc.rect(xm - 0.0675, Yb + 0.01, xm + 0.0675, Yb + 0.145)
                doc.circle(xm, Yb + 0.0775, 0.0405)
            elif c in opens:
                doc.circle(xm, Yb + 0.0405 + 0.035, 0.0405)
        if c in pt:
            doc.hatch_rect('PT', xm + 0.08, Yb + 0.02, xm + 0.2, Yb + 0.1)
        if notes and c in notes:
            doc.mtext(xm, (Yt + Yb) / 2 + 0.05, notes[c], h=0.055, att=5)
    # row label on the right
    doc.mtext(RR + 0.06, (Yt + Yb) / 2, label, h=TXT, att=4)


def bar(doc, pg, x, yt, yb, top=True, bot=True, label=None, lpos=None, mt=True, lab_red=False):
    X = pg.X(x, (yt + yb) / 2)
    Yt, Yb = min(pg.Y(yt), RT), max(pg.Y(yb), RB)
    pw, ph = 0.16, 0.07     # weld pad
    y1 = Yt - (ph if top else 0)
    y2 = Yb + (ph if bot else 0)
    doc.line(X, y1, X, y2)
    if top:
        doc.rect(X - pw / 2, Yt - ph, X + pw / 2, Yt)
        if mt:
            doc.hatch_rect('MT', X - pw / 2 - 0.02, Yt - ph - 0.02, X + pw / 2 + 0.02, Yt + 0.0, outline=False)
    if bot:
        doc.rect(X - pw / 2, Yb, X + pw / 2, Yb + ph)
        if mt:
            doc.hatch_rect('MT', X - pw / 2 - 0.02, Yb, X + pw / 2 + 0.02, Yb + ph + 0.02, outline=False)
    if label:
        if lpos:
            lx, ly = pg.P(*lpos)
        else:
            lx, ly = X + 0.05, (Yt + Yb) / 2
        doc.mtext(lx, ly, '{\\C1;%s}' % label if lab_red else label, h=TXT, att=4)


def nozzle(doc, pg, x, y, size, name, layer='0', name_red=False):
    X, Y = pg.P(x, y)
    r = NOZ_R.get(size, 0.06)
    doc.circle(X, Y, r, layer=layer)
    nm = '{\\C1;%s}' % name if name_red else name
    if size < 12:
        doc.mtext(X, Y, '%d"' % size, h=0.06, att=5, layer=layer)
        doc.mtext(X, Y + r + 0.02, nm, h=0.06, att=8, layer=layer)
    else:
        doc.mtext(X, Y, '%s\\P%d"' % (nm, size), h=0.06, att=5, layer=layer)


def note(doc, pg, x, y, s, kind='n', att=1, leader=None, h=TXT):
    X, Y = pg.P(x, y)
    layer, color = '0', None
    if kind == 'u':
        color = 1
    elif kind == 'i':
        layer = 'ISSUES'
    if leader:
        # straight horizontal / vertical leader only: line the note up with the item
        LX, LY = pg.P(*leader)
        if abs(LY - Y) >= abs(LX - X):
            X = LX; att = 8 if Y > LY else 2
            doc.arrow(LX, Y - 0.03 if Y > LY else Y + 0.03, LX, LY, layer=layer, color=color)
        else:
            Y = LY; att = 6 if X < LX else 4
            doc.arrow(X + 0.03 if X < LX else X - 0.03, LY, LX, LY, layer=layer, color=color)
    doc.mtext(X, Y, s, h=h, att=att, layer=layer, color=color)


def issue_box(doc, pg, x1, y1, x2, y2):
    a, b = pg.P(x1, y1), pg.P(x2, y2)
    doc.rect(a[0], a[1], b[0], b[1], layer='ISSUES')


def pt_spot(doc, pg, x, y):
    X, Y = pg.P(x, y)
    doc.hatch_rect('PT', X - 0.05, Y - 0.035, X + 0.05, Y + 0.035)


def mt_box(doc, pg, x1, y1, x2, y2):
    a, b = pg.P(x1, y1), pg.P(x2, y2)
    doc.hatch_rect('MT', a[0], a[1], b[0], b[1])


def ut_dot(doc, pg, x, y):
    X, Y = pg.P(x, y)
    doc.solid_dot(X, Y, 0.0258094539038005, 'UT & NOZZLES')


def legend(doc, items, y=15.80, x0=30.62):
    x = x0
    for it in items:
        if it == 'UT':
            doc.solid_dot(x + 0.05, y, 0.0258094539038005, 'UT & NOZZLES'); t = '= UT INSPECTION LOCATION'
        elif it == 'OBS':
            doc.solid_dot(x + 0.05, y, 0.0258094539038005, 'GRAY'); t = '= OBSTRUCTED UT INSPECTION LOCATION'
        else:
            doc.hatch_rect(it, x, y - 0.0866, x + 0.258, y + 0.0866)
            t = {'MT': '= MT INSPECTION', 'PT': '= PT INSPECTION', 'VACUUM BOX': '= VACUUM BOX INSPECTION',
                 'MFE': '= MFE INSPECTION'}[it]
        tx = x + (0.12 if it in ('UT', 'OBS') else 0.31)
        doc.mtext(tx, y, t, h=0.065, att=4)
        x = tx + len(t) * 0.052 + 0.25


def cloud(doc, pg, pts, kind='i'):
    P = [pg.P(*p) for p in pts]
    doc.pline(P, closed=True, layer='ISSUES' if kind == 'i' else '0', ltype='HIDDEN2')


def new_shell(sheet, section, sec_red=False, external=False):
    doc = Doc(TEMPLATE)

    def extra(e):
        typ = Doc.etype(e)
        t = Doc.get(e, '1')
        xs, ys = pts_of(e)
        if typ == 'LINE' and len(ys) == 2 and abs(ys[0] - 18.863) < 0.01 and abs(ys[1] - 18.863) < 0.01:
            return False          # template course seam
        if typ == 'LINE' and xs and min(xs) > 38.98 and max(ys) < 16.1:
            return False          # 1" scale tick
        if typ == 'TEXT' and t == '1"':
            return False
        return True
    clean_template(doc, extra)
    title_block(doc, sheet, section, sec_red)
    if external:
        swap = {'45%%D': '315%%D', '315%%D': '45%%D', '90%%D': '270%%D', '270%%D': '90%%D',
                '135%%D': '225%%D', '225%%D': '135%%D'}
        for e in doc.ents:
            t = Doc.get(e, '1')
            if Doc.etype(e) == 'TEXT' and t in swap:
                doc.set_value(e, '1', swap[t])
            if Doc.etype(e) == 'MTEXT' and t == 'INSIDE ROLLOUT VIEW OF SHELL':
                doc.set_value(e, '1', 'EXTERNAL ROLLOUT VIEW OF SHELL')
    return doc
