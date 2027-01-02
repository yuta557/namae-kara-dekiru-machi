#!/usr/bin/env python3
"""[lmfix] small repairs at the landmarks, from the user's review of 全部の要素:
  the school: the yard reaches its plot's edge (a 1 cm line of grass showed along the street and the sides); the gate pillars stand wholly on it
  the shopping street: its floor reaches the plot's front and back edge (the same line)
  winter: the shared white planters (the hospital's two beds, the library's) are planted with the winter violas the other landmarks have; winter flowers round the zoo's topiary, in the shops' planters and on the lookout's shrubs
  the park: the swings stop short of the tree in front of them; nobody stands where they swing
  nobody walks over the flower beds of the stadium, the park and the city hall
  the open-air stage: its ground level with the lawn round it
  the hospital: cars only in the back row; the windsock on a hoop held off its pole, and a tap on it makes it fill and wave
  python3 fix_lmfix.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
# the school
r("add(new THREE.BoxGeometry(1.98,.02,1.98),'#ecd5ab',0,.01,0,{},false);", "/* [lmfix] to the plot's edge and 1 mm over it, so no line of grass shows */add(new THREE.BoxGeometry(2.002,.02,2.002),'#ecd5ab',0,.01,0,{},false);")
r("[-.26,.26].forEach(px=>{add(new THREE.BoxGeometry(.07,.24,.07),'#ddd7cb',px,.12,fzz);add(new THREE.BoxGeometry(.09,.02,.09),'#9d968a',px,.25,fzz)});",
  "/* [lmfix] the gate's pillars stand wholly on the yard, the fence's rails ending in their sides */[-.26,.26].forEach(px=>{add(new THREE.BoxGeometry(.07,.24,.07),'#ddd7cb',px,.12,.95);add(new THREE.BoxGeometry(.09,.02,.09),'#9d968a',px,.25,.95)});")
# the shopping street
r("/* [arcadeslab] the slab runs 1 cm past the gate posts' feet at both ends */B(1.92,.03,1.98,", "/* [arcadeslab] the slab runs past the gate posts' feet at both ends, to the plot's edge ([lmfix] and 1 mm over it, so no line of grass shows) */B(1.92,.03,2.002,")
# winter beds
r("  const bedM=(w,d,shape='box',h=.055)=>{const key=", "  const bedM=(w,d,shape='box',h=.055)=>{if(WINTER&&shape==='box'){/* [lmfix] in winter a rim of four walls, winter flowers in its soil ([winterbloom]) */const g=new THREE.Group();\n      g.add(bedT.wb((bw,bh,bd,c,x,y,z)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat(c,{roughness:.8}));m.position.set(x,y+bh/2,z);m.castShadow=m.receiveShadow=true;g.add(m)},'#f2efe9',0,0,0,w,d,h,.014,.014,'box'));g.userData.bed=1;return g}\n    const key=")
r("          if(!winter)for(let k=0;k<18;k++){const a=k/18*6.283,px=fx+Math.cos(a)*.138,pz=fz+Math.sin(a)*.138;add(SPH(.017,8,6).scale(1,.55,1),'#3f8a3e',px,.087,pz,{flatShading:true});add(SPH(.012,8,6).scale(1,.5,1),['#e8506a','#f29bb0','#f7f3ee'][k%3],px,.094,pz,{flatShading:true})}",
  "          for(let k=0;k<18;k++){const a=k/18*6.283,px=fx+Math.cos(a)*.138,pz=fz+Math.sin(a)*.138,m=[add(SPH(.017,8,6).scale(1,.55,1),winter?'#4a7a3f':'#3f8a3e',px,.087,pz,{flatShading:true}),add(SPH(.012,8,6).scale(1,.5,1),winter?['#f7cf2e','#fbf7ee','#5b3f9e'][k%3]/* [lmfix] winter violas */:['#e8506a','#f29bb0','#f7f3ee'][k%3],px,.094,pz,{flatShading:true})];m.forEach(o=>{if(winter)o.userData.nosnow=1})}")
r("if(!winter)for(let k=0;k<5;k++)PI(p,.0045,pick(gq,['#f49ab8','#ffffff','#f4c542']),", "for(let k=0;k<5;k++)PI(p,winter?.006:.0045,winter?['#f7cf2e','#fbf7ee','#5b3f9e','#f39a2b'][k%4]/* [lmfix] winter violas */:pick(gq,['#f49ab8','#ffffff','#f4c542']),")
r("if(rose&&!winter)add(SPH(.012,6,5),q%2?'#e0466a':'#f39ab4',bx+.01,.115,z+.01)", "if(rose)add(SPH(.012,6,5),winter?'#c81f3c'/* [lmfix] winter camellias */:q%2?'#e0466a':'#f39ab4',bx+.01,.115,z+.01).userData.nosnow=1")
# the hospital
r("[.24,.46,0,['','#9aa3ad','#f2f2f2','#3f6fb5','']]].forEach(", "[.24,.46,0,['','','','','']]/* [lmfix] cars in the back row only */].forEach(")
r("add(new THREE.CylinderGeometry(.005,.006,.2,6),'#c9ced3',wx,hy+.1,wz);const ws=new THREE.Group();ws.position.set(wx,hy+.19,wz);g.add(ws);",
  "add(new THREE.CylinderGeometry(.005,.006,.215,8),'#c9ced3',wx,hy+.1075,wz);const ws=new THREE.Group();ws.position.set(wx,hy+.18,wz);g.add(ws);\n            /* [lmfix] it turns on a sleeve round the pole; two arms hold its mouth's hoop off the pole */{const A=(ge,x,y)=>{const m=new THREE.Mesh(ge,mat('#8a9199'));m.position.set(x,y,0);m.castShadow=true;ws.add(m)};A(new THREE.CylinderGeometry(.0085,.0085,.056,10),0,0);A(new THREE.TorusGeometry(.0225,.0024,6,20).rotateY(Math.PI/2),.03,0);[-1,1].forEach(e=>A(new THREE.BoxGeometry(.03,.0036,.0036),.015,e*.0225))}")
r("m.position.x=.018+s*.03;ws.add(m)}", "m.position.x=.045+s*.03;m.userData.sk=1;ws.add(m)}ws.userData.wsock=1;")
r("    function rxJet(jt){", """    /* [lmfix] the hospital's windsock: a gust fills it, it lifts to the level and a wave runs down it, growing toward its end */
    function rxSock(ws){const M=ws.children.filter(m=>m.userData.sk),B0=M.map(m=>m.userData.p0||(m.userData.p0=m.geometry.attributes.position.array.slice())),
      put=(e,t)=>{M.forEach((m,k)=>{const P=m.geometry.attributes.position,B=B0[k];for(let i=0;i<P.count;i++){const u=(B[i*3]+m.position.x-.03)/.12,w=e*.03*u*(.35+.65*u);P.setY(i,B[i*3+1]+w*Math.sin(5*u-13*t));P.setZ(i,B[i*3+2]+w*.8*Math.sin(4.2*u-9.3*t+1))}P.needsUpdate=true;m.geometry.computeVertexNormals()});rx(ws,'rotation','z',.15*e);rx(ws,'rotation','y',e*.16*Math.sin(t*3.1))};
      rxGo(ws,()=>({c:rxEase(a=>rxBump(a,0,.5,3.6,5.4),5.4,5.4),f(dt,n){const on=this.c.step(dt,n);put(on?this.c.c:0,n/1000);return on},end(){put(0,0)}}),e=>e.c.go(performance.now()))}
    function rxJet(jt){""")
r("      if(k==='castle'){const F=[];top&&top.traverse(", "      if(k==='hospital'){let ws=null;top&&top.traverse(o=>{if(o.userData.wsock)ws=o});if(ws&&rxWP(ws).distanceTo(lp)<.22){rxSock(ws);return {bb:rxBB([ws])}}}\n      if(k==='castle'){const F=[];top&&top.traverse(")
# the park
r("kick(Math.min(1.2,Math.hypot(e.s.x,e.s.v/w)+.3))", "kick(Math.min(o.userData.swing===1?.55/* [lmfix] the park landmark's seats: short of the tree in front of them */:1.2,Math.hypot(e.s.x,e.s.v/w)+.3))")
r("one in front of the swings (outside the swinging seat's reach) */", "one beside the swings ([lmfix] off the ground the seats swing over) */")
r("[[.14,-.2,.42,-.5],[.34,-.22,.42,-.5]]", "[[.115,-.17,.42,-.5],[.125,-.36,.42,-.5]]")
# nobody walks over a flower bed: the low planters that lacked the walkers' no-step mark ([libhedge])
r("f.wb=wbRim;", "f.wb=(B,...a)=>wbRim((...b)=>{const m=B(...b);if(m&&m.userData)m.userData.nostep=1/* [lmfix] nobody steps onto it */;return m},...a);")
r("B(w,.04,.075,'#e3e1de',px,Y0,pz);B(w-.016,.022,.06,SC.plg,px,Y0+.04,pz,{},false);", "[B(w,.04,.075,'#e3e1de',px,Y0,pz),B(w-.016,.022,.06,SC.plg,px,Y0+.04,pz,{},false)].forEach(m=>{m.userData.nostep=1})/* [lmfix] nobody steps onto it */;")
r("B(w,.04,d,PC.box,x,GL-.004,z);B(w-.024,.006,d-.024,'#7a5a3e',x,GL+.036,z,{},false);", "[B(w,.04,d,PC.box,x,GL-.004,z),B(w-.024,.006,d-.024,'#7a5a3e',x,GL+.036,z,{},false)].forEach(m=>{m.userData.nostep=1})/* [lmfix] nobody steps onto it */;")
r("[[0,1],[0,-1],[1,0],[-1,0]].forEach(([e,f])=>B(e?.02:sq,.04,e?sq-.04:.02,kerb,px+e*(sq/2-.01),.02,pz+f*(sq/2-.01)));B(sq-.04,.042,sq-.04,lawn(px,pz),px,.02,pz,{},false)}", "[[0,1],[0,-1],[1,0],[-1,0]].forEach(([e,f])=>{B(e?.02:sq,.04,e?sq-.04:.02,kerb,px+e*(sq/2-.01),.02,pz+f*(sq/2-.01)).userData.nostep=1});B(sq-.04,.042,sq-.04,lawn(px,pz),px,.02,pz,{},false).userData.nostep=1}")
# the open-air stage: its ground let into the lawn round it, as the zoo's is
r("LFL={hall:.02,", "LFL={stage:.03,hall:.02,")
r("B(1.92,.03,1.92,winter?'#eef2f6':mix(grass,'#c9b98f',.35),0,0,0,{},false);", "B(1.92,.03,1.92,winter?'#eef2f6':mix(grass,'#c9b98f',.35),0,0,0,{},false);lawnRing(x,y,z,face,S,.96,.03);")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
