#!/usr/bin/env python3
"""[schooltap] a tap on the school, by morning, day and dusk (at night the card only, as before).
  --variant 1: 下校: the bell under the clock swings, and children with randoseru run out of the door, through the gate and away along the street
  --variant 2: サッカー: children run out to the yard, one dribbles and shoots into the goal, they jump for joy and run back in with the ball
  python3 fix_schooltap.py --variant N --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--variant', type=int, default=1, choices=[1, 2]); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
r("            world.add(g);return {g,legs,arms,sc}};\n", "            world.add(g);return {g,legs,arms,sc}};\n        world.userData.fig=(c,sc,o)=>{const f=fig(c,sc,o);world.remove(f.g);return f};/* [schooltap] a figure for a tap's reaction, not one of the town's walkers */\n")
COM = r"""    /* 学校 [schooltap] ({WHAT}). In the school's own frame: the doors at z -.29, the gate at z .95 between x -.22 and .22, the yard's top at .02.
       rxWay(P): a way through the points P [x,z], its corners rounded: at(d) is the point d along it and the heading there; rxRun(k,w,d,v): figure k at d on way w, running with v (0-1) */
    const rxWay=P=>{const C=new THREE.CatmullRomCurve3(P.map(p=>new THREE.Vector3(p[0],0,p[1])),false,'centripetal'),L=C.getLength();return {L,at:d=>{const u=Math.min(1,Math.max(0,d/L)),p=C.getPointAt(u),q=C.getTangentAt(u);return [p.x,p.z,Math.atan2(q.x,q.z)]}}},
      rxRun=(k,w,d,v,y=.02)=>{const [x,z,h]=w.at(d),s=Math.sin(d/.052*Math.PI/2+k.ph);k.g.position.set(x,y+.006*v*Math.abs(Math.cos(d/.052*Math.PI/2+k.ph)),z);k.g.rotation.set(.12*v,h,0);k.legs.forEach((l,i)=>l.rotation.x=(i?-1:1)*.85*v*s);k.arms.forEach((l,i)=>{l.rotation.x=(i?1:-1)*.8*v*s;l.rotation.z=0})},
      rxKid=(top,c,sc,o,cap)=>{const k=world.userData.fig(c,sc,o);k.ph=Math.random()*6;k.g.visible=false;if(cap)[[new THREE.SphereGeometry(.035,16,6,0,Math.PI*2,0,Math.PI/2),0],[new THREE.CylinderGeometry(.026,.026,.004,10,1,false,-Math.PI/2,Math.PI),.012]].forEach(([ge,z])=>{const m=new THREE.Mesh(ge,mat(cap,{flatShading:false}));m.position.set(0,.175*sc,z*sc);m.scale.setScalar(sc);m.castShadow=true;k.g.add(m)});
        k.g.traverse(m=>{m.raycast=()=>{};if(m.isMesh)m.castShadow=true});top.add(k.g);return k};
"""
V1 = r"""    function rxSchool(top){rxGo(top.uuid+'s',()=>{let bl=null;top.traverse(o=>{if(o.userData.sbell)bl=o});
        /* the ground beyond the gate, looked up once at a few spots: on each side as far as it stays within a step of the one before */
        const fd=top.userData.fd||0/* the forecourt's depth: the street's pavement is beyond it */,ZP=1.07+fd,RC=new THREE.Raycaster(),W=world.children.filter(o=>o.visible&&!o.userData.person&&!o.isSprite&&!o.isPoints&&!o.userData.rvCar),hy=(x,z)=>{RC.set(top.localToWorld(new THREE.Vector3(x,.5,z)),new THREE.Vector3(0,-1,0));RC.far=1;RC.camera=camera;const h=RC.intersectObjects(W,true).find(h=>!h.object.material.transparent);return h?top.worldToLocal(h.point).y:-9},
          y0=hy(0,ZP),DY=[0,1,2,3,4].map(i=>hy(0,1.01+fd*i/4)),sd=[-1,1].map(e=>{const Y=[y0];for(const x of [.16,.32,.5]){const y=hy(e*x,ZP);if(Math.abs(y-Y[Y.length-1])>.07)break;Y.push(y)}return Y}),ok=e=>sd[e>0?1:0].length>2,D=[-1,1].filter(ok);if(!D.length)D.push(1);
        const CC=['#e07a5f','#3d78b0','#e86f9a','#69db7c','#d9a441','#4dabf7'],K=CC.map((c,i)=>{const k=rxKid(top,c,.56+(i*7%5)*.012,{kid:i%2?'#c0392b':'#2b2b30'}),e=D[i%D.length],X=ok(e)?.5:.12,o=(i%3-1)*.05;k.e=e;
            k.w=rxWay([[(i%2-.5)*.07,-.33],[(i%2-.5)*.09,-.12],[e*.1+o,.35],[e*.09+o*.6,.86],[e*.08+o*.5,ZP-.05],[e*(.1+X)*.5,ZP],[e*X,ZP]]);k.t=.9+i*.42;return k});
        /* the ground under x, z: the yard; past the gate what was looked up, a kerb taken as a step */const gy=(k,x,z)=>{if(z<1.0)return .02;if(z<1+fd){const u=(z-1.01)/fd*4,i=Math.min(3,Math.max(0,Math.floor(u))),v=Math.min(1,Math.max(0,u-i));return DY[i]+(DY[i+1]-DY[i])*v}const Y=sd[k.e>0?1:0],i=Math.min(Y.length-1,Math.round(Math.abs(x)/.165));return Y[i]>-1?Y[i]:.02};
        return {t0:0,f(dt,n){const a=(n-this.t0)/1000;if(bl){bl.rotation.z=.75*Math.sin(a*9)*rxBump(a,0,.25,1.6,3.2)}let on=a<3.2;
            K.forEach((k,i)=>{const d=(a-k.t)*.34,v=rxSm(0,.06,d);k.g.visible=d>0&&d<k.w.L;if(!k.g.visible){if(d<=0)on=true;return}on=true;const [x,z]=k.w.at(d),y=gy(k,x,z);k.y=k.y===undefined?y:k.y+(y-k.y)*Math.min(1,dt*18);rxRun(k,k.w,d,v,k.y);
              if(i%2){const u=rxSm(.55,.65,d)*(1-rxSm(1.15,1.25,d));k.arms[1].rotation.x-=(2.7+k.arms[1].rotation.x)*u;k.arms[1].rotation.z=.35*Math.sin(a*14)*u}
              k.g.scale.setScalar(Math.max(.01,1-rxSm(k.w.L-.07,k.w.L,d)))});return on},
          end(){if(bl)bl.rotation.z=0;K.forEach(k=>top.remove(k.g))}}},(e,n)=>{if(!e.t0)e.t0=n})}
"""
V2 = r"""    function rxSchool(top){rxGo(top.uuid+'s',()=>{const WT='#f6f5ef',K=[['#d8362f',.58],['#f7f7f2',.6],['#d8362f',.56],['#f7f7f2',.57],['#d8362f',.6]].map(([c,s])=>rxKid(top,WT,s,{},c));
        /* out: each one's way to its place and when it sets off; home: the way back in */const V=.42,out=[[[0,-.33],[0,-.1],[-.3,.12],[-.34,.36],[-.1,.43],[.3,.42]],[[.03,-.33],[.04,-.08],[.1,.06],[.3,.24]],[[-.03,-.33],[-.04,-.1],[-.1,.2],[.08,.62]],[[0,-.33],[0,-.1],[.04,.1],[.1,.3]],[[.03,-.33],[.05,-.1],[.34,.12],[.57,.41]]],
          t0=[0,.3,.6,.9,.15];K.forEach((k,i)=>{k.w=rxWay(out[i]);k.t=t0[i];const q=out[i][out[i].length-1];k.q=q;k.b=i?rxWay([q,[q[0]*.55,Math.min(q[1],.2)],[(i%2-.5)*.06,-.1],[(i%2-.5)*.06,-.33]]):rxWay([q,[.45,.43],[.585,.47]]);if(!i)k.b2=rxWay([[.585,.47],[.4,.3],[.05,.0],[0,-.1],[0,-.33]])});
        const ball=new THREE.Group(),R=.017,bm=new THREE.Mesh(new THREE.SphereGeometry(R,18,12),mat('#ffffff',{flatShading:false}));ball.add(bm);bm.castShadow=true;{const P=new THREE.IcosahedronGeometry(R*.93,0).attributes.position,S=new Set(),dk=new THREE.SphereGeometry(R*.34,10,6);for(let i=0;i<P.count;i++){const v=new THREE.Vector3().fromBufferAttribute(P,i),h=v.toArray().map(x=>x.toFixed(3)).join();if(S.has(h))continue;S.add(h);const m=new THREE.Mesh(dk,mat('#2b2e33',{flatShading:false}));m.scale.set(1,1,.35);m.position.copy(v.setLength(R*.9));m.lookAt(v.clone().multiplyScalar(2));ball.add(m)}}
        ball.traverse(m=>{m.raycast=()=>{};m.userData.nosnow=1});ball.visible=false;top.add(ball);
        const TK=K[0].w.L/V+.12/* the shot */,TF=.42/* the ball's flight */,G=[.672,.49],TJ=TK+TF,TB=TJ+1.9,lp=(a,b,u)=>a+(b-a)*u,T1=TB+K[0].b.L/V+.35,ND=T1+K[0].b2.L/V;
        return {t0:0,f(dt,n){const a=(n-this.t0)/1000;K.forEach((k,i)=>{const d=(a-k.t)*V;k.g.visible=d>0;if(d<=0)return;
              if(a<TB){const e=Math.min(d,k.w.L);rxRun(k,k.w,e,rxSm(0,.05,d)*(1-rxSm(k.w.L-.03,k.w.L+.02,d)));const ar=rxSm(k.w.L,k.w.L+.06,d);
                /* at its place it looks at the ball */if(i)k.g.rotation.y+=Math.atan2(Math.sin((i===4?-Math.PI/2:Math.atan2(G[0]-k.q[0],.42-k.q[1]))-k.g.rotation.y),Math.cos((i===4?-Math.PI/2:Math.atan2(G[0]-k.q[0],.42-k.q[1]))-k.g.rotation.y))*ar;
                if(!i){/* the kick */const s=rxBump(a,TK-.22,TK-.1,TK+.02,TK+.25),f=rxSm(TK-.08,TK+.04,a);k.legs[1].rotation.x=s*lp(.9,-1.15,f);k.arms[0].rotation.x-=s*.8}
                if(i===4){/* the keeper springs the wrong way */const u=rxSm(TK+.02,TK+.3,a);k.g.position.z-=.13*u;k.g.position.y+=.05*Math.sin(Math.PI*u);k.g.rotation.z=-.5*Math.sin(Math.PI*Math.min(1,u*.9));k.arms.forEach(l=>{l.rotation.x=-2.6*rxBump(a,TK,TK+.12,TJ+.1,TJ+.5)})}
                else{/* joy: arms up, three jumps */const u=rxBump(a,TJ+.05,TJ+.2,TB-.35,TB-.1),h=(a-TJ-.1-i*.05)/.48;k.g.position.y+=u*.055*Math.abs(Math.sin(Math.PI*h));k.arms.forEach((l,j)=>{l.rotation.x=lp(l.rotation.x,-2.85,u);l.rotation.z=(j?1:-1)*.3*u});k.g.rotation.y+=u*.5*Math.sin(a*5+i)}}
              else{const w=k.b,e=(a-TB-(i?.1*i:0))*V,h=i===4?-.13:0;if(!i&&a>T1-.35){if(a<T1){rxRun(k,w,w.L,0);k.arms.forEach(l=>l.rotation.x=-1.1*rxSm(T1-.3,T1-.1,a))}else{const q=(a-T1)*V;rxRun(k,k.b2,q,1);k.arms.forEach(l=>l.rotation.x=-1.1);k.g.visible=q<k.b2.L}}
                else{rxRun(k,w,Math.max(0,e),rxSm(0,.05,e));if(i===4)k.g.position.z+=h*(1-rxSm(0,.3,e));if(i)k.g.visible=e<w.L}}});
            /* the ball: at the dribbler's feet, tapped ahead at each step; the shot, into the net; then in its arms */const k=K[0],b=ball.position;ball.visible=a>0&&k.g.visible;
            if(a<TK){const d=Math.min(a*V,k.w.L),[x,z,h]=k.w.at(d),f=.045+.014*Math.sin(d/.104*Math.PI*2);b.set(x+Math.sin(h)*f,.02+R,z+Math.cos(h)*f);ball.rotation.set(d/R,h,0,'YXZ')}
            else if(a<T1-.12){const u=Math.min(1,(a-TK)/TF),x0=k.q[0]+.05,dn=Math.max(0,a-TJ),fall=.085,tf=.2;b.set(lp(x0,G[0],u),.02+R+(u<1?.15*Math.sin(Math.PI*u*.72)+0*fall:Math.max(0,.1156-2.9*dn*dn)+(dn>tf?.018*Math.abs(Math.sin((dn-tf)*13))*Math.exp(-(dn-tf)*6):0)),lp(k.q[1],G[1],u));if(u<1)ball.rotation.z=-u*12}
            else{const s=k.sc,y=k.g.rotation.y,u=rxSm(T1-.12,T1+.03,a),q=k.g.position;b.set(lp(b.x,q.x+Math.sin(y)*.06*s,u),lp(b.y,q.y+.1*s,u),lp(b.z,q.z+Math.cos(y)*.06*s,u))}
            return a<ND},
          end(){K.forEach(k=>top.remove(k.g));top.remove(ball)}}},(e,n)=>{if(!e.t0)e.t0=n})}
"""
if a.variant == 1: r("if(lit)g.userData.allLit=1;/* so the town's dusk/night step", "g.userData.fd=lgWay(curRef)||0;if(lit)g.userData.allLit=1;/* so the town's dusk/night step")
r("    /* the landmark part a tap is on, if it reacts: {n, bb} */\n", COM.replace('{WHAT}', '下校' if a.variant == 1 else 'サッカー') + (V1 if a.variant == 1 else V2) + "    /* the landmark part a tap is on, if it reacts: {n, bb} */\n")
r("      if(k==='clock'){const F=[];world.traverse(", "      if(k==='school'&&TT.time!=='夜'&&U.rvLm&&world.userData.fig){rxSchool(top);return {bb:rxBox(top,1)}}\n      if(k==='clock'){const F=[];world.traverse(")
if a.variant == 1:
    r("        /* entrance canopy and doors */\n        /* [schoolgate] a canopy", "        /* [schooltap] the chime: a brass bell on a bracket under the clock, over the stair's glass; it swings on a tap */\n        {add(new THREE.BoxGeometry(.012,.01,.056),'#5b6066',0,TH-.292,tz+.068,{},false);const bl=new THREE.Group();bl.position.set(0,TH-.297,tz+.084);bl.userData.sbell=1;g.add(bl);\n          [[new THREE.LatheGeometry([[0,0],[.009,-.002],[.014,-.01],[.016,-.026],[.0235,-.041],[.0215,-.041],[.012,-.024],[0,-.012]].map(p=>new THREE.Vector2(...p)),20),'#d9a93c'],[SPH(.006,10,8).translate(0,-.042,0),'#8a6a2c']].forEach(([ge,c])=>{const m=new THREE.Mesh(ge,mat(c,{flatShading:false,metalness:.35,roughness:.35,side:THREE.DoubleSide}));m.castShadow=true;bl.add(m)})}\n        /* entrance canopy and doors */\n        /* [schoolgate] a canopy")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
