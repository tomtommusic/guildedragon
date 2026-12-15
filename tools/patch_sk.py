P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
SK=open('/home/claude/guildedragon/tools/skills.js').read()
rep("/* total des effets de l'équipement, des panoplies, des dons et des talents */",SK+"\n/* total des effets de l'équipement, des panoplies, des dons et des talents */")
# talFx -> skills for skill classes
rep("function talFx(h){const o={st:{},abd:{},abx:{},chg:{},cost:{},abf:{},pow:{},ab:[],dc:0,hb:0,pvl:0},T=TREES[h.cls];if(!T||!h.tal)return o;",
    "function talFx(h){if(hasSK(h))return skFx(h);const o={st:{},abd:{},abx:{},chg:{},cost:{},abf:{},pow:{},ab:[],dc:0,hb:0,pvl:0},T=TREES[h.cls];if(!T||!h.tal)return o;")
rep("const abList=h=>CL[h.cls].ab.concat(","const abList=h=>hasSK(h)?skAbs(h):CL[h.cls].ab.concat(")
# spell multiplier
rep("function spell(u,t,c,name,dice,bonus,saveHalf){\n let dmg=d(dice[0]+tdx(u,name),dice[1])+bonus+tdb(u,name)+(u.bf&&u.bf.aig?2:0),note='';",
    "function spell(u,t,c,name,dice,bonus,saveHalf,mul){\n let dmg=d(dice[0]+tdx(u,name),dice[1])+bonus+tdb(u,name)+(u.bf&&u.bf.aig?2:0),note='';if(mul&&mul!==1)dmg=Math.round(dmg*mul);")
rep("const SPDT={","const SPDT={'Trait de feu':'feu','Nova de givre':'froid','Rayon arcanique':'arcane',")
rep("'Rayon ardent':\"projette un rayon de feu blanc sur {t}\",","'Rayon ardent':\"projette un rayon de feu blanc sur {t}\",'Trait de feu':\"lance un trait de feu sur {t}\",'Rayon arcanique':\"libère un rayon d'énergie pure sur {t}\",'Nova de givre':\"libère une onde de glace qui fige {t}\",")
# level-up message
rep("<b>+1 point de talent</b> (onglet Personnage).","<b>+1 point de ${hasSK(h)?'compétence':'talent'}</b> (onglet Personnage).")
# new mage starts with Projectiles
rep(" h.hp=maxHP(h);h.mp=maxMP(h);return h;\n}\nfunction genNPC("," if(SKT[cls])h.sk={proj:1};\n h.hp=maxHP(h);h.mp=maxMP(h);return h;\n}\nfunction genNPC(")
# side reminder of unspent points
rep("<button data-a=\"potnav\" class=\"tag\" style=\"min-height:30px;padding:0 9px;background:transparent;font-weight:400\" title=\"Voir et boire tes potions\">Potions ${h.pots.min}/${h.pots.std}/${h.pots.sup}</button></div></div>${nav}`",
    "<button data-a=\"potnav\" class=\"tag\" style=\"min-height:30px;padding:0 9px;background:transparent;font-weight:400\" title=\"Voir et boire tes potions\">Potions ${h.pots.min}/${h.pots.std}/${h.pots.sup}</button></div>${(()=>{const n=hasSK(h)?skPts(h):talPts(h);return n&&!(C&&!C.over)?`<button data-a=\"nav\" data-v=\"perso\" class=\"tag\" style=\"min-height:30px;margin-top:6px;padding:0 9px;background:#3a2810;color:#f2c55a;border-color:#e9b54e\">✦ ${n} point${n>1?'s':''} de ${hasSK(h)?'compétence':'talent'}</button>`:''})()}</div>${nav}`")
# UI
SKUI=r'''/* fenêtre des compétences (règles Diablo 2, habillage gothique) */
const SKI={
 bolt:'<path d="M13 2L5 13h6l-2 9 9-12h-6z" fill="currentColor"/>',
 ray:'<path d="M3 21L21 3" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><path d="M14 3h7v7" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="6" cy="18" r="2.5" fill="currentColor"/>',
 ball:'<circle cx="13" cy="11" r="6" fill="currentColor"/><path d="M8 15c-3 2-5 4-6 7 3-1 5-3 7-6M7 10C5 9 3 9 2 10M12 17c0 2 0 4-1 5" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linecap="round"/>',
 meteor:'<circle cx="16" cy="16" r="5" fill="currentColor"/><path d="M12 12L3 3M14 9L8 3M9 14L3 8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 crown:'<path d="M3 18l2-10 4 4 3-7 3 7 4-4 2 10z" fill="currentColor"/><path d="M3 21h18" stroke="currentColor" stroke-width="2"/>',
 flame:'<path d="M12 2c1 4 6 6 6 12a6 6 0 01-12 0c0-3 2-5 3-6 0 2 1 3 2 3 0-3-1-6 1-9z" fill="currentColor"/>',
 missile:'<path d="M3 7h11M3 12h14M3 17h11" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M14 4l4 3-4 3M17 9l4 3-4 3M14 14l4 3-4 3" fill="currentColor"/>',
 mind:'<path d="M12 2l7 7-7 13L5 9z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M5 9h14M12 2v20" stroke="currentColor" stroke-width="1.3"/>',
 arcray:'<circle cx="12" cy="12" r="3" fill="currentColor"/><path d="M12 2v5M12 17v5M2 12h5M17 12h5" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.4" stroke-dasharray="2 3"/>',
 clock:'<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 6v6l4 3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 eye:'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3.5" fill="currentColor"/>',
 armor:'<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7l1.6 3.3 3.6.5-2.6 2.5.6 3.6L12 15.2l-3.2 1.7.6-3.6-2.6-2.5 3.6-.5z" fill="currentColor"/>',
 bubble:'<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 9a5 5 0 014-2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="13" r="3" fill="currentColor"/>',
 counter:'<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M6 6l12 12" stroke="currentColor" stroke-width="2.2"/>',
 frost:'<path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 4l3 3 3-3M9 20l3-3 3 3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
 sun:'<circle cx="12" cy="12" r="4.5" fill="currentColor"/><path d="M12 1v4M12 19v4M1 12h4M19 12h4M4.2 4.2l2.8 2.8M17 17l2.8 2.8M4.2 19.8L7 17M17 7l2.8-2.8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 arcane:'<path d="M12 2l2.5 7.5H22l-6 4.5 2.3 7.5L12 17l-6.3 4.5L8 14 2 9.5h7.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
 ward:'<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="currentColor" opacity=".85"/>'};
const ski=(k,sz=30)=>`<svg viewBox="0 0 24 24" width="${sz}" height="${sz}" aria-hidden="true">${SKI[k]||SKI.arcane}</svg>`;
let skSel=null,skTab=0;
function skDetail(h,id){const T=SKT[h.cls],s=T.sk[id],r=skR(h,id),cap=skCap(h,s),miss=(s.req||[]).filter(q=>!skR(h,q));
 const st=r?'':h.lvl<s.lvl?`<p class="skwarn">Niveau ${s.lvl} requis.</p>`:miss.length?`<p class="skwarn">Il faut d'abord ${miss.map(q=>T.sk[q].n).join(', ')}.</p>`:'';
 const cn=skCan(h,id),capm=r>=cap&&r<SK_MAX&&h.lvl>=s.lvl?`<p class="small" style="color:#d8c9a6">Rang max pour ton niveau : ${cap}. Prochain rang au niveau ${s.lvl+r}.</p>`:'';
 return `<div class="skdi">${ski(s.ic,46)}</div><h4>${s.n}</h4><div class="skrk">${s.pas?'Passif':'Actif'} · rang ${r} / ${SK_MAX}</div><p>${s.d}</p>
 ${r?`<div class="skln"><span>Actuel</span><b>${s.v(r)}</b></div>`:''}${r<SK_MAX?`<div class="skln"><span>${r?'Rang suivant':'Rang 1'}</span><b>${s.v(r+1)}</b></div>`:''}
 ${s.act?`<div class="skln"><span>Coût</span><b>${s.act.c?s.act.c+' énergie':'gratuit'}${s.act.sig?' · charges par repos':''}</b></div>`:''}
 ${s.syn?`<div class="sksyn"><b>Synergies</b>${s.syn.map(([q,p])=>`<div>${T.sk[q].n} : +${p} % par point <span>(${skR(h,q)} pt${skR(h,q)>1?'s':''})</span></div>`).join('')}</div>`:''}
 <div class="skln"><span>Niveau requis</span><b>${s.lvl}</b></div>${(s.req||[]).length?`<div class="skln"><span>Prérequis</span><b>${s.req.map(q=>T.sk[q].n).join(', ')}</b></div>`:''}
 ${st}${capm}<button class="skbtn" data-a="sklearn" data-v="${id}" ${cn?'':'disabled'}>✚ Apprendre</button>`}
function skHtml(h){const T=SKT[h.cls],pts=skPts(h),ids=Object.keys(T.sk);if(!skSel||!T.sk[skSel])skSel=ids[0];const cost=respecCost(h);
 const col=(tab,i)=>{const mine=ids.filter(id=>T.sk[id].tab===i),tp=mine.reduce((a,id)=>a+skR(h,id),0);
  const arrows=mine.flatMap(id=>(T.sk[id].req||[]).filter(q=>T.sk[q].tab===i).map(q=>{const a=T.sk[q],b=T.sk[id],x1=a.col*100+50,y1=a.row*100+82,x2=b.col*100+50,y2=b.row*100+18;return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/><circle cx="${x2}" cy="${y2}" r="7"/>`})).join('');
  return `<div class="skcol${i===skTab?' skon':''}" style="--tc:${tab.c}"><div class="skth">${ski(tab.ic,26)}<b>${tab.n}</b><span>${tp}</span></div><div class="skgrid"><svg class="skarr" viewBox="0 0 300 600" preserveAspectRatio="none">${arrows}</svg>${mine.map(id=>{const s=T.sk[id],r=skR(h,id),lock=h.lvl<s.lvl||(s.req||[]).some(q=>!skR(h,q)),cn=skCan(h,id);
   return `<button class="sktile${r?' skhas':''}${lock&&!r?' sklock':''}${cn?' skcan':''}${skSel===id?' sksel':''}" style="left:${(s.col+.5)/3*100}%;top:${(s.row+.5)/6*100}%" data-a="sksel" data-v="${id}" aria-label="${esc(s.n)}, rang ${r}">${ski(s.ic)}<span class="skn">${r}</span><span class="sklv">${s.lvl}</span></button>`}).join('')}</div></div>`};
 return `<div class="skwin" id="talents"><div class="skhead"><h3>Arbre de compétences</h3><div class="skcx"><span class="cx">[ CODEX ]</span> ${pts?`Tu as <b>${pts}</b> point${pts>1?'s':''} de compétence à placer.`:'Aucun point à placer.'} Un point par niveau. Une compétence s'ouvre à son niveau (petit chiffre en haut) si ses prérequis ont au moins un point. Dix rangs au maximum, un rang de plus par niveau gagné.</div></div>
 <div class="sktabs">${T.tabs.map((t,i)=>`<button data-a="sktab" data-v="${i}" class="${i===skTab?'on':''}" style="--tc:${t.c}">${t.n}</button>`).join('')}</div>
 <div class="skbody"><div class="skcols">${T.tabs.map(col).join('')}</div><div class="skdet">${skDetail(h,skSel)}</div></div>
 <div class="skfoot"><span>${pts} point${pts>1?'s':''} restant${pts>1?'s':''}</span>${skSpent(h)?`<button data-a="skreset" ${h.gold<cost?'disabled':''}>Réapprendre · ${cost} or</button>`:''}</div></div>`}
'''
rep("function talHtml(h){",SKUI+"function talHtml(h){if(hasSK(h))return skHtml(h);")
# actions
rep(" tal:v=>{const h=S.hero,"," sksel:v=>{skSel=v;const y=window.scrollY;render();window.scrollTo(0,y)},sktab:v=>{skTab=+v;const y=window.scrollY;render();window.scrollTo(0,y)},\n sklearn:v=>{const h=S.hero;if(!hasSK(h)||!skCan(h,v))return;const mh=maxHP(h),m0=maxMP(h);h.sk=h.sk||{};h.sk[v]=skR(h,v)+1;h.mp+=Math.max(0,maxMP(h)-m0);hist(`Compétence : ${SKT[h.cls].sk[v].n} rang ${h.sk[v]}`);save();const y=window.scrollY;render();window.scrollTo(0,y)},\n skreset:()=>{const h=S.hero,c=respecCost(h);if(h.gold<c||!skSpent(h)||!confirm(`Effacer toutes tes compétences pour ${c} pièces d'or ?`))return;h.gold-=c;h.sk={};h.chg={};h.mp=Math.min(h.mp,maxMP(h));hist(`Compétences effacées (${c} or)`);save();render()},\n tal:v=>{const h=S.hero,")
rep("const CBLOCK=['bar',","const CBLOCK=['sklearn','skreset','bar',")
css=r"""
/* ===== arbre de compétences : habillage gothique ===== */
.skwin{margin-top:22px;background:radial-gradient(ellipse at 50% 0%,#2a1f17,#0f0b08 70%);border:3px solid #5a4630;outline:1px solid #b8862f;outline-offset:-7px;border-radius:6px;padding:16px;color:#e9dcc0;box-shadow:0 8px 24px #0008,inset 0 0 40px #000}
.skhead{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin-bottom:12px}
.skhead h3{margin:0;font-family:Georgia,'Times New Roman',serif;font-variant:small-caps;letter-spacing:.08em;font-size:30px;color:#e9c77a;text-shadow:0 2px 0 #000,0 0 12px #e9b54e44;padding:6px 18px;border:1px solid #6b5333;background:linear-gradient(#2b2017,#17110c)}
.skcx{flex:1;min-width:240px;font-size:14px;line-height:1.45;padding:8px 12px;border:1px solid #6b5333;background:#120d09;color:#d8c9a6}
.sktabs{display:none}
.skbody{display:grid;grid-template-columns:minmax(0,1fr) 250px;gap:12px}
.skcols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.skcol{border:1px solid #5a4630;background:linear-gradient(180deg,color-mix(in srgb,var(--tc) 55%,#120c08) 0,#16100b 110px,#120d09);border-radius:4px;padding:8px;box-shadow:inset 0 0 18px #000}
.skth{display:flex;align-items:center;gap:8px;padding:4px 6px 8px;border-bottom:1px solid #6b5333;color:#e9c77a}
.skth b{font-family:Georgia,serif;font-variant:small-caps;letter-spacing:.06em;font-size:20px;flex:1}
.skth span{border:1px solid #8c5d17;background:#0d0906;padding:1px 8px;font-weight:700;color:#f2c55a}
.skgrid{position:relative;height:500px;margin-top:6px}
.skarr{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.skarr line{stroke:#5a5048;stroke-width:6;vector-effect:non-scaling-stroke}
.skarr circle{fill:#5a5048}
.sktile{position:absolute;transform:translate(-50%,-50%);width:60px;height:60px;min-height:0!important;padding:0!important;display:grid;place-items:center;border-radius:3px!important;background:linear-gradient(#4a3524,#2a1d12)!important;border:2px solid #7a5a32!important;color:#a8916c;box-shadow:inset 0 0 0 2px #00000088,0 3px 6px #000c;cursor:pointer;margin:0!important}
.sktile .skn{position:absolute;right:-14px;bottom:-6px;min-width:22px;height:22px;line-height:20px;background:#0d0906;border:1px solid #8a7a60;color:#f3e9d8;font-size:13px;font-weight:700;text-align:center}
.sktile .sklv{position:absolute;left:-6px;top:-8px;font-size:10px;color:#a8916c;background:#0d0906;border:1px solid #4a3a26;padding:0 3px;line-height:14px}
.sktile.skhas{color:#f6dc9a;background:linear-gradient(#7a5530,#3a2614)!important;border-color:#c9a25a!important}
.sktile.sklock{filter:grayscale(1) brightness(.6)}
.sktile.skcan{border-color:#e9b54e!important;box-shadow:inset 0 0 0 2px #00000088,0 0 10px #e9b54e99}
.sktile.sksel{outline:3px solid #f2c55a;outline-offset:3px}
.skdet{border:1px solid #6b5333;background:linear-gradient(#1b140e,#110c08);padding:14px;text-align:center;box-shadow:inset 0 0 16px #000;align-self:start;position:sticky;top:10px}
.skdi{width:72px;height:72px;margin:0 auto 8px;display:grid;place-items:center;border:2px solid #c9a25a;background:radial-gradient(#7a3a1a,#2a1408);color:#f6dc9a;box-shadow:0 0 16px #e9b54e44}
.skdet h4{margin:0;font-family:Georgia,serif;font-size:22px;color:#e9c77a}
.skrk{font-size:13px;color:#c9b896;margin:2px 0 8px}
.skdet p{font-size:14px;margin:6px 0;color:#e0d2b4}
.skln{display:flex;justify-content:space-between;gap:8px;font-size:13.5px;border-top:1px dotted #4a3a26;padding:5px 0;text-align:left}
.skln span{color:#a8916c}.skln b{color:#f3e9d8;text-align:right}
.sksyn{font-size:13px;text-align:left;border:1px solid #3a2e22;padding:6px 8px;margin:8px 0;background:#0d0906}.sksyn b{color:#e9c77a}.sksyn span{color:#a8916c}
.skwarn{color:#ff9b8f!important;font-weight:700}
.skbtn{width:100%;margin-top:10px;background:linear-gradient(#7a2216,#3a0d08)!important;color:#f3e3bf!important;border:1px solid #c9a25a!important;font-family:Georgia,serif;font-variant:small-caps;letter-spacing:.08em;font-size:18px}
.skbtn[disabled]{opacity:.4}
.skfoot{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:12px;padding:8px 12px;border:1px solid #5a4630;background:#0d0906;color:#d8c9a6;font-size:15px}
.skfoot button{min-height:34px;background:#2a1d12;color:#f3e9d8;border-color:#8c5d17}
@media(max-width:1180px){.skbody{grid-template-columns:1fr}.skdet{position:static}}
@media(max-width:700px){.sktabs{display:flex;gap:4px;margin-bottom:8px}.sktabs button{flex:1;background:#1a120c;color:#d8c9a6;border-color:#5a4630;min-height:38px}.sktabs button.on{background:color-mix(in srgb,var(--tc) 70%,#120c08);color:#f6dc9a;border-color:#c9a25a}.skcols{grid-template-columns:1fr}.skcol{display:none}.skcol.skon{display:block}.skgrid{height:460px;margin:6px 24px}.skhead h3{font-size:22px}}
"""
i=s.find('</style>');s=s[:i]+css+s[i:]
open(P,'w').write(s);print('ok')
