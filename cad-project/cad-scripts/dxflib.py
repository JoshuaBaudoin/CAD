"""Small helper to edit Josh's DXF templates: drop template entities, add new ones."""
import math, re


class Doc:
    def __init__(self, path):
        raw = open(path, 'rb').read()
        self.crlf = b'\r\n' in raw[:200]
        L = raw.decode('cp1252').replace('\r\n', '\n').split('\n')
        i = L.index('ENTITIES')
        j = next(k for k in range(i, len(L)) if L[k] == 'ENDSEC')
        self.head = L[:i + 1]
        self.tail = L[j - 1:]          # '  0', 'ENDSEC', ...
        body = L[i + 1:j - 1]
        # split into entity chunks starting at '  0'
        self.ents = []
        cur = None
        for k in range(0, len(body), 2):
            c, v = body[k], body[k + 1]
            if c.strip() == '0':
                cur = [c, v]
                self.ents.append(cur)
            else:
                cur += [c, v]
        hs = self.head.index('$HANDSEED')
        self.handle = int(self.head[hs + 2], 16) + 0x100
        self.new = []

    # ---------- inspection helpers ----------
    @staticmethod
    def pairs(e):
        return [(e[k].strip(), e[k + 1]) for k in range(0, len(e), 2)]

    @staticmethod
    def get(e, code, default=None):
        for c, v in Doc.pairs(e):
            if c == code:
                return v
        return default

    @staticmethod
    def etype(e):
        return e[1]

    def keep(self, pred):
        self.ents = [e for e in self.ents if pred(e)]

    def set_value(self, e, code, value, nth=0):
        n = 0
        for k in range(0, len(e), 2):
            if e[k].strip() == code:
                if n == nth:
                    e[k + 1] = value
                    return True
                n += 1
        return False

    def set_color(self, e, aci):
        # insert 62 after layer (8)
        for k in range(0, len(e), 2):
            if e[k].strip() == '8':
                e[k + 2:k + 2] = [' 62', '%6d' % aci]
                return

    # ---------- writers ----------
    def h(self):
        self.handle += 1
        return format(self.handle, 'X')

    def _ent(self, typ, layer, sub, color=None, ltype=None):
        out = ['  0', typ, '  5', self.h(), '330', '1F', '100', 'AcDbEntity', '  8', layer]
        if ltype:
            out += ['  6', ltype]
        if color is not None:
            out += [' 62', '%6d' % color]
        out += ['100', sub]
        return out

    def line(self, x1, y1, x2, y2, layer='0', color=None, ltype=None):
        self.new += self._ent('LINE', layer, 'AcDbLine', color, ltype) + [
            ' 10', repr(x1), ' 20', repr(y1), ' 30', '0.0', ' 11', repr(x2), ' 21', repr(y2), ' 31', '0.0']

    def pline(self, pts, closed=False, layer='0', color=None, ltype=None):
        out = self._ent('LWPOLYLINE', layer, 'AcDbPolyline', color, ltype) + [
            ' 90', '%9d' % len(pts), ' 70', '%6d' % (1 if closed else 0), ' 43', '0.0']
        for x, y in pts:
            out += [' 10', repr(x), ' 20', repr(y)]
        self.new += out

    def rect(self, x1, y1, x2, y2, **kw):
        self.pline([(x1, y1), (x2, y1), (x2, y2), (x1, y2)], closed=True, **kw)

    def circle(self, x, y, r, layer='0', color=None, ltype=None):
        self.new += self._ent('CIRCLE', layer, 'AcDbCircle', color, ltype) + [
            ' 10', repr(x), ' 20', repr(y), ' 30', '0.0', ' 40', repr(r)]

    def arc(self, x, y, r, a1, a2, layer='0', color=None, ltype=None):
        self.new += self._ent('CIRCLE' if False else 'ARC', layer, 'AcDbCircle', color, ltype) + [
            ' 10', repr(x), ' 20', repr(y), ' 30', '0.0', ' 40', repr(r), '100', 'AcDbArc',
            ' 50', repr(a1), ' 51', repr(a2)]

    def mtext(self, x, y, s, h=0.0625, att=1, layer='0', color=None, style='ROMANS', rot=None):
        out = self._ent('MTEXT', layer, 'AcDbMText', color) + [
            ' 10', repr(x), ' 20', repr(y), ' 30', '0.0', ' 40', repr(h), ' 41', '0.0', ' 46', '0.0',
            ' 71', '%6d' % att, ' 72', '     5']
        # long strings must be split in 250-char chunks (code 3 then 1)
        while len(s) > 250:
            out += ['  3', s[:250]]
            s = s[250:]
        out += ['  1', s, '  7', style]
        if rot is not None:
            out += [' 50', repr(rot)]
        out += [' 73', '     1', ' 44', '1.0']
        self.new += out

    # pattern hatches copied from Josh's template legend boxes
    PATTERNS = {
        'MT':  ('ANSI31', 90.0, [(135.0, -0.0220970869120796, -0.0220970869120796)]),
        'PT':  ('ANSI31', 0.0, [(45.0, -0.0220970869120796, 0.0220970869120796)]),
        'VACUUM BOX': ('ANSI37', 0.0, [(45.0, -0.0220970869120796, 0.0220970869120796),
                                       (135.0, -0.0220970869120796, -0.0220970869120796)]),
        'MFE': ('ANSI32', 0.0, [(45.0, -0.0662912607362388, 0.0662912607362388),
                                (45.0, -0.0662912607362388, 0.0662912607362388)]),
    }

    def hatch_rect(self, layer, x1, y1, x2, y2, outline=True):
        name, ang, lines = self.PATTERNS[layer]
        xs, ys = sorted((x1, x2)), sorted((y1, y2))
        x1, x2, y1, y2 = xs[0], xs[1], ys[0], ys[1]
        if outline:
            self.rect(x1, y1, x2, y2, layer=layer)
        pts = [(x1, y2), (x2, y2), (x2, y1), (x1, y1)]
        out = self._ent('HATCH', layer, 'AcDbHatch') + [
            ' 10', '0.0', ' 20', '0.0', ' 30', '0.0', '210', '0.0', '220', '0.0', '230', '1.0',
            '  2', name, ' 70', '     0', ' 71', '     0', ' 91', '        1', ' 92', '        1',
            ' 93', '        4']
        for k in range(4):
            a, b = pts[k], pts[(k + 1) % 4]
            out += [' 72', '     1', ' 10', repr(a[0]), ' 20', repr(a[1]), ' 11', repr(b[0]), ' 21', repr(b[1])]
        out += [' 97', '        0', ' 75', '     0', ' 76', '     1', ' 52', repr(ang), ' 41', '0.25',
                ' 77', '     0', ' 78', '%6d' % len(lines)]
        for i, (a, dx, dy) in enumerate(lines):
            bx = x1 + (0.0441941738 if (name == 'ANSI32' and i == 1) else 0.0)
            out += [' 53', repr(a), ' 43', repr(bx), ' 44', repr(y1), ' 45', repr(dx), ' 46', repr(dy), ' 79', '     0']
        out += [' 98', '        1', ' 10', repr((x1 + x2) / 2), ' 20', repr((y1 + y2) / 2)]
        self.new += out

    def solid_dot(self, x, y, r, layer):
        """Filled circle (UT location symbol)."""
        self.circle(x, y, r, layer=layer)
        out = self._ent('HATCH', layer, 'AcDbHatch') + [
            ' 10', '0.0', ' 20', '0.0', ' 30', '0.0', '210', '0.0', '220', '0.0', '230', '1.0',
            '  2', 'SOLID', ' 70', '     1', ' 71', '     0', ' 91', '        1', ' 92', '        3',
            ' 72', '     1', ' 73', '     1', ' 93', '        2',
            ' 10', repr(x + r), ' 20', repr(y), ' 42', '1.0',
            ' 10', repr(x - r), ' 20', repr(y), ' 42', '1.0',
            ' 97', '        0', ' 75', '     0', ' 76', '     1', ' 98', '        1',
            ' 10', repr(x), ' 20', repr(y),
            '450', '        0', '451', '        0', '460', '0.0', '461', '0.0', '452', '        0',
            '462', '0.0', '453', '        0', '470', '']
        self.new += out

    def _pat_tail(self, layer):
        """Pattern definition matching Josh's legend hatches (scale 0.25)."""
        name, ang, lines = self.PATTERNS[layer]
        out = [' 75', '     0', ' 76', '     1', ' 52', repr(ang), ' 41', '0.25', ' 77', '     0',
               ' 78', '%6d' % len(lines)]
        for i, (a, dx, dy) in enumerate(lines):
            bx = 0.0441941738 if (name == 'ANSI32' and i == 1) else 0.0
            out += [' 53', repr(a), ' 43', repr(bx), ' 44', '0.0', ' 45', repr(dx), ' 46', repr(dy), ' 79', '     0']
        return name, out

    def _hatch_head(self, layer, name, nloops):
        return self._ent('HATCH', layer, 'AcDbHatch') + [
            ' 10', '0.0', ' 20', '0.0', ' 30', '0.0', '210', '0.0', '220', '0.0', '230', '1.0',
            '  2', name, ' 70', '     0', ' 71', '     0', ' 91', '%9d' % nloops]

    @staticmethod
    def _bulge_loop(flag, verts):
        out = [' 92', '%9d' % flag, ' 72', '     1', ' 73', '     1', ' 93', '%9d' % len(verts)]
        for x, y, b in verts:
            out += [' 10', repr(x), ' 20', repr(y), ' 42', repr(b)]
        return out + [' 97', '        0']

    def hatch_ring(self, layer, cx, cy, r_in, r_out):
        """MT/PT ring around a nozzle: hatch between two circles + both circles as solid
        boundary lines on the MT/PT layer (the nozzle circle itself is drawn separately on 0)."""
        self.circle(cx, cy, r_out, layer=layer)
        self.circle(cx, cy, r_in, layer=layer)
        name, tail = self._pat_tail(layer)
        out = self._hatch_head(layer, name, 2)
        out += self._bulge_loop(3, [(cx + r_out, cy, 1.0), (cx - r_out, cy, 1.0)])   # external
        out += self._bulge_loop(2, [(cx + r_in, cy, 1.0), (cx - r_in, cy, 1.0)])     # hole
        out += tail + [' 98', '        1', ' 10', repr(cx + (r_in + r_out) / 2), ' 20', repr(cy)]
        self.new += out

    def hatch_band(self, layer, cx, cy, R, t, a1, a2):
        """MT/PT band along the inside of a head circle, a1->a2 degrees CCW (DXF angles).
        Inner offset arc (R-t) and the two edge lines go on the MT/PT layer; the head
        circle and weld seams are left untouched on layer 0."""
        a1r, a2r = math.radians(a1), math.radians(a2)
        span = (a2 - a1) % 360 or 360
        b = math.tan(math.radians(span) / 4)
        ri = R - t
        po1 = (cx + R * math.cos(a1r), cy + R * math.sin(a1r))
        po2 = (cx + R * math.cos(a2r), cy + R * math.sin(a2r))
        pi1 = (cx + ri * math.cos(a1r), cy + ri * math.sin(a1r))
        pi2 = (cx + ri * math.cos(a2r), cy + ri * math.sin(a2r))
        self.arc(cx, cy, ri, a1 % 360, a2 % 360, layer=layer)
        self.line(*po1, *pi1, layer=layer)
        self.line(*po2, *pi2, layer=layer)
        name, tail = self._pat_tail(layer)
        out = self._hatch_head(layer, name, 1)
        out += self._bulge_loop(3, [(po1[0], po1[1], b), (po2[0], po2[1], 0.0),
                                    (pi2[0], pi2[1], -b), (pi1[0], pi1[1], 0.0)])
        am = math.radians(a1 + span / 2)
        out += tail + [' 98', '        1', ' 10', repr(cx + (R - t / 2) * math.cos(am)),
                       ' 20', repr(cy + (R - t / 2) * math.sin(am))]
        self.new += out

    def arrow(self, x1, y1, x2, y2, layer='0', color=None, size=0.045):
        """Leader from (x1,y1) to tip (x2,y2) with open arrowhead."""
        self.line(x1, y1, x2, y2, layer, color)
        a = math.atan2(y1 - y2, x1 - x2)
        for d in (0.35, -0.35):
            self.line(x2, y2, x2 + size * math.cos(a + d), y2 + size * math.sin(a + d), layer, color)

    def save(self, path):
        hs = self.head.index('$HANDSEED')
        self.head[hs + 2] = format(self.handle + 1, 'X')
        body = []
        for e in self.ents:
            body += e
        L = self.head + body + self.new + self.tail
        txt = '\n'.join(L)
        if self.crlf:
            txt = txt.replace('\n', '\r\n')
        txt = ''.join(c if ord(c) < 128 else '\\U+%04X' % ord(c) for c in txt)
        open(path, 'wb').write(txt.encode('ascii'))


def pts_of(e):
    """All 10/20 style coordinates of an entity chunk (rough)."""
    P = Doc.pairs(e)
    xs, ys = [], []
    for c, v in P:
        if c in ('10', '11'):
            try: xs.append(float(v))
            except ValueError: pass
        if c in ('20', '21'):
            try: ys.append(float(v))
            except ValueError: pass
    return xs, ys
