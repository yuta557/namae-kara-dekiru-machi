#!/usr/bin/env python3
"""[fwsync] in the clip the fireworks are open when they should be: while the clip is recorded each shell runs on a clock of its own.
  from the town standing whole to the close-ups: one shell after another, one of them open; in the last scene: all three open one after another as it begins and are still out at its end.
The app's own fireworks are as before. Only the recording sets it, and puts it back.
  python3 fix_sharevideo_fw.py --src IN.html -o OUT.html   |   --check
"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = open(a.src, encoding='utf8').read()
def r(x, y):
    global t
    if t.count(x) != 1: sys.exit('anchor x%d: %s' % (t.count(x), x[:80]))
    t = t.replace(x, y)
r("        anim.push(t=>{const tq=reduce.matches?FWT.r+FWT.p+.9:((t/FWT.P+ph)%1)*FWT.P/1000;", "        /* [fwsync] the clip's recording sets when each shell is to open (fwB[b]: a time on t's clock) */const FS=world.userData;FS.fwB??=[];\n        anim.push(t=>{const at=FS.fwB[b];if(at!==undefined){const s=((FWT.r+FWT.p)*1000-ph*FWT.P-at)%FWT.P;t+=s<0?s+FWT.P:s}const tq=reduce.matches?FWT.r+FWT.p+.9:((t/FWT.P+ph)%1)*FWT.P/1000;")
r("  R3.svlens=(W,H)=>{", "  /* [fwsync] the three shells open at the times B (ms on the town's clock), and again a round later; null: as they come */\n  R3.fwAt=B=>{world.userData.fwB=world.userData.fwB&&(B||[])};\n  R3.svlens=(W,H)=>{")
r("if(s>=b0-.1){L.step(s-b0);", "if(s>=b0-.1){/* [fwsync] */{const z=now-s*1000,q=1000*(s<e0||!F.length?h0-SV.w-.9:e0);R3.fwAt(F.length&&s<e0?[z+q,z+q+700,z+q+2300]:[z+q-100,z+q+250,z+q+600])}L.step(s-b0);")
r("const end=()=>{cancelAnimationFrame(raf);svR=null;L.done();", "const end=()=>{cancelAnimationFrame(raf);svR=null;R3.fwAt(null);L.done();")
r("      svR=null;L.done();enc.flush()", "      svR=null;R3.fwAt(null);L.done();enc.flush()")
if a.check: print('ok')
else:
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refused')
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
