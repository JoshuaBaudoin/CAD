import sys, math, re
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Polygon

src, out = sys.argv[1], sys.argv[2]
xl = (30.4, 40.2); yl = (15.0, 22.6)
if len(sys.argv) > 3:
    xl = tuple(map(float, sys.argv[3:5])); yl = tuple(map(float, sys.argv[5:7]))
L = open(src, encoding='cp1252').read().replace('\r\n', '\n').split('\n')
i = L.index('ENTITIES'); j = next(k for k in range(i, len(L)) if L[k] == 'ENDSEC')
pairs = [(L[k].strip(), L[k + 1]) for k in range(i + 1, j - 1, 2)]
ents = []; cur = None
for c, v in pairs:
    if c == '0':
        cur = [v, []]; ents.append(cur)
    elif cur: cur[1].append((c, v))
LC = {'ISSUES': 'red', 'UT & NOZZLES': 'tab:blue', 'PT': 'orange', 'MT': 'purple', 'GRAY': 'gray', 'BORDER': 'teal'}
W = 16
fig, ax = plt.subplots(figsize=(W, W * (yl[1] - yl[0]) / (xl[1] - xl[0])), dpi=100)
ppu = W * 72 / (xl[1] - xl[0])
for t, g in ents:
    d = {}
    for c, v in g: d.setdefault(c, v)
    lay = d.get('8', '0'); col = LC.get(lay, 'k')
    if d.get('62', '').strip() == '1': col = 'red'
    ls = '--' if d.get('6') else '-'
    if t == 'LINE':
        ax.plot([float(d['10']), float(d['11'])], [float(d['20']), float(d['21'])], color=col, ls=ls, lw=0.6)
    elif t == 'LWPOLYLINE':
        pts = []
        for c, v in g:
            if c == '10': pts.append([float(v)])
            elif c == '20': pts[-1].append(float(v))
        if d.get('70', '0').strip() in ('1', '129'): pts.append(pts[0])
        if len(pts) > 1: ax.plot(*zip(*pts), color=col, ls=ls, lw=0.6)
    elif t == 'CIRCLE':
        ax.add_patch(Circle((float(d['10']), float(d['20'])), float(d['40']), fill=False, ec=col, lw=0.6, ls=ls))
    elif t == 'ARC':
        r = float(d['40'])
        ax.add_patch(Arc((float(d['10']), float(d['20'])), 2 * r, 2 * r, theta1=float(d['50']), theta2=float(d['51']), ec=col, lw=0.6))
    elif t == 'HATCH':
        xs = [float(v) for c, v in g if c == '10'][1:]; ys = [float(v) for c, v in g if c == '20'][1:]
        pts = [(x, y) for x, y in zip(xs, ys) if y > 10]
        if d.get('2') == 'SOLID':
            if pts: ax.add_patch(Circle(pts[0], 0.026, color=col))
        elif len(pts) > 2:
            ax.add_patch(Polygon(pts, closed=True, fc=col, alpha=0.35, ec='none', hatch='////'))
    elif t in ('MTEXT', 'TEXT'):
        s = ''.join(v for c, v in g if c in ('3',)) + d.get('1', '')
        red = '\\C1;' in s
        s = re.sub(r'\{\\C\d+;', '', s).replace('}', '').replace('\\P', '\n').replace('%%D', '°')
        s = re.sub(r'\\p[^;]*;', '', s)
        h = float(d['40']); fs = h * ppu / 0.72
        if t == 'MTEXT':
            a = int(d.get('71', '1').strip())
            ha = ['left', 'center', 'right'][(a - 1) % 3]; va = ['top', 'center', 'bottom'][(a - 1) // 3]
        else:
            ha, va = 'left', 'bottom'
        ax.text(float(d['10']), float(d['20']), s, fontsize=fs, ha=ha, va=va, color='red' if red else col,
                family='DejaVu Sans', linespacing=1.15)
ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect('equal'); ax.axis('off')
plt.savefig(out, bbox_inches='tight')
