#!/usr/bin/env python3
"""[fineshadow] the thin bars' own shadows, without flicker.

Review: 「影って細かいままでちらつかせないことはできないの」「観覧車のまわりだけ細かいマス目で影を作る方法か、棒の影を絵として地面に直接かく、をやってみて ついでにクレーンも」
The two sun maps are too coarse for a bar of 1 to 2.5 cm, so such bars cast nothing. They now do, through a third sun (sunW: unlit, as the near sun):
  --variant 3: a map of its own (1024), only as wide as the Ferris wheel or the tower crane; the thin bars are drawn into that map alone, never into the two coarse ones
  --variant 4: no map: the wheel's spokes and the cross-bars its gondolas hang from are worked out in the shader, each with a soft, exact edge (the wheel only; the crane as before)
  python3 fix_fineshadow.py --variant N --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--variant', type=int, default=3, choices=[3, 4]); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read(); MAP = a.variant == 3
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:90]))
    t = t.replace(x, y)
# ---- the shader: a third sun's shadow on top of the other two's
r("n='\\n#elif NUM_DIR_LIGHT_SHADOWS > 1 && UNROLLED_LOOP_INDEX == 1\\n'", "n='\\n#elif NUM_DIR_LIGHT_SHADOWS > 1 && (UNROLLED_LOOP_INDEX == 1 || NUM_DIR_LIGHT_SHADOWS > 2 && UNROLLED_LOOP_INDEX == 2)\\n'")
if MAP:
    SH = ("vec3 w=vDirectionalShadowCoord[2].xyz;DirectionalLightShadow c=directionalLightShadows[2];if(w.z<1.&&min(min(w.x,w.y),min(1.-w.x,1.-w.y))>.01)s=min(s,getShadow(directionalShadowMap[2],c.shadowMapSize,c.shadowBias,c.shadowRadius,vDirectionalShadowCoord[2]));")
else:
    SH = ("vec3 w=vDirectionalShadowCoord[2].xyz;DirectionalLightShadow c=directionalLightShadows[2];vec2 k=c.shadowMapSize,f=fwidth(w.xy);float h=max(.011,.6*max(f.x,f.y)),v=0.,R=1.36,S=.44879895;"
          "if(c.shadowBias>0.&&w.z>-.1&&length(w.xy)<R+length(k)+.05){for(int j=-1;j<=1;j+=2){vec2 u=w.xy+float(j)*k;if(w.z+float(j)*c.shadowRadius*.15<.05)continue;float q=length(u);if(q<R){float a=atan(u.y,u.x),d=mod(a+S*.5,S)-S*.5;a-=d;v=max(v,barS(q*sin(d),.012*sqrt(1.+pow(dot(k,vec2(-sin(a),cos(a)))/.15,2.)),h));}}"
          "vec2 e=k*1.067;for(int i=0;i<14;i++){vec2 m=w.xy-R*vec2(cos(float(i)*S),sin(float(i)*S));if(w.z>.2)v=max(v,barS(length(m-e*clamp(dot(m,e)/max(dot(e,e),1e-6),-1.,1.)),.013,h));}s=min(s,1.-v);}")
r("\\nfloat getSunShadow(){DirectionalLightShadow a=", ("" if MAP else "\\n/* the shadow of a bar: how much of a window 2h wide, d from its middle line, a band of half-width b fills */float barS(float d,float b,float h){return clamp((d+b)/(2.*h)+.5,0.,1.)-clamp((d-b)/(2.*h)+.5,0.,1.);}") + "\\nfloat getSunShadow2(){DirectionalLightShadow a=")
r("vDirectionalShadowCoord[1]),e);}\\n#endif\\n';return true})()", "vDirectionalShadowCoord[1]),e);}\\n/* [fineshadow] the shadows of thin bars, from the third sun */float getSunShadow(){float s=getSunShadow2();\\n#if NUM_DIR_LIGHT_SHADOWS > 2\\n" + SH + "\\n#endif\\nreturn s;}\\n#endif\\n';return true})()")
# ---- the light
if MAP:
    r("scene.add(sunN,sunN.target);", "scene.add(sunN,sunN.target);\n  /* [fineshadow] the third sun: unlit, its map (1024) only as wide as the town's Ferris wheel or tower crane (userData.fineR: its radius), so a bar of 1 cm is several texels wide.\n     fineCast(m): m casts into that map alone */\n"
      "  const sunW=new THREE.DirectionalLight(0xffffff,0);sunW.shadow.mapSize.set(1024,1024);sunW.shadow.radius=5;sunW.shadow.bias=-.0006;sunW.shadow.normalBias=.006;sunW.shadow.camera.near=.5;sunW.shadow.camera.far=30;scene.add(sunW,sunW.target);let fineO=null;\n"
      "  const fineCast=m=>{m.castShadow=true;m.onBeforeShadow=(r,o,c,sc,geo)=>{if(sc!==sunW.shadow.camera)geo.drawRange.count=0};m.onAfterShadow=(r,o,c,sc,geo)=>{geo.drawRange.count=Infinity}};")
    FIT = ("const fineFit=()=>{if(!sunW.castShadow)return;const R=fineO.userData.fineR*fineO.getWorldScale(shB).x,c=sunW.shadow.camera;fineO.getWorldPosition(sunW.target.position);sunW.position.copy(sun.position).sub(sun.target.position).normalize().multiplyScalar(R+1).add(sunW.target.position);if(c.right!==R){c.left=c.bottom=-R;c.right=c.top=R;c.updateProjectionMatrix()}};")
else:
    r("scene.add(sunN,sunN.target);", "scene.add(sunN,sunN.target);\n  /* [fineshadow] the third sun: unlit, with no map of its own; it only brings the Ferris wheel's place, turn and the sun's slant to the shader (fineFit), which works out the shadows of its thin bars */\n"
      "  const sunW=new THREE.DirectionalLight(0xffffff,0);sunW.shadow.autoUpdate=false;sunW.shadow.normalBias=0;scene.add(sunW,sunW.target);let fineO=null;")
    FIT = ("const fineFit=()=>{if(!sunW.castShadow)return;const M=sunW.shadow.matrix,s=sunW.shadow;fineO.updateWorldMatrix(true,false);M.copy(fineO.matrixWorld).invert();const l=shA.copy(sun.position).sub(sun.target.position).transformDirection(M),g=Math.sign(l.z)||1;\n"
           "    /* in the wheel's own frame, slid along the sun's rays on to its middle plane: x, y there, z how far behind it. mapSize: how far the two rows of spokes (.15 either side) slide; radius: the sun's side; bias: off when it stands edge-on */\n"
           "    s.bias=Math.abs(l.z)>.06?1:0;if(!s.bias)return;s.radius=g;s.mapSize.set(l.x/l.z*.15,l.y/l.z*.15);M.premultiply(shM.set(1,0,-l.x/l.z,0,0,1,-l.y/l.z,0,0,0,-g,0,0,0,0,1))};")
r("  const shFit=()=>{const S=sun.userData.sk,nc=sunN.shadow.camera;if(!S||!sunN.castShadow)return;", "  /* [fineshadow] */" + FIT + "\n  const shFit=()=>{const S=sun.userData.sk,nc=sunN.shadow.camera;if(!S||!sunN.castShadow)return;fineFit();")
r("sunN.castShadow=shOK&&!night;", "sunN.castShadow=shOK&&!night;/* [fineshadow] */fineO=null;world.traverse(o=>{if(o.userData.fineR)fineO=o});sunW.castShadow=sunN.castShadow&&!!fineO;")
# ---- the wheel
r("wh.userData.allLit=1;", "wh.userData.allLit=1;wh.userData.fineR=1.85;")
if MAP:
    r("m.rotation.z=Math.atan2(y1-y0,x1-x0)-Math.PI/2;m.userData.noCast=1;wh.add(m)};/* [wheelshadow] a spoke (2.4 cm, two shadow-map texels) casts no shadow: its thin shadow line broke into flickering dashes as the wheel turned */",
      "m.rotation.z=Math.atan2(y1-y0,x1-x0)-Math.PI/2;m.userData.noCast=1;wh.add(m)};/* [wheelshadow] a spoke (2.4 cm, two texels of the coarse shadow map) casts into the fine map alone ([fineshadow]) */")
    r("m.castShadow=!m.userData.noCast});wh.userData.gond=gond;", "m.castShadow=!m.userData.noCast;if(m.isMesh&&m.userData.noCast)fineCast(m)});wh.userData.gond=gond;")
    # ---- the crane
    r("m.castShadow=cs;m.receiveShadow=cs||par===g||!a.every(slim);", "if(cs)m.castShadow=true;else fineCast(m);/* [fineshadow] */m.receiveShadow=cs||par===g||!a.every(slim);")
    i = t.index("            /* [craneshadow] the lattice's shadow: a solid beam"); j = t.index("pg.computeVertexNormals();shd(pg,par)}},", i) + len("pg.computeVertexNormals();shd(pg,par)}},")
    t = t[:i].rstrip() + "/* [fineshadow] its shadow is its own, bar by bar */},\n" + t[j:].lstrip('\n')
    r("shd(bxg(.06,mh,.06,cx,Y+mh/2,cz),g)/* [craneshadow] the mast's shadow: a solid post inside its four corner posts */;", "")
    r("jib.position.set(cx,Y+mh,cz);g.add(jib);", "jib.position.set(cx,Y+mh,cz);jib.userData.fineR=1.3;g.add(jib);")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
