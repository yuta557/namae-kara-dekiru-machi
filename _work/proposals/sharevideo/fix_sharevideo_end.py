#!/usr/bin/env python3
"""[sharevideo] the clip's last scene: the title's sky stands behind the town, and no clouds in it.

Review: 「最後は透明度があるせいで、雲が見えちゃう」「逆に街が少し見えづらくて気になる」
Before, the title's blue was painted half see-through over the finished frame: clouds showed through it, and it dulled the far houses.
Now it is drawn in the 3D scene at the far end of the view, after everything see-through: it covers the sky (stars, rainbow, fireworks as before)
and nothing of the town. The clouds are gone from the last scene: at the cut, or fading away where there is no cut (a town with no close-ups).
A town with a high summit or tower stands lower in that scene, so that it does not reach into the title, which is no longer covered.
Apply after fix_sharevideo_smooth.py (variant 1, chips opening).
  python3 fix_sharevideo_end.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys

E = [
 # the clouds
 ("fade.push(()=>{hid=occ(hid?.5:0);const op=hid?0:1;cm.opacity+=(op-cm.opacity)*.2;",
  "fade.push(()=>{hid=occ(hid?.5:0);const op=hid||R3.nocl?0:1;/* [sharevideo] the clip's last scene has none: 1 they fade away, 2 gone at once */if(R3.nocl>1)cm.opacity=0;cm.opacity+=(op-cm.opacity)*.2;"),
 # the sky behind the title
 ("    L.whole=(c,k,az,now,oy)=>L.at(c,E.setFromSphericalCoords(need*k,POLAR,az0+az).add(tg),tg,now,oy);\n",
  "    L.whole=(c,k,az,now,oy)=>L.at(c,E.setFromSphericalCoords(need*k,POLAR,az0+az).add(tg),tg,now,oy);\n"
  "    /* the ground the title's ink reads on, behind the town: the colour col at a of its strength, from the frame's top down to y (a share of its height), fading out. It lies at the far end of\n"
  "       the view and is drawn last, so it covers the sky and what is see-through in it, and nothing of the town */\n"
  "    let sk=null;L.sky=(col,a,y)=>{if(!sk){sk=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{uC:{value:new THREE.Color()},uA:{value:0},uY:{value:y},uL:{value:+bloom.enabled},uX:{value:Array.from({length:13},()=>new V())}},\n"
  "        vertexShader:'varying float vY;void main(){vY=.5-position.y*.5;gl_Position=vec4(position.xy,.999999,1.0);}',\n"
  "        fragmentShader:'varying float vY;uniform vec3 uC,uX[13];uniform float uA,uY,uL;void main(){float t=vY/uY;if(t>1.0)discard;float k=min(1.0,(1.0-t)/.28);vec3 x=uX[0];for(int i=1;i<13;i++)x=mix(x,uX[i],clamp(t*12.0-float(i-1),0.0,1.0));'+\n"
  "          'gl_FragColor=uL>.5?vec4(x,uA*k):vec4(uC,uA*(t<.72?mix(.96,.8,t/.72):.8*k));\\n#include <colorspace_fragment>\\n}'}));\n"
  "        sk.frustumCulled=false;sk.renderOrder=1e4;scene.add(sk);const u=sk.material.uniforms,C=u.uC.value.set(col);\n"
  "        /* an evening or a night goes through the glow's passes, whose last one tone-maps (ACES) a mix made in linear light: at 13 heights, the colour that comes out as the same mix over the sky\n"
  "           there as by day, found by trying (out: what comes out of a colour; the sky: the backdrop's own canvas) */\n"
  "        if(bloom.enabled){const im=scene.background.image,g=im.getContext('2d'),e=renderer.toneMappingExposure/.6,M=(A,v)=>A.map(r=>r[0]*v[0]+r[1]*v[1]+r[2]*v[2]),out=x=>M([[1.60475,-.53108,-.07367],[-.10208,1.10813,-.00605],[-.00327,-.07276,1.07602]],\n"
  "            M([[.59719,.35458,.04823],[.076,.90834,.01566],[.0284,.13383,.83777]],x.map(v=>v*e)).map(v=>(v*(v+.0245786)-.000090537)/(v*(.983729*v+.432951)+.238081))).map(v=>Math.min(1,Math.max(0,v))),\n"
  "            sr=v=>new THREE.Color(...v).convertLinearToSRGB().toArray(),ln=v=>new THREE.Color(...v).convertSRGBToLinear().toArray(),c=sr(C.toArray());\n"
  "          u.uX.value.forEach((X,i)=>{const t=i/12,a=t<.72?.96-.16*t/.72:.8*(1-t)/.28,k=Math.max(.02,Math.min(1,(1-t)/.28)),b=ln([...g.getImageData(im.width>>1,Math.min(im.height-1,Math.round(t*y*im.height)),1,1).data].slice(0,3).map(v=>v/255)),\n"
  "            q=ln(sr(out(b)).map((v,j)=>v+(c[j]-v)*a)),x=q.map(v=>Math.max(v,1e-4));for(let n=0;n<400;n++){const o=out(x);for(let j=0;j<3;j++)x[j]*=Math.sqrt(Math.min(1.6,Math.max(.6,Math.max(q[j],1e-4)/Math.max(1e-4,o[j]))))}X.fromArray(x.map((v,j)=>Math.max(0,(v-(1-k)*b[j])/k)))})}}\n"
  "      sk.material.uniforms.uA.value=a};\n"
  "    /* how far down the whole town goes in the last scene (L.whole's oy, 1 to .95 of the distance, turned -.3 to 0): .13 of the height, more where its highest point (a summit, a tower) would\n"
  "       reach into the title's lines (above .3), at most .24 */\n"
  "    let lo=0;L.low=()=>{if(lo)return lo;const {F}=tris(),m=new THREE.Matrix4(),v=new V(),cm=new THREE.PerspectiveCamera(camera.fov,W/H,.1,1e4);let y=1;for(const [k,a] of [[1,-.3],[.95,0]]){cm.position.setFromSphericalCoords(need*k,POLAR,az0+a).add(tg);cm.lookAt(tg);cm.updateMatrixWorld();\n"
  "        m.multiplyMatrices(cm.projectionMatrix,cm.matrixWorldInverse);for(let i=0;i<F.length;i+=3)y=Math.min(y,.5-v.set(F[i],F[i+1],F[i+2]).applyMatrix4(m).y/2)}return lo=-Math.min(.24,Math.max(.13,.3-y))};\n"),
 ("    L.done=()=>{if(st===1){st=3;return}if(st===2){M.land();st=0}",
  "    L.done=()=>{if(sk){scene.remove(sk);sk.geometry.dispose();sk.material.dispose();sk=null}R3.nocl=0;if(st===1){st=3;return}if(st===2){M.land();st=0}"),
 # the frame
 ("-.3*(1-svE((s-e0)/(e-.4))),now,-.13)}", "-.3*(1-svE((s-e0)/(e-.4))),now,L.low())}"),
 ("  /* the town (under the title it is not drawn): whole,",
  "  /* the end: the title's own deeper sky where the look has one, else the picture's sky colour, behind the town; no clouds */\n"
  "  if(s>=e0){R3.nocl=F.length?2:1;L.sky(th.tt&&th.tt.top?`rgb(${th.tt.top[0]})`:th.sky[0],svE((s-e0-.1)/.35),560/1350)}\n"
  "  /* the town (under the title it is not drawn): whole,"),
 ("  /* the end: the title over the town's sky, on the picture's own sky colour fading out below it */\n  if(s>=e0){c.globalAlpha=svE((s-e0-.1)/.35);veil(560);svTitle(c,S,th);c.globalAlpha=1}",
  "  /* the end: the title over that sky */\n  if(s>=e0){c.globalAlpha=svE((s-e0-.1)/.35);svTitle(c,S,th);c.globalAlpha=1}"),
]
VEIL = "  /* the ground the title's ink reads on, fading out at y:"

def patch(t):
    for a, b in E:
        if t.count(a) != 1: sys.exit('anchor x%d: %s' % (t.count(a), a[:70]))
        t = t.replace(a, b)
    i = t.index(VEIL); j = t.index("c.fillRect(0,0,1080,y)};", i) + len("c.fillRect(0,0,1080,y)};")
    while t[j] != '\n': j += 1
    t = t[:i] + t[j+1:]
    if 'veil(560)' in t or 'veil(1350)' in t: sys.exit('the old ground is still used')
    return t

def evening(t, v):
    """the evening's last scene (review: 「夕方はナチュラルに配色が嫌かも」: the orange ground against the town's violet sky).
    1: the town's own violet sky, deeper at the top, the words in cream; 2: the picture's whole orange-to-pink sky behind the town, the words as they were;
    3: the user's own mock-up, its colours as measured: salmon orange down to pale apricot, a dark brown title with no shadow, a terracotta line on an ivory label"""
    def r(a, b):
        nonlocal t
        if t.count(a) != 1: sys.exit('evening anchor x%d: %s' % (t.count(a), a[:70]))
        t = t.replace(a, b)
    if v == 1:
        r("  if(s>=e0){R3.nocl=F.length?2:1;L.sky(th.tt&&th.tt.top?`rgb(${th.tt.top[0]})`:th.sky[0],",
          "  const te=S.T.time==='夕方'?{...th,tt:{top:['62,52,124'],ink:'#fff6e6',sh:['rgba(34,20,66,.5)',14,4]}}:th;/* an evening: the town's own violet sky, deeper, and cream words */\n"
          "  if(s>=e0){R3.nocl=F.length?2:1;L.sky(te.tt&&te.tt.top?`rgb(${te.tt.top[0]})`:te.sky[0],")
        r("c.globalAlpha=svE((s-e0-.1)/.35);svTitle(c,S,th);", "c.globalAlpha=svE((s-e0-.1)/.35);svTitle(c,S,te);")
    if v == 3:
        r("  if(s>=e0){R3.nocl=F.length?2:1;", "  const ev=S.T.time==='夕方',te=ev?{...th,sky:['#faa171','#fdca8f','#fcdcb4']/* a little deeper than they come out: the glow lifts them */,lb:['#fef2dd','#c56b51'],tt:{...th.tt,ink:'#683f34',sh:null}}:th;/* an evening: salmon orange down to pale apricot, the title in dark brown, the label ivory and terracotta */\n  if(s>=e0){R3.nocl=F.length?2:1;")
        r("c.globalAlpha=svE((s-e0-.1)/.35);svTitle(c,S,th);", "c.globalAlpha=svE((s-e0-.1)/.35);svTitle(c,S,te);")
    if v >= 2:
        r("L.sky(th.tt&&th.tt.top?`rgb(${th.tt.top[0]})`:th.sky[0],svE((s-e0-.1)/.35),560/1350)",
          ("ev?L.sky(te.sky," if v == 3 else "S.T.time==='夕方'?L.sky(th.sky,") + "F.length?1:svE((s-e0-.1)/.35),1)/* an evening: the picture's whole sky */:L.sky(th.tt&&th.tt.top?`rgb(${th.tt.top[0]})`:th.sky[0],svE((s-e0-.1)/.35),560/1350)")
        r("let sk=null;L.sky=(col,a,y)=>{if(!sk){", "let sk=null;L.sky=(col,a,y)=>{if(!sk){const all=Array.isArray(col);/* three colours: the whole sky, at the top, .55 and the bottom */")
        r("uL:{value:+bloom.enabled},", "uL:{value:+bloom.enabled},uF:{value:+all},")
        r("uniform float uA,uY,uL;", "uniform float uA,uY,uL,uF;")
        r("float k=min(1.0,(1.0-t)/.28);", "float k=uF>.5?1.0:min(1.0,(1.0-t)/.28);")
        r("C=u.uC.value.set(col);", "C=u.uC.value.set(all?col[0]:col);")
        r("const t=i/12,a=t<.72?.96-.16*t/.72:.8*(1-t)/.28,k=Math.max(.02,Math.min(1,(1-t)/.28)),",
          "const t=i/12,a=all?1:t<.72?.96-.16*t/.72:.8*(1-t)/.28,k=all?1:Math.max(.02,Math.min(1,(1-t)/.28)),c=sr((all?new THREE.Color(col[t<.55?0:1]).convertLinearToSRGB().lerp(new THREE.Color(col[t<.55?1:2]).convertLinearToSRGB(),t<.55?t/.55:(t-.55)/.45).convertSRGBToLinear():C).toArray()),")
        r(",c=sr(C.toArray());", ";")
        if v == 3: t = t.replace("t<.55?0:1", "t<.35?0:1").replace("t<.55?1:2", "t<.35?1:2").replace("t<.55?t/.55:(t-.55)/.45", "t<.35?t/.35:(t-.35)/.65").replace("at the top, .55 and the bottom", "at the top, .35 and the bottom")
    return t

ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--evening', type=int, default=0, choices=[0, 1, 2, 3]); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); out = evening(patch(open(a.src, encoding='utf8').read()), a.evening)
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(out); print('wrote', a.o)
