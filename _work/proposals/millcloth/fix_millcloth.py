#!/usr/bin/env python3
"""The windmill's sails: the white cloth joins the brown arm and ends level with it.

Review: 「白いところがちゃんと茶色の所に繋がってない」「ここをそろえてみて」
The cloth began 5 mm beside the arm, and the arm stuck out 4.5 cm past the cloth's end. The cloth now starts 7 mm inside the arm's side and ends level with it, its four battens evenly spaced on it.
Apply after millbatten/fix_millbatten.py.
  python3 fix_millcloth.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, re, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
r("new THREE.BoxGeometry(.24,.78,.015).translate(.15,.62,.02)", "new THREE.BoxGeometry(.252,.8247,.015).translate(.144,.64235,.02)/* from inside the arm's side (.025) out to .27, its end level with the arm's (1.055; .3 mm short, so the two ends share no plane) */")
m = re.findall(r"translate\(([^()]*),\.3\+m\*\.2,([^()]*)\)", t)
if len(m) != 1: sys.exit('battens x%d' % len(m))
t = t.replace("translate(%s,.3+m*.2,%s)" % m[0], "translate(%s,.342+m*.2,%s)" % m[0])
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
