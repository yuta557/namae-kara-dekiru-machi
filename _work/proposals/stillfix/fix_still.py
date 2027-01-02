#!/usr/bin/env python3
"""[still] in the town's making these stand there from the start, as the ground does: the city hall's fountain and its hedge beds, the clock tower's steps, the hospital's hedges, kerbs and ways in, and every painted line (parking bays). The hospital's ambulance appears with the other cars.
  python3 fix_still.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
r("        const bs=[];o.traverse(c=>{if(sat(c))bs.push(c)});if(!bs.length)return;",
  "        /* [still] and what its builder marked (rvStill): there from the start */{const st=[];o.traverse(c=>{if(c.userData.rvStill)st.push(c)});st.forEach(out)}\n        const bs=[];o.traverse(c=>{if(sat(c))bs.push(c)});if(!bs.length)return;")
# the city hall
r("          const fountain=(fx,fz,R=.14)=>{", "          /* [still] what f adds to the plot is there from the start of the town's making, as its paving is */const still=f=>{const n=g.children.length;f();g.children.slice(n).forEach(c=>{c.userData.rvStill=1})};\n          const fountain=(fx,fz,R=.14)=>still(()=>{")
r("jt.scale.set(1,u,1);jt.position.y=.07+.075*u})}};", "jt.scale.set(1,u,1);jt.position.y=.07+.075*u})}});")
r("          const planterHedge=(x0,x1,pz,d=.09,lo=false)=>{const L=x1-x0,", "          const planterHedge=(x0,x1,pz,d=.09,lo=false)=>still(()=>{const L=x1-x0,")
r("m.position.set((x0+x1)/2,.02+kh,pz);g.add(m)};", "m.position.set((x0+x1)/2,.02+kh,pz);g.add(m)});")
r("the hedge along it */{const p0=PX0,p1=.596,", "the hedge along it */still(()=>{const p0=PX0,p1=.596,")
r("m.position.set(cx,.054,cz);g.add(m)}\n          /* the strip between the drive", "m.position.set(cx,.054,cz);g.add(m)});\n          /* the strip between the drive")
r("else[.2,.36,.52].forEach(pz=>{const m=hedgeM(.1,.05,.06);m.position.set(cx,.054,pz);g.add(m)})/* three", "else still(()=>[.2,.36,.52].forEach(pz=>{const m=hedgeM(.1,.05,.06);m.position.set(cx,.054,pz);g.add(m)}))/* three")
# the clock tower
r("      if(st>.001)for(let i=0;i<n;i++){const hh=st*(n-i)/n;Bx(w+.14,hh,.065,0,so+.065*(i+.5),y-st,mix(sc,'#ffffff',i%2?.12:0),{},true)}\n",
  "      if(st>.001){const r0=RVT;if(o.still)RVT=1;/* [still] steps that are there from the start of the town's making */for(let i=0;i<n;i++){const hh=st*(n-i)/n;Bx(w+.14,hh,.065,0,so+.065*(i+.5),y-st,mix(sc,'#ffffff',i%2?.12:0),{},true)}RVT=r0}\n")
r("{w:.17,h:.34,steps:.22,so:.16,", "{w:.17,h:.34,steps:.22,still:1,so:.16,")
# painted lines and thin paving of any landmark (a car park's bays, the wedges over a dropped kerb)
r("return b.max.y<=g1+.07&&Math.max(b.max.x-b.min.x,b.max.z-b.min.z)>=.3}).forEach(out);", "const L=Math.max(b.max.x-b.min.x,b.max.z-b.min.z);return b.max.y<=g1+.07&&(L>=.3||L>=.1&&b.max.y-b.min.y<=.008/* [still] a painted line, thin paving */)}).forEach(out);")
# the hospital
r("          {const PZ=1,FD=lgWay(curRef),PE=PZ+(FD||0),kb='#dcdcd8'/* the street's kerb */", "          /* [still] what f adds, but for the cars, is there from the start of the town's making */const still=f=>{const n=g.children.length;f();g.children.slice(n).forEach(c=>{if(!c.userData.rvCar)c.userData.rvStill=1})};\n          {const PZ=1,FD=lgWay(curRef),PE=PZ+(FD||0),kb='#dcdcd8'/* the street's kerb */")
r("            B(.04,.02,PE-.89,kb,.30,.02,(.89+PE)/2);{B(.38,.04,.11,kb,.51,.02,.945);const m=hedgeM(.36,.06,.07);m.position.set(.51,.05,.945);g.add(m)}", "            still(()=>{B(.04,.02,PE-.89,kb,.30,.02,(.89+PE)/2);B(.38,.04,.11,kb,.51,.02,.945);const m=hedgeM(.36,.06,.07);m.position.set(.51,.05,.945);g.add(m)});")
r("if(FD)B(.08,.02,FD,kb,.96,.02,PZ+FD/2)/*", "if(FD)still(()=>B(.08,.02,FD,kb,.96,.02,PZ+FD/2))/*")
r("box(-.95,-.25,.97)/* the front hedge at its full length", "still(()=>box(-.95,-.25,.97))/* the front hedge at its full length")
r("nose to the street */;g.add(amb);", "nose to the street */;amb.userData.rvPop=1/* [still] it appears with the parked cars */;g.add(amb);")
r("if(o.userData.person||o.userData.rvCar)pops.push({o,", "if(o.userData.person||o.userData.rvCar||o.userData.rvPop)pops.push({o,")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
