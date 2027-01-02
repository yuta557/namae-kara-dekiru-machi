#!/usr/bin/env python3
"""The clock tower: real windows, and no black jaggies round the dial.

Review: 「窓の部分をくぼませたいのと、窓っぽくしたい」「縁の黒いギザギザってなくせない？」
Windows: each was a blue board standing out from a white one. Now the wall has an opening, the glass lies .026 back in it behind a white sash with glazing bars, with a trim round it and a sill below.
  --variant 1: square-headed   --variant 2: round-headed   --variant 3: square-headed, the glass in one sheet (no glazing bars)
Door: it had two canopies, one over the other; the lower is gone.
Dial: its picture was clear (black) outside the gold ring, and that came through at the disc's edge; the gold now goes on past it.
  python3 fix_clockwin.py --variant N --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--variant', type=int, default=1, choices=[1, 2, 3]); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
r("box(.56,sh,.56,x,s0,z,st);[[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>box(.09,sh,.09,x+a*.28,s0,z+b*.28,tr));",
  "box(.49,sh,.49,x,s0,z,st)/* the core; the walls with their openings stand round it */;[[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>box(.09,sh,.09,x+a*.28,s0,z+b*.28,tr));")
r("{const ry=Math.atan2(fn[0],fn[1]),dx=fn[0],dz=fn[1],px=-dz,pz=dx;box(.26,.025,.09,x+dx*.33,s0+.38,z+dz*.33,'#8a5a3a',{},ry)}", "")
i = t.index("[[1,0],[-1,0],[0,1],[0,-1]].forEach(n=>{for(let f=0;f<2;f++){if(!f&&n[0]===fn[0]&&n[1]===fn[1])continue;const yy=s0+.22+f*.5"); j = t.index("box(.66,.07,.66,x,s0+sh,z,tr);", i)
old = t[i:j]
if t.count(old) != 1 or len(old) > 600: sys.exit('windows')
head = "r=0" if a.variant != 2 else "r=w/2"
hole = "p.lineTo(w/2,b+h);p.lineTo(-w/2,b+h)" if a.variant != 2 else "p.lineTo(w/2,b+h-w/2);p.absarc(0,b+h-w/2,w/2,0,Math.PI,false)"
bars = "" if a.variant == 3 else "[[.007,.25,0,0],[.11,.007,0,.083],[.11,.007,0,.166]]" if a.variant != 2 else "[[.007,.25,0,0],[.11,.007,0,.095],[.11,.007,0,.19]]"
new = ("""/* the walls, .035 thick, with an opening for each window (two to a side, one over the door); in it the glass, .026 back, behind a white sash with glazing bars; a trim round it and a sill below.
           Every part is sunk a little into the one behind it, so no two share a plane */
        {const op=(p,w,h,b)=>{p.moveTo(-w/2,b);p.lineTo(w/2,b);%s;p.closePath();return p};
          [[1,0],[-1,0],[0,1],[0,-1]].forEach(n=>{const ry=Math.atan2(n[0],n[1]),B=n[0]===fn[0]&&n[1]===fn[1]?[.74]:[.24,.74],
              ex=(s,o,d,c)=>put(TR(new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:false,curveSegments:10}).translate(0,0,o),x,s0,z,ry),c),
              bx=(w,h,d,v,o,c,m={})=>box(w,h,d,x+n[0]*(o+d/2),s0+v,z+n[1]*(o+d/2),c,m,ry),
              ring=(w,h,b,e,g)=>{const s=op(new THREE.Shape(),w+2*e,h+2*e,b-e);s.holes.push(op(new THREE.Path(),w+2*g,h+2*g,b-g));return s};
            const wall=new THREE.Shape();wall.moveTo(-.28,0);wall.lineTo(.28,0);wall.lineTo(.28,sh);wall.lineTo(-.28,sh);wall.closePath();B.forEach(b=>wall.holes.push(op(new THREE.Path(),.11,.25,b)));ex(wall,.245,.035,st);
            B.forEach(b=>{bx(.12,.26,.014,b-.005,.24,lit?winLit:'#4f86c6',lit?emis:{roughness:.3});ex(ring(.11,.25,b,.002,-.01),.25,.013,tr);%s
              ex(ring(.11,.25,b,.026,.003),.275,.018,tr);bx(.18,.02,.05,b-.021,.27,tr)})})}
        """ % (hole, bars and bars + ".forEach(([w,h,u,v])=>bx(w,h,.011,b+v,.25,tr));"))
if a.variant == 3: new = new.replace("a white sash with glazing bars", "a white sash")
t = t[:i] + new + t[j:]
x = "const g=c.getContext('2d');\n    g.fillStyle='#c9a2"
k = t.index('function clockTex'); k = t.index("g.fillStyle='", k); e = t.index(';', k) + 1
t = t[:e] + "g.fillRect(0,0,256,256);/* the gold goes on past the ring: clear, it was black, and came through at the disc's edge */" + t[e:]
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
