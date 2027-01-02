#!/usr/bin/env python3
"""[toriitap] a tap on the torii: a little fox comes out from behind a pillar, trots under the gate, bows to the viewer with its eyes shut, and goes back (5.7 s).
Modelled on the user's own sheet (基本デザイン・カラーパレット・サイズ感の目安): each part one smooth skin, its colours melting into each other, the ears growing out of the head.
  --variant 1: about as tall against the town's children as on the sheet   --variant 2: larger, easier to see
  python3 fix_foxtap.py --variant N --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--variant', type=int, default=1, choices=[1, 2]); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
FOX = r"""    /* 鳥居 [toriitap]: a little fox. rxSkin(f, col, lo, hi, c): the skin of a blended shape as one smooth mesh (surface nets over a grid of cells c): f(x,y,z) how far outside it a point is,
       col(x,y,z) its colour there */
    const rxSkin=(f,col,lo,hi,c)=>{const [nx,ny,nz]=[0,1,2].map(i=>Math.ceil((hi[i]-lo[i])/c)+1),V=new Float32Array(nx*ny*nz),I=(i,j,k)=>i+nx*(j+ny*k),id=new Int32Array(V.length).fill(-1),P=[],C=[],N=[],T=[];
      for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)V[I(i,j,k)]=f(lo[0]+i*c,lo[1]+j*c,lo[2]+k*c);
      for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){let n=0,x=0,y=0,z=0;for(let e=0;e<8;e++)for(const d of [1,2,4]){if(e&d)continue;const g=e|d,a=V[I(i+(e&1),j+(e>>1&1),k+(e>>2))],b=V[I(i+(g&1),j+(g>>1&1),k+(g>>2))];
          if(a<0===b<0)continue;const u=a/(a-b);n++;x+=(e&1)+(d===1?u:0);y+=(e>>1&1)+(d===2?u:0);z+=(e>>2)+(d===4?u:0)}
        if(!n)continue;const p=[lo[0]+(i+x/n)*c,lo[1]+(j+y/n)*c,lo[2]+(k+z/n)*c],h=.8,g=[f(p[0]+h,p[1],p[2])-f(p[0]-h,p[1],p[2]),f(p[0],p[1]+h,p[2])-f(p[0],p[1]-h,p[2]),f(p[0],p[1],p[2]+h)-f(p[0],p[1],p[2]-h)],l=Math.hypot(...g)||1;
        id[I(i,j,k)]=P.length/3;P.push(...p);N.push(g[0]/l,g[1]/l,g[2]/l);C.push(...col(...p).toArray())}
      const st=[1,nx,nx*ny];for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const o=I(i,j,k),a=V[o];for(let d=0;d<3;d++){if(a<0===V[o+st[d]]<0)continue;const u=st[(d+1)%3],v=st[(d+2)%3],q=[id[o-u-v],id[o-v],id[o],id[o-u]];if(a>=0)q.reverse();T.push(q[0],q[1],q[2],q[0],q[2],q[3])}}
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));g.setIndex(T);return g};
    /* the fox's parts, once: 263 units from the soles to the ears' tips, facing +x. hd about the head's middle, tl about the tail's root; bd, the trunk and the four legs in one skin, about the hips' height over the
       ground (95) with the hind legs at x 0 and the forelegs at 110; every point of it follows the trunk, a leg's upper half (hip at y 0) and its lower half (knee at -47) by its weights */
    let RXFOX=null;const rxFoxParts=()=>{if(RXFOX)return RXFOX;
      const sm=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25},
        cn=(x,y,z,a,b,r0,r1)=>{const d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],u=Math.min(1,Math.max(0,((x-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])));return Math.hypot(x-a[0]-d[0]*u,y-a[1]-d[1]*u,z-a[2]-d[2]*u)-r0-(r1-r0)*u},
        el=(x,y,z,a,b,c)=>{const k=Math.hypot(x/a,y/b,z/c);return (k-1)*Math.min(a,b,c)},K=s=>new THREE.Color(s),O=K('#ff9f45'),W=K('#fbf3e8'),B=K('#5d4030'),mix=(a,b,u)=>a.clone().lerp(b,Math.min(1,Math.max(0,u))),S=(a,b,x)=>{const u=Math.min(1,Math.max(0,(x-a)/(b-a)));return u*u*(3-2*u)},
        /* the fur's edge between two colours, a little uneven */fr=(x,y,z)=>1.6*Math.sin(x*.16+z*.11)+1.4*Math.sin(z*.19-x*.07+y*.05),
        sc=(x,y,z)=>cn(x,y,Math.abs(z),[12,34,42],[-7,84,48],20,2),
        ear=(x,y,z)=>{const e=cn(x,y,Math.abs(z),[-9,30,35],[-20,89,47],27,2.5),q=-sc(x-8,y,z),h=Math.max(6-Math.abs(e-q),0)/6;return Math.max(e,q)+h*h*1.5},
        hd=(x,y,z)=>{let d=el(x,y-2,z,53,46,58);d=sm(d,el(x-6,y+15,Math.abs(z)-24,43,31,40),20);d=sm(d,cn(x,y,z,[34,-15,0],[78,-7,0],25,9),15);return sm(d,ear(x,y,z),9)},
        hz=x=>x>55?110:0,leg=(x,y,z)=>{const f=x>55,w=Math.abs(z)-21.5,u=x-hz(x),r=f?27:33,r1=f?14:13.5;
          return sm(sm(el(u+(f?0:6),y+2,w,r*1.1,r*1.3,r*.8),cn(u,y,w,[0,-14,0],[0,-82,0],r*.7,r1-1),12),el(u-5,y+85,w,r1+6,10,r1+2),8)},
        bd=(x,y,z)=>{const w=z*1.06;let d=cn(x,y,w,[107,9,0],[3,5,0],43,40);d=sm(d,cn(x,y,w,[119,20,0],[131,62,0],38,34),18);d=sm(d,el(x-121,y-2,w,36,40,36),14);return sm(d,leg(x,y,z),16)},
        tl=(x,y,z)=>sm(sm(cn(x,y,z,[10,-7,0],[-46,14,0],12,29),cn(x,y,z,[-46,14,0],[-90,43,0],29,34),24),cn(x,y,z,[-90,43,0],[-122,74,0],34,16),24);
      const P={hd:rxSkin(hd,(x,y,z)=>{if(y>30&&ear(x,y,z)<2.5)return mix(mix(O,B,S(60,84,y+fr(x,y,z))),B,S(6,3,sc(x-8,y,z)));
            return mix(O,W,S(3,-3,y+21-.17*(x-10)+5*S(14,30,Math.abs(z))*S(56,34,Math.abs(z))+fr(x,y,z)*.5)*S(0,16,x+fr(x,y,z)))},[-72,-66,-84],[102,104,84],3),
          bd:rxSkin(bd,(x,y,z)=>{const s=x>55?-45:-57;return mix(mix(O,W,Math.max(S(116,130,x+.12*y-.007*z*z+fr(x,y,z)),S(-28,-36,y)*S(22,14,Math.abs(z)))),B,S(s+8,s-8,y+fr(x,y,z)))},[-52,-104,-64],[182,112,64],3.6),
          tl:rxSkin(tl,(x,y,z)=>mix(O,W,S(84,122,-x*.82+y*.55+fr(x,y,z)*1.5)),[-146,-30,-46],[34,106,46],3.6)};
      {const p=P.bd.attributes.position,I=[],V=[];for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),n=1+(x>55?4:0)+(z>0?2:0),l=S(2,-44,y)*S(58,34,Math.abs(x-hz(x)))*S(0,9,Math.abs(z)+Math.max(0,-38-y)),k=l*S(-40,-54,y);I.push(0,n,n+1,0);V.push(1-l,l-k,k,0)}
        P.bd.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(I,4));P.bd.setAttribute('skinWeight',new THREE.Float32BufferAttribute(V,4))}
      /* where the eyes lie on the face */P.eye=(()=>{const d=new THREE.Vector3(.76,.08,.62).normalize();let u=90;for(let n=0;n<60;n++)u-=hd(d.x*u,d.y*u,d.z*u)*.7;return d.multiplyScalar(u)})();return RXFOX=P};
    /* the fox comes out from behind the pillar nearer its way, trots under the gate, turns to the viewer, bows with its eyes shut, and trots back. In the gate's own frame the pillars stand at z -.45 and .45, and the stone
       base's top is at .1. It trots by diagonal pairs, its steps as long as the way it covers, so no foot slides; the foot that swings forward is lifted by its knee */
    function rxTorii(g){rxGo(g,()=>{const Q=rxFoxParts(),SC=@SIZE@/263,L=95,skin=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85}),dk=new THREE.MeshStandardMaterial({color:'#3a2a22',roughness:.45}),sp=new THREE.SphereGeometry(1,16,12),arc=new THREE.TorusGeometry(8.5,1.9,8,18,Math.PI)/* an eye shut in a smile */,F=new THREE.Group(),bd=new THREE.Group(),
          A=(p,ge,m,x=0,y=0,z=0)=>{const o=new THREE.Mesh(ge,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;o.userData.nosnow=1;o.raycast=()=>{};p.add(o);return o};
        g.add(F);F.add(bd);bd.position.set(-45,L,0);const hd=A(bd,Q.hd,skin,137,78),tl=A(bd,Q.tl,skin,-28,14),ey=[-1,1].map(s=>{const e=A(hd,sp,dk,Q.eye.x,Q.eye.y,s*Q.eye.z);e.scale.set(5.5,10,7.5);e.rotation.y=-s*.68;const c=A(hd,arc,dk,Q.eye.x+1,Q.eye.y-3,s*(Q.eye.z+1));c.rotation.y=Math.atan2(.76,s*.62);return [e,c]});tl.scale.setScalar(1.14);A(hd,sp,dk,86,-7).scale.set(10,9,11);
        const lg=[[0,-1],[0,1],[1,-1],[1,1]].map(([f,s])=>{const l=new THREE.Bone(),k=new THREE.Bone();l.position.set(f*110,0,s*21.5);k.position.y=-47;l.userData.kn=k;l.add(k);bd.add(l);return l}),
          sk=new THREE.SkinnedMesh(Q.bd,skin);sk.castShadow=sk.receiveShadow=true;sk.userData.nosnow=1;sk.raycast=()=>{};sk.frustumCulled=false;bd.add(sk);
        sk.bind(new THREE.Skeleton([bd,...lg.flatMap(l=>[l,l.userData.kn])],[new THREE.Matrix4(),...lg.flatMap(l=>[0,47].map(h=>new THREE.Matrix4().makeTranslation(-l.position.x,h,-l.position.z)))]),new THREE.Matrix4());
        const e=g.worldToLocal(camera.position.clone()),yv=Math.atan2(-e.z,e.x),sd=new THREE.Vector3(1,0,0).applyQuaternion(camera.quaternion).transformDirection(g.matrixWorld.clone().invert()).z>0?-1:1,ev=Math.hypot(e.x,e.z)||1,P0=[-e.x/ev*.16,sd*.45-e.z/ev*.16],D=Math.hypot(...P0),
          yi=Math.atan2(P0[1],-P0[0]),yo=yi+Math.PI,tn=(a,b,u)=>{let d=b-a;d-=Math.PI*2*Math.round(d/Math.PI/2);return a+d*u},AM=.42,ST=Math.max(4,Math.round(D/(2*L*SC*Math.sin(AM))));
        return {t0:0,f(dt,n){const a=(n-this.t0)/1000,s=rxSm(0,.25,a)*(1-rxSm(5.45,5.7,a)),go=rxSm(.1,1.9,a),bk=rxSm(3.75,5.5,a),ph=ST*Math.PI*(go+bk),w=Math.min(1,10*go*(1-go)+10*bk*(1-bk)),sw=AM*w*Math.sin(ph),q=1-go+bk;
            F.visible=s>.01;F.scale.setScalar(Math.max(.01,s)*SC);F.position.set(P0[0]*q,.1-L*F.scale.y*(1-Math.cos(sw)),P0[1]*q);F.rotation.y=a<2.8?tn(yi,yv,rxSm(1.75,2.15,a)):tn(yv,yo,rxSm(3.45,3.85,a));
            const bw=rxBump(a,2.25,2.6,2.95,3.3),be=.36*bw;bd.rotation.z=-be;hd.rotation.z=-.42*bw+w*.04*Math.sin(ph*2);hd.rotation.y=0;{const c=rxBump(a,2.3,2.42,3.1,3.22);ey.forEach(([o,l])=>{o.scale.y=10-9*c;o.visible=c<.85;l.visible=c>=.85})};
            /* the bow: the forelegs reach forward along the ground as the chest comes down, the hind feet stay where they stand */const T=[0,Math.acos(Math.min(1,(L-110*Math.sin(be))/L))];
            lg.forEach((l,i)=>{const d=i===0||i===3?1:-1;l.rotation.z=d*sw+T[i>1?1:0]+be;l.userData.kn.rotation.z=-1.0*w*Math.max(0,d*Math.cos(ph))});
            tl.rotation.y=(.1+.22*w)*Math.sin(a*6)+.3*rxBump(a,2.9,3.1,3.5,3.8)*Math.sin(a*22);tl.rotation.z=-.3*bw;return a<5.72},
          end(){g.remove(F);sk.skeleton.dispose();sp.dispose();arc.dispose();skin.dispose();dk.dispose()}}},(e,n)=>{if(!e.t0)e.t0=n})}
""".replace('@SIZE@', '.1' if a.variant == 1 else '.17')
r("    /* the landmark part a tap is on, if it reacts: {n, bb} */\n", FOX + "    /* the landmark part a tap is on, if it reacts: {n, bb} */\n")
r("      if(k==='clock'){const F=[];world.traverse(", "      if(k==='torii'){rxTorii(top);return {bb:rxBox(top,.72)}}\n      if(k==='clock'){const F=[];world.traverse(")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
