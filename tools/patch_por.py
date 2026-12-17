# Portraits par race et genre, illustrations de classe à la création, galerie de portraits
import os,re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
pk=sorted(f[:-4] for f in os.listdir('/home/claude/guildedragon/por'))
ck=sorted(f[:-4] for f in os.listdir('/home/claude/guildedragon/cls'))
js="""/* portraits de race (por/r_<race>_<m|f>.jpg) et illustrations de classe (cls/c_<classe>.jpg) */
const PIMG=new Set(%s),CIMGC=new Set(%s);
const racePor=(r,sx)=>PIMG.has(`r_${r}_${sx==='f'?'f':'m'}`)?`por/r_${r}_${sx==='f'?'f':'m'}.jpg`:null;
const heroPor=h=>h.portrait||racePor(h.race,h.sx)||'hero.jpg';
const clsImg=c=>CIMGC.has('c_'+c)?`cls/c_${c}.jpg`:null;
""" % (repr(pk).replace("'",'"'),repr(ck).replace("'",'"'))
rep("V.creation=()=>{",js+"V.creation=()=>{")
rep("h.portrait||'hero.jpg'","heroPor(h)",2)
rep("S.hero.portrait||'hero.jpg'","heroPor(S.hero)")
# création : images sur les cartes
rep("""`<div class="card ${k===CR.race?'sel':''}"><b>${r.n}</b>""","""`<div class="card ${k===CR.race?'sel':''}">${racePor(k,CR.sx)?`<img class="crimg" src="${racePor(k,CR.sx)}" alt="" loading="lazy">`:''}<b>${r.n}</b>""")
rep("""`<div class="card ${k===CR.cls?'sel':''}"><b>${c.n}</b>""","""`<div class="card ${k===CR.cls?'sel':''}">${clsImg(k)?`<img class="ccimg" src="${clsImg(k)}" alt="" loading="lazy">`:''}<b>${c.n}</b>""")
# apparence : galerie de portraits
rep("""${h.portrait?'<button data-a="pdef" style="margin-top:6px;width:100%">Portrait par défaut</button>':''}<p id="perr" class="small" style="color:#a02a1e;margin:4px 0 0"></p></div>""",
 """${h.portrait?'<button data-a="pdef" style="margin-top:6px;width:100%">Portrait par défaut</button>':''}<p id="perr" class="small" style="color:#a02a1e;margin:4px 0 0"></p></div>
 <div style="flex:1;min-width:220px"><b>Choisir un portrait</b><div class="small dim">Ton portrait par défaut suit ta race et ton genre. Tu peux en prendre un autre, ou importer ta propre image.</div><div class="porgal">${[...PIMG].sort((a,b)=>(b.startsWith('r_'+h.race+'_'))-(a.startsWith('r_'+h.race+'_'))).map(k=>`<button class="porpick${heroPor(h)==='por/'+k+'.jpg'?' sel':''}" data-a="ppick" data-v="${k}" aria-label="${RACES[k.split('_')[1]]?RACES[k.split('_')[1]].n:''} ${k.endsWith('_f')?'femme':'homme'}"><img src="por/${k}.jpg" alt="" loading="lazy"></button>`).join('')}</div></div>""")
rep(" pdef:()=>{"," ppick:v=>{if(!PIMG.has(v))return;const h=S.hero;if(racePor(h.race,h.sx)==='por/'+v+'.jpg'){delete h.portrait}else h.portrait='por/'+v+'.jpg';delete h.psrc;delete h.pframe;save();render()},\n pdef:()=>{")
css="""
.crimg{display:block;width:100%;aspect-ratio:3/4;object-fit:cover;object-position:50% 12%;border-radius:4px;border:1px solid #8f6d36;margin:-2px 0 8px}
.ccimg{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:4px;border:1px solid #8f6d36;margin:-2px 0 8px}
.porgal{display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:6px;margin-top:8px;max-height:300px;overflow:auto;padding:2px}
.porpick{padding:0;min-height:0;aspect-ratio:2/3;overflow:hidden;border:2px solid #8f6d36;border-radius:4px;background:#24303f}.porpick img{width:100%;height:100%;object-fit:cover;object-position:50% 12%;display:block}
.porpick.sel{outline:3px solid #f2c55a;outline-offset:1px}
"""
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w').write(s);print('ok',len(pk),len(ck))
