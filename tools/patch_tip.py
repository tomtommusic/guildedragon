# Bulle au survol dans l'inventaire + illustrations d'objets (avec repli sur les icônes)
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)

js=r"""/* illustrations d'objets : fichiers it/<clé>.jpg ; une clé absente de IIMG garde l'icône */
const IIMG=new Set([]);
function itKey(it,h){if(it.uq)return 'u_'+it.uq;if(it.lg)return 'l_'+it.lg;const c=CL[h.cls];
 if(it.slot==='arme')return 'w_'+c.fam[0];if(it.slot==='armure')return 'a_'+(it.w||c.fam[1]);if(it.slot==='bouclier')return it.kind==='talisman'?'talisman':'bouclier';
 if(it.slot==='tete')return c.fam[1]==='lourd'?'tete_l':c.fam[1]==='robe'||c.fam[1]==='kimono'?'tete_m':'tete';return it.slot==='anneau2'?'anneau':it.slot}
function itImg(it,h){const k=itKey(it,h);if(IIMG.has(k))return 'it/'+k+'.jpg';if(it.lg||it.uq){const g=itKey({...it,uq:0,lg:0},h);if(IIMG.has(g))return 'it/'+g+'.jpg'}return null}
const itVis=(it,h,sz)=>{const p=itImg(it,h);return p?`<img class="pdimg" src="${p}" alt="" loading="lazy">`:ii(itIco(it,h),sz)};
function invTip(h,key){const [k,v]=key.split(/:(.*)/s);let it=null,where='';
 if(k==='eq'){it=h.eq[v];where='Équipé · '+((SLOTS.find(x=>x[0]===v)||[])[1]||'');if(!it)return `<div class="ttn">${where.replace('Équipé · ','')}</div><div class="ttd">Emplacement libre.</div>`}
 else if(k==='inv'){it=h.inv.find(x=>String(x.id)===v);where='Dans le sac'}
 else if(k==='pot'){const p=POTS.find(x=>x[0]===v);return p?`<div class="ttn">${p[1]}</div><div class="ttd">Rend ${p[2]} PV${h.race==='xiongmao'?' (+25 % pour toi)':''}.</div><div class="ttf">Tu en as ${h.pots[v]}. Clique pour la boire.</div>`:''}
 else if(k==='kit'&&KIT[v]){return `<div class="ttn">${KIT[v][0]}</div><div class="ttd">${KIT[v][1]}</div><div class="ttf">Tu en as ${(h.kit&&h.kit[v])||0}. S'achète au marché.</div>`}
 if(!it)return '';const img=itImg(it,h);
 const cmp=k==='inv'?(()=>{if(it.slot==='bouclier'&&!CL[h.cls].sh&&it.kind==='bouclier')return '';const sls=it.slot==='anneau'?['anneau','anneau2']:[it.slot];return `<div class="ttc">${sls.map(sl=>cmpLine(h,it,sl)).join('')}</div>`})():'';
 return `${img?`<img class="ttimg" src="${img}" alt="">`:''}<div class="ttn" style="color:${RCOL[it.r]}">${esc(it.n)}</div><div class="ttr"><span style="border-color:${RCOL[it.r]};color:${RCOL[it.r]}">${STAR[it.r]} ${RAR[it.r]}</span> niveau ${it.lvl} · ${where}</div><div class="ttd">${itemTxt(it)}</div>${it.lore?`<div class="ttl">${esc(it.lore)}</div>`:''}${it.set?`<div class="ttd">${UNIQ[it.set].bonus}</div>`:''}${cmp}<div class="ttf">${k==='inv'?'Clique pour l\'équiper.':'Clique pour le retirer.'}</div>`}
let tipEl=null;
function tipShow(btn){const h=S.hero;if(!h)return;const html=invTip(h,btn.dataset.v);if(!html)return;
 if(!tipEl){tipEl=document.createElement('div');tipEl.id='pdtip';tipEl.setAttribute('role','tooltip');document.body.appendChild(tipEl)}
 tipEl.innerHTML=html;tipEl.style.display='block';const r=btn.getBoundingClientRect(),w=tipEl.offsetWidth,hh=tipEl.offsetHeight;
 let x=r.right+10;if(x+w>innerWidth-8)x=r.left-w-10;if(x<8)x=8;let y=r.top;if(y+hh>innerHeight-8)y=innerHeight-hh-8;if(y<8)y=8;tipEl.style.left=x+'px';tipEl.style.top=y+'px'}
function tipHide(){if(tipEl)tipEl.style.display='none'}
if(matchMedia('(hover:hover)').matches){document.addEventListener('mouseover',e=>{const b=e.target.closest&&e.target.closest('.pdw .pdc[data-v]');if(b)tipShow(b);else tipHide()});document.addEventListener('scroll',tipHide,true)}
let invSel=null;"""
rep("let invSel=null;",js)
# cellules : illustration si dispo
rep("const cell=(sel,it,ico,lab,extra='')=>`<button class=\"pdc${it?' full':''}${invSel===sel?' sel':''}\" data-a=\"isel\" data-v=\"${sel}\" title=\"${esc(lab)}\" style=\"--rc:${it?RCOL[it.r]:'#5a4630'}\">${ii(ico,30)}${extra}</button>`;",
    "const hov=matchMedia('(hover:hover)').matches;\n const cell=(sel,it,ico,lab,extra='')=>`<button class=\"pdc${it?' full':''}${it&&itImg(it,h)?' hasimg':''}${it&&it.r>=4?' leg':''}${invSel===sel?' sel':''}\" data-a=\"isel\" data-v=\"${sel}\" ${hov?'aria-label':'title'}=\"${esc(lab)}\" style=\"--rc:${it?RCOL[it.r]:'#5a4630'}\">${it?itVis(it,h,30):ii(ico,30)}${extra}</button>`;")
s=s.replace("title=\"${nm}\" style=\"--rc:${['#c0392b'","aria-label=\"${nm}\" style=\"--rc:${['#c0392b'")
s=s.replace("title=\"${nm}\" style=\"--rc:#b08a4a\"","aria-label=\"${nm}\" style=\"--rc:#b08a4a\"")
# clic : en mode souris, un clic agit directement (équiper / retirer / boire) ; sinon la fiche
rep(" isel:v=>{invSel=invSel===v?null:v;",
    " isel:v=>{tipHide();if(matchMedia('(hover:hover)').matches){const h=S.hero,[k,x]=v.split(/:(.*)/s);if(k==='inv'){const it=h.inv.find(i=>String(i.id)===x);if(it&&it.slot!=='anneau'&&A.equip){invSel=null;return A.equip(x)}}if(k==='eq'&&h.eq[x]&&A.unequip){invSel=null;return A.unequip(x)}if(k==='pot'&&h.pots[x]&&h.hp<maxHP(h)&&A.drink){return A.drink(x)}}invSel=invSel===v?null:v;")
# fiche agrandie : illustration dans la ligne de détail
rep("const irow=(it,h,acts,extra='',cmp='')=>`<div class=\"irow\" style=\"--rc:${['#8a7d6a','#3f8a2a','#2f6fc0','#8a43b5','#d06a14','#d9a520'][it.r]}\"><div class=\"iico\">${ii(itIco(it,h))}</div>",
    "const irow=(it,h,acts,extra='',cmp='')=>`<div class=\"irow\" style=\"--rc:${['#8a7d6a','#3f8a2a','#2f6fc0','#8a43b5','#d06a14','#d9a520'][it.r]}\"><div class=\"iico${itImg(it,h)?' hasimg':''}\">${itVis(it,h,34)}</div>")
css=r"""
.pdc .pdimg{width:100%;height:100%;object-fit:cover;border-radius:4px;display:block}
.pdc.hasimg{padding:2px;overflow:hidden}
.pdc.leg{box-shadow:inset 0 0 0 1px #000,0 0 0 1px #000,0 0 10px color-mix(in srgb,var(--rc) 55%,transparent)}
.iico.hasimg{padding:0;overflow:hidden;border-style:solid}.iico .pdimg{width:100%;height:100%;object-fit:cover;display:block}
#pdtip{position:fixed;z-index:9999;display:none;width:300px;max-width:calc(100vw - 16px);pointer-events:none;background:linear-gradient(#1e1711,#100c08);color:#e8dcc4;border:2px solid #8a6431;border-radius:8px;box-shadow:inset 0 0 0 1px #000,0 10px 30px #000c;padding:10px 12px;font-size:14px;line-height:1.4}
#pdtip .ttimg{width:100%;aspect-ratio:1;object-fit:cover;border-radius:5px;border:1px solid #5a3f1f;margin-bottom:8px;display:block}
#pdtip .ttn{font-family:'Cinzel',Georgia,serif;font-size:17px;font-weight:700;color:#f0d9a8;text-shadow:0 1px 4px #000}
#pdtip .ttr{font-size:12px;color:#b9a17a;margin:3px 0 6px}#pdtip .ttr span{border:1px solid;border-radius:99px;padding:0 7px;margin-right:4px;font-weight:700}
#pdtip .ttd{color:#e8dcc4}#pdtip .ttd b{color:#ffd27a}#pdtip .ttd i{color:#cdb98f}
#pdtip .ttl{font-style:italic;color:#a8957a;margin-top:6px}
#pdtip .ttc{margin-top:8px;padding-top:6px;border-top:1px solid #4a3620;font-size:13px}#pdtip .ttc .tipl{display:flex;justify-content:space-between;gap:8px}#pdtip .ttc .cup{color:#6fdc5a}#pdtip .ttc .cdn{color:#ff7a6a}#pdtip .ttc span[class^=r]{color:#f0d9a8}
#pdtip .ttf{margin-top:8px;font-size:12px;color:#9c8664}
"""
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w').write(s);print('ok')
