#!/usr/bin/env python3
"""[hallseam] the city hall's way in: no step or line across it at the plot's edge.
The asphalt and its two kerbs were one piece inside the plot and another (sloping, its top 1.5 mm lower) from the plot's edge on; they now run on in one piece to the street's pavement,
where the ramp over the dropped kerb starts at their own height.
  python3 fix_hallseam.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
r("asph(PX0,PX1,PZ0,.86);asph(.596,PX1,.86,.9888)/* [hallfix] an L: the bays and their aisle, then the way in from the street */;",
  "/* [hallseam] how far the way in runs: across the forecourt to the street's pavement, in one piece */const FD=lgWay(curRef),PE=FD===null?.9888:1+FD;\n          asph(PX0,PX1,PZ0,.86);asph(.596,.604,.86,.895);asph(.604,PX1,.86,PE)/* its left side inside the kerb (.596-.62), never in the plane of the kerb's own side, where the two flickered */;/* [hallfix] an L: the bays and their aisle, then the way in from the street */")
r("B(.024,.029,.986-z0,'#dcdcd8',k0+.012,.015,(z0+.986)/2,{},false))", "{const z1=FD?PE+.003:.986;B(.024,.029,z1-z0,'#dcdcd8',k0+.012,.015,(z0+z1)/2,{},false)})")
# the paving's narrow strip past the right kerb stopped short at the plot's edge (a notch beside the kerb): it runs on with it
r("/* to the plot's edge, where the street's driveway into it starts */;", "/* to the plot's edge, where the street's driveway into it starts */;if(FD)B(.035,.002,PE-.006-PZ0,pave,.9815,.02,(PZ0+PE-.006)/2,{},false);/* [hallseam] the paving past the right kerb runs on beside it to the pavement, in one piece */")
r("const kz=sp.k||.003,v0=S/2-kz,h0=top-.0015,hk=fore?.004:h0;", "const hl=R.lm==='hall'/* [hallseam] it lays its own asphalt and kerbs up to the pavement: here only the ramp over the dropped kerb, from that height */,kz=sp.k||.003,v0=hl?vr-.002:S/2-kz,h0=hl?top:top-.0015,hk=fore?.004:h0;")
r("const own=R.lm==='hall'?mat(asph", "const own=hl?mat(asph")
r("if(fore)ramp(u0-.0065", "if(fore&&!hl)ramp(u0-.0065")
r("ramp(u0-.004,u1+.004,fore?vr:v0,", "ramp(u0-.004,u1+.004,fore&&!hl?vr:v0,")
r("          if(fore)[[u0-.024,u0],[u1,u1+.024]]", "          if(fore&&!hl)[[u0-.024,u0],[u1,u1+.024]]")
# the three hedges stood 1.75 cm in front of the middle of their bed: now in its middle (they are already in the middle from side to side)
r("m.position.set(cx,.054,.93);g.add(m)}", "m.position.set(cx,.054,cz);g.add(m)}")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
