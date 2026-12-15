import sys, math
from shells import *
from config import TOP_HEAD_TEMPLATE, BOT_HEAD_TEMPLATE

CX, CY, RH = 34.639, 19.066, 3.0055
R = lambda s: '{\\C1;%s}' % s
SWAP = {'45%%D': '315%%D', '315%%D': '45%%D', '90%%D': '270%%D', '270%%D': '90%%D',
        '135%%D': '225%%D', '225%%D': '135%%D'}


def base(path, sheet, title_fix=None, dia=None, flip=True):
    d = Doc(path)
    clean_template(d)
    for e in d.ents:
        t = Doc.get(e, '1') or ''
        typ = Doc.etype(e)
        if typ == 'TEXT' and t in SWAP and flip:
            new = SWAP[t]
            x = float(Doc.get(e, '10'))
            if x < CX:      # keep the label's right end where it was
                x += (len(t) - len(new)) * 0.052
                d.set_value(e, '10', '%.6f' % x)
                if Doc.get(e, '11'):
                    d.set_value(e, '11', '%.6f' % x)
            d.set_value(e, '1', new)
        if typ == 'TEXT' and re.match(r'^\d+ OF \d+$', t):
            d.set_value(e, '1', '%d OF 10' % sheet); d.set_color(e, 1)
        if typ == 'MTEXT' and t.startswith('XX'):
            d.set_value(e, '1', dia)
        if typ == 'MTEXT' and title_fix and t.startswith('22-0018'):
            d.set_value(e, '1', title_fix)
    return d


def head_legend(d, items):
    legend(d, items, y=15.80, x0=30.62)


# ------------------------------------------------------------ top head (field p8)
TOP_TEMPLATE = str(TOP_HEAD_TEMPLATE)   # Josh's Vertical_Vessel_-_Internal_Top_Head_v1r0 (already CCW)
RING = 0.01      # nozzle MT/PT ring: offset each side of the nozzle circle
BAND = 0.1       # head-circle MT/PT band: offset toward the center


def insp_nozzle(d, X, Y, r, insp='PT'):
    """Nozzle circle stays black on layer 0; MT/PT ring 0.01 each side on the MT/PT layer."""
    d.circle(X, Y, r)
    if insp:
        d.hatch_ring(insp, X, Y, r - RING, r + RING)


def top():
    d = Doc(TOP_TEMPLATE)

    def extra(e):
        return Doc.get(e, '8') not in ('MT', 'PT')        # Josh's example MT bands
    clean_template(d, extra)
    vals = {'INT': 'J.B.', '12/2012': '09/2026', '12/25/2012': '09/05/2026',
            'FIRST & LAST NAME': 'E. BENOIT\\PS. WALTHOUR',
            'CLIENT NAME\\PCLIENT LOCATION': 'PHOENIX PAPER\\PWICKLIFFE, KY',
            'EQUIPMENT NUMBER\\PEQUIPMENT NAME\\PEQUIPMENT NAME 2': '22-0018\\PKAMYR DIGESTER\\PTOP HEAD (H2)',
            "XX'\\POUTSIDE DIAMETER": R('11\'-8"') + '\\PINSIDE DIAMETER'}
    for e in d.ents:
        t = Doc.get(e, '1') or ''
        if t in vals:
            d.set_value(e, '1', vals[t])
        if Doc.etype(e) == 'TEXT' and re.match(r'^\d+ OF \d+$', t):
            d.set_value(e, '1', '9 OF 10'); d.set_color(e, 1)
    k = RH / 584.0
    # sketch: internal view looking up, CCW (90 on the left) = same as this template
    P = lambda x, y: (CX + (x - 941) * k, CY - (y - 713) * k)
    insp_nozzle(d, CX, CY, 190 * k, 'PT')                 # inlet nozzle, PT OK
    d.mtext(CX, CY + 0.35, 'INLET NOZZLE', h=TXT, att=5)
    X, Y = P(1055, 520); d.mtext(X + 0.06, Y + 0.06, 'PT OK', h=0.055, att=1)
    for x, y in [(948, 205), (437, 708), (535, 712), (1447, 712), (940, 1222)]:
        X, Y = P(x, y); r = NOZ_R[3]
        insp_nozzle(d, X, Y, r, 'PT')
        d.mtext(X, Y, '3"', h=0.06, att=5)
        d.mtext(X - r - 0.03, Y + r, R('N-?'), h=0.06, att=9)
        d.mtext(X + r + 0.03, Y - r - 0.02, 'PT OK', h=0.055, att=1)
    for x, y, lab in [(945, 160, '2"'), (945, 325, '18"'), (942, 470, '36"')]:
        X, Y = P(x, y); d.solid_dot(X, Y, 0.0258094539038005, 'UT & NOZZLES')
        d.mtext(X + 0.06, Y, lab, h=TXT, att=4)
    for x, y in [(558, 312), (678, 410), (790, 530), (1335, 312), (1240, 378), (1120, 545),
                 (388, 712), (575, 708), (722, 710), (1188, 712), (1335, 712), (1500, 712),
                 (795, 895), (652, 1005), (545, 1102), (940, 965), (940, 1100), (945, 1275)]:
        X, Y = P(x, y); d.solid_dot(X, Y, 0.0258094539038005, 'UT & NOZZLES')
    d.mtext(30.75, 21.95, R('2", 18", 36" = UT DISTANCE FROM\\PSHELL ALONG 0%%D (AS NOTED ON SKETCH)'), h=0.055, att=1)
    head_legend(d, ['PT', 'UT'])
    d.save(OUT + '/22-0018_Top_Head.dxf')


# ------------------------------------------------------------ bottom head (field p9)
def bottom():
    d = base(str(BOT_HEAD_TEMPLATE), 10, title_fix='22-0018\\PKAMYR DIGESTER\\PBOTTOM HEAD (H1)',
             dia=R('17\'-1"') + '\\PINSIDE DIAMETER', flip=False)
    k = RH / 328.0
    P = lambda x, y: (CX - (x - 633) * k, CY - (y - 585) * k)   # sketch is external CCW -> mirror to inside CW
    d.circle(CX, CY, 114 * k)
    d.circle(CX, CY, 60 * k)
    d.mtext(CX, CY, 'OUTLET\\PNOZZLE', h=0.055, att=5)
    for a, b in [((628, 466), (589, 259)), ((661, 480), (736, 279)), ((707, 501), (908, 407)),
                 ((747, 573), (961, 575)), ((739, 627), (945, 704)), ((707, 672), (854, 849)),
                 ((624, 699), (720, 897)), ((592, 696), (490, 875)), ((501, 661), (354, 750)),
                 ((528, 522), (324, 477)), ((579, 480), (434, 327)), ((512, 581), (306, 584))]:
        A, B = P(*a), P(*b)
        # snap to the inner ring and the head circle along the same direction
        ang = math.atan2(B[1] - CY, B[0] - CX)
        r1 = 114 * k
        d.line(CX + r1 * math.cos(ang), CY + r1 * math.sin(ang), CX + RH * math.cos(ang), CY + RH * math.sin(ang))

    def box(x, y, w=0.16, hh=0.10):
        X, Y = P(x, y); d.rect(X - w / 2, Y - hh / 2, X + w / 2, Y + hh / 2, layer='ISSUES'); return X, Y

    for n, (x, y), off in [('R-10', (736, 276), (0.1, 0.12)), ('R-9', (908, 405), (0.1, 0.12)),
                           ('R-7', (307, 579), (-0.1, 0.14)), ('R-8', (945, 670), (0.1, -0.12)),
                           ('R-11', (528, 562), (-0.1, 0.12)), ('R-12', (405, 608), (-0.1, -0.12))]:
        X, Y = box(x, y)
        d.mtext(X, Y + 0.07, n + ' EXPOSED\\PCARBON', h=0.05, att=8, layer='ISSUES')
    X, Y = P(651, 533)
    # R-13: note level with the outlet bore, horizontal leader through the open sector
    ro, yl = 60 * k, CY + 0.25
    d.mtext(CX - 114 * k - 0.04, yl, 'R-13 EXPOSED CARBON RESIDUE\\PHEAVY AT OUTLET BORE', h=0.045, att=6, layer='ISSUES')
    d.arrow(CX - 114 * k - 0.02, yl, CX - math.sqrt(ro * ro - 0.25 ** 2), yl, layer='ISSUES', size=0.035)
    d.mtext(30.62, 16.12, 'R-14: SCRAPER ARM: LINEAR INDICATION NOTED', h=TXT, att=4, layer='ISSUES')
    d.mtext(CX, CY - 0.25, R('3 REPAIRS'), h=0.055, att=2, layer='ISSUES')
    for x, y, lab in [(881, 640, '28"x5"'), (661, 715, '')]:
        X, Y = P(x, y)
        d.rect(X - 0.12, Y - 0.05, X + 0.12, Y + 0.05)
        d.mtext(X, Y + 0.08, R('PREVIOUS REPAIR ' + lab).replace(' }', '}'), h=0.05, att=8)
    for x, y, lab in [(584, 439, '4" PT OK'), (779, 522, 'PT OK'), (466, 643, 'PT OK')]:
        X, Y = P(x, y); insp_nozzle(d, X, Y, NOZ_R[4] if lab.startswith('4') else NOZ_R[2], 'PT')
        d.mtext(X + 0.11, Y, lab, h=0.055, att=4)
    X, Y = P(496, 469); insp_nozzle(d, X, Y, NOZ_R[3], 'PT'); d.mtext(X + 0.1, Y, R('3" PT'), h=0.055, att=4)
    X, Y = P(517, 656); d.mtext(X + 0.05, Y - 0.1, 'CR .110" AT HEAT\\PAFFECTED ZONE', h=0.055, att=1)
    for (x, y), s in [((420, 430), 'PITS .100" RW-1.500"'), ((640, 410), 'PIT .125" RW-1.500"'),
                      ((870, 895), 'PITS .130" RW-1.500"')]:
        X, Y = P(x, y); d.mtext(X, Y, s, h=0.055, att=5)
    d.mtext(30.75, 21.95, '*SCATTERED PITS/MECHANICAL DAMAGE\\P THROUGHOUT BOTTOM HEAD\\P*' + R('EXCESSIVE'), h=TXT, att=1)
    head_legend(d, ['PT'])
    d.save(OUT + '/22-0018_Bottom_Head.dxf')


if __name__ == '__main__':
    top(); bottom(); print('ok')
