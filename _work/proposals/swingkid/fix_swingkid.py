#!/usr/bin/env python3
"""[swingkid] by day a child swings on the blue swing of the park landmark (the small park's child, its parts and pose now shared: kidF); a tap pushes it higher, up to just short of the tree in front.
The seats and chains are as narrow as a child needs. Nobody on it at night or while it snows. Apply after fix_lmfix.py.
  python3 fix_swingkid.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
# the child's parts and pose, out of the small park into a maker both parks use
A = "        /* a child about 1.1 m tall (hips 35 cm up standing); its parts are placed each frame in its group's frame */\n"
Z = "        /* the hands with the arms hanging, swung forward by a"
if t.count(A) != 1 or t.count(Z) != 1: sys.exit('anchor: the child')
i, j = t.index(A), t.index(Z)
body = t[i:j]
t = t[:i] + "        /* [swingkid] */{kid,seg,ik,shd,pose}=kidF(KR,T),\n" + t[j:]
body = body.rstrip().rstrip(',').replace("        kid=col=>", "        const kid=col=>", 1)
r("  const PGC=new Map(),pG=", "  /* [swingkid] the children who play in the parks: kid(colour) makes one, its choices drawn from KR; pose places it */\n  const kidF=(KR,T)=>{const V=new THREE.Vector3(),V0=new THREE.Vector3(),QS=new THREE.Quaternion(),winter=T.season==='冬';\n" + body + ";\n        return {kid,seg,ik,shd,pose}};\n  const PGC=new Map(),pG=")
r("r.position.set(e*.055,-.19,0);sw.add(r)});", "r.position.set(e*.036,-.19,0);sw.add(r)});")
r("new THREE.Mesh(new THREE.BoxGeometry(.14,.02,.065),mat(c));seat.position.y=-.38;", "new THREE.Mesh(new THREE.BoxGeometry(.094,.014,.05),mat(c));seat.position.y=-.377;")
r("if(!night)anim.push(q?t=>{sw.rotation.x=Math.sin(t*.0022+1.9)*.35}:t=>", r"""if(q&&!night&&!(winter&&T.fx.has('snow'))){/* [swingkid] the child: its group 1.2 times the small park's, on the board's top; swinging .35 either way, legs out going forward, tucked going back.
              A push (kick, from the tap's reaction) adds .125 to that, up to .6 in all (short of the tree in front); 8 s after the last one it runs down again */
              const {kid,shd,pose}=kidF(rng(T.seed^0x5b1d),T),k=kid(['#f2b632','#e8553f','#5bb974','#e86f9a'][T.seed%4]),W0=2.2,A0=.35;let ps=1.9,X=0,XT=0,idle=0,lt=0;k.K.scale.setScalar(1.2);k.K.position.set(0,-.37,0);sw.add(k.K);
              const set=()=>{const A=A0+X,e=.5+.5*Math.sin(ps+.5),b=X/.25,pt=-.3+.24*b,lp=(u,v)=>u+(v-u)*e,ln=lp(.06,pt),p=[0,.0072,.0025],t1=lp(-.02,.2),t2=t1-lp(1.58,0),an=[0,1].map(i=>[i?-.0075:.0075,p[1]+.0165*(Math.sin(t1)+Math.sin(t2)),p[2]+.0165*(Math.cos(t1)+Math.cos(t2))]),hy=shd(p,0,ln,0)[1]+.006;
                pose(k,[0,0,0],p,0,ln,an,[t2+1.33,t2+1.33],[[.0295,hy,0],[-.0295,hy,0]],[0,-.3,-1],0);sw.rotation.x=-A*Math.sin(ps)};
              sw.userData.kick=()=>{XT=Math.min(.25,XT+.125);idle=0};set();
              anim.push(t=>{const dt=lt&&t>lt?Math.min(.1,(t-lt)/1000):0;lt=t;if(XT>0||X>0){idle+=dt;if(idle>8)XT=Math.max(0,XT-.05*dt);X+=(XT-X)*Math.min(1,2*dt);if(!XT&&X<.0005)X=0}ps+=W0*dt;set()})}
            else if(!night)anim.push(q?t=>{sw.rotation.x=Math.sin(t*.0022+1.9)*.1}:t=>""")
r("昼のあいだは、だれもいないときでも、ブランコがゆらゆらとゆれています。", "昼のあいだは、ブランコに乗った子どもが、気持ちよさそうにゆれています。")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
