# Inventaire façon maquette : poupée d'équipement, grille de sac, ceinture et jauges
import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)

a=s.index(" <h3 id=\"potions\" class=\"ish\">Potions")
b=s.index(" <h3 id=\"apparence\"")
new=r""" ${invPanel(h,c,dupP)}
"""
s=s[:a]+new+s[b:]

js=r"""let invSel=null;
const RCOL=['#8a7d6a','#4fae36','#3d86e0','#a95ad8','#e47c1c','#e8b730'];
function invPanel(h,c,dupP){
 const L=[['tete','Tête'],['armure','Torse'],['mains','Mains'],['pieds','Pieds'],['arme','Arme']],Rr=[['amulette','Amulette'],['anneau','Anneau gauche'],['anneau2','Anneau droit'],['cape','Cape'],['bouclier',c.sh?'Bouclier':'Main secondaire']];
 const emIco=k=>k==='arme'?WICO[c.fam[0]]||'sword':k==='bouclier'?(c.sh?'shield':'orb'):SICO[k]||'bag';
 const cell=(sel,it,ico,lab,extra='')=>`<button class="pdc${it?' full':''}${invSel===sel?' sel':''}" data-a="isel" data-v="${sel}" title="${esc(lab)}" style="--rc:${it?RCOL[it.r]:'#5a4630'}">${ii(ico,30)}${extra}</button>`;
 const sl=([k,l])=>cell('eq:'+k,h.eq[k],h.eq[k]?itIco(h.eq[k],h):emIco(k),h.eq[k]?h.eq[k].n:l+' (libre)',h.eq[k]?`<i class="pdl">${h.eq[k].lvl}</i>`:'');
 const n=Math.max(25,Math.ceil((h.inv.length+1)/5)*5);
 const bag=Array.from({length:n},(_,i)=>{const it=h.inv[i];return it?cell('inv:'+it.id,it,itIco(it,h),it.n,`<i class="pdl">${it.lvl}</i>`):'<div class="pdc pde"></div>'}).join('');
 const belt=POTS.map(([k,nm],i)=>`<button class="pdc full${invSel==='pot:'+k?' sel':''}${h.pots[k]?'':' dim0'}" data-a="isel" data-v="pot:${k}" title="${nm}" style="--rc:${['#c0392b','#3d86e0','#a95ad8'][i]}">${ii('flask',28)}<i class="pdq">${h.pots[k]}</i></button>`).join('')+Object.entries(KIT).map(([k,[nm]])=>`<button class="pdc full${invSel==='kit:'+k?' sel':''}${(h.kit&&h.kit[k])?'':' dim0'}" data-a="isel" data-v="kit:${k}" title="${nm}" style="--rc:#b08a4a"><span class="pdk">${{torche:'🔥',cle:'🗝️',herbes:'🌿',eau:'💧',antidote:'🧪'}[k]}</span><i class="pdq">${(h.kit&&h.kit[k])||0}</i></button>`).join('');
 const mh=maxHP(h),mm=maxMP(h),xn=h.lvl<30?xpNext(h.lvl):parNeed(h);
 const bar=(cl,ic,v,m,t)=>`<div class="pdbar ${cl}"><span class="pdbi">${ic}</span><div class="pdbt"><i style="width:${clamp(v/m*100,0,100)}%"></i><span>${t}</span></div></div>`;
 // détail de la sélection
 let det='<p class="pdhint">Touche un objet pour voir ses détails.</p>';const [kd,vd]=(invSel||'').split(/:(.*)/s);
 if(kd==='eq'){const it=h.eq[vd],l=[...L,...Rr].find(x=>x[0]===vd);det=it?irow(it,h,ibtn(`data-a="unequip" data-v="${vd}"`,'out','Retirer'),`<div class="small dim">${l?l[1]:''}</div>${dupP(vd)}`):`<p class="pdhint"><b>${l?l[1]:''}</b> : emplacement libre. Équipe un objet du sac.</p>`}
 else if(kd==='inv'){const i=h.inv.find(x=>String(x.id)===vd);if(i)det=irow(i,h,`${cmpBtn(h,i)}${i.slot==='anneau'?ibtn(`data-a="equip" data-v="${i.id}" data-s="anneau" title="Équiper à la main gauche"`,'ring','Gauche',1)+ibtn(`data-a="equip" data-v="${i.id}" data-s="anneau2" title="Équiper à la main droite"`,'ring','Droite',1):ibtn(`data-a="equip" data-v="${i.id}"`,'bag','Équiper',1)}`,`${i.pow&&heroFx(h).pow[i.pow]?`<div class="small" style="color:#8a5a0a">Tu as déjà ${POW[i.pow][0]} : ce pouvoir ne se cumule pas.</div>`:''}${i.lore?`<div class="small dim"><i>${esc(i.lore)}</i></div>`:''}`,cmpHtml(h,i))}
 else if(kd==='pot'){const p=POTS.find(x=>x[0]===vd);if(p){const [k,nm,ef]=p;det=`<div class="irow" style="--rc:#c0392b"><div class="iico">${ii('flask')}</div><div class="iinfo"><div class="inm"><b>${nm}</b></div><div class="idesc">Rend ${ef} PV${h.race==='xiongmao'?' (+25 % pour toi)':''}.</div></div><div class="iqty">× ${h.pots[k]}</div><div class="iact">${ibtn(`data-a="drink" data-v="${k}" ${!h.pots[k]||h.hp>=mh?'disabled':''}`,'hand',!h.pots[k]?'Aucune':h.hp>=mh?'PV au max':'Boire')}</div></div>`}}
 else if(kd==='kit'&&KIT[vd]){const [nm,d]=KIT[vd];det=`<div class="irow" style="--rc:#b08a4a"><div class="iico" style="font-size:26px">${{torche:'🔥',cle:'🗝️',herbes:'🌿',eau:'💧',antidote:'🧪'}[vd]}</div><div class="iinfo"><div class="inm"><b>${nm}</b></div><div class="idesc">${d} S'achète au marché.</div></div><div class="iqty">× ${(h.kit&&h.kit[vd])||0}</div></div>`}
 return `<div class="pdw"><div class="pdtop"><div class="pdban"></div><div class="pdtitle">${esc(h.name)} <span>${raceN(h)} ${clsN(h).toLowerCase()} · niveau ${h.lvl}</span></div></div>
 <div class="pdbody"><div class="pddoll"><div class="pdcol">${L.map(sl).join('')}</div><div class="pdhero"></div><div class="pdcol">${Rr.map(sl).join('')}</div></div>
 <div class="pdbag"><div class="pdbh">Sac <span>${h.inv.length} objet${h.inv.length>1?'s':''}</span></div><div class="pdgrid">${bag}</div></div></div>
 <div class="pdfoot"><div class="pdbelt" id="potions">${belt}</div><div class="pdbars">${bar('hp','❤',h.hp,mh,`${h.hp} / ${mh} PV`)}${bar('mp','◆',h.mp,mm,`${h.mp} / ${mm} énergie`)}${bar('xp','✦',h.xp,xn,h.lvl<30?`${h.xp} / ${xn} XP`:`Parangon ${h.par||0} · ${h.xp} / ${xn}`)}</div></div>
 <div class="pddet">${det}<p id="pmsg" class="small" style="color:#7fd06a;font-weight:700;margin:4px 0 0"></p></div>
 ${Object.entries(UNIQ).filter(([k])=>Object.values(h.eq).some(i=>i&&i.set===k)).map(([k,u])=>`<p class="small pdset"><span class="r5"><b>${u.set}</b></span> (${Object.values(h.eq).filter(i=>i&&i.set===k).length}/2) — ${u.bonus}</p>`).join('')}</div>`;
}
V.fiche=()=>{"""
rep("V.fiche=()=>{",js)
rep(" sksel:v=>{skSel=v;"," isel:v=>{invSel=invSel===v?null:v;const y=window.scrollY;render();window.scrollTo(0,y)},\n sksel:v=>{skSel=v;")

css=r"""
.pdw{--br:#8a6431;background:#16110d;border:2px solid #3a2a18;border-radius:10px;box-shadow:inset 0 0 0 1px #000,inset 0 0 0 3px #6b4a22,inset 0 0 40px #000c,0 8px 30px #0007;padding:12px;margin:6px 0 18px;color:#e8dcc4;position:relative}
.pdw::before,.pdw::after{content:'';position:absolute;width:26px;height:26px;border:3px solid #b5853f;pointer-events:none}
.pdw::before{top:-2px;right:-2px;border-left:0;border-bottom:0;border-radius:0 10px 0 0}.pdw::after{bottom:-2px;left:-2px;border-right:0;border-top:0;border-radius:0 0 0 10px}
.pdtop{display:flex;align-items:center;gap:12px;margin:-4px 0 10px;min-height:56px}
.pdban{flex:0 0 auto;width:62px;height:82px;margin:-20px 0 -14px -6px;background:url(ui/inv_ban.jpg) center/cover;clip-path:polygon(0 0,100% 0,100% 82%,50% 100%,0 82%);filter:drop-shadow(0 4px 6px #000)}
.pdtitle{flex:1;background:linear-gradient(#1d1610,#120d09);border:1px solid #6b4a22;box-shadow:inset 0 0 0 1px #000,0 0 0 1px #000;clip-path:polygon(14px 0,calc(100% - 14px) 0,100% 50%,calc(100% - 14px) 100%,14px 100%,0 50%);padding:9px 26px;font-family:'Cinzel',Georgia,serif;font-size:20px;color:#f0d9a8;text-shadow:0 1px 6px #000}
.pdtitle span{display:block;font-family:inherit;font-size:13px;color:#b9a17a;letter-spacing:.03em}
.pdbody{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:12px}
.pddoll{display:grid;grid-template-columns:auto 1fr auto;gap:8px;padding:10px;border-radius:12px;border:2px solid #5a3f1f;box-shadow:inset 0 0 0 1px #000,inset 0 0 30px #000;background:url(ui/inv_hero.jpg) center 30%/cover;position:relative;min-height:420px}
.pddoll::before{content:'';position:absolute;inset:0;border-radius:10px;background:linear-gradient(90deg,#0d0a08cc,#0d0a0820 26%,#0d0a0800 50%,#0d0a0820 74%,#0d0a08cc)}
.pdcol{display:flex;flex-direction:column;justify-content:space-between;gap:8px;position:relative;z-index:1}
.pdhero{min-height:300px}
.pdc{position:relative;width:64px;height:64px;min-height:0;padding:0;display:grid;place-items:center;border-radius:6px;background:radial-gradient(circle at 50% 40%,#2a211a,#120e0b);border:2px solid #7a5428;box-shadow:inset 0 0 0 1px #000,inset 0 0 12px #000,0 0 0 1px #000;color:#7d6a52;cursor:pointer}
.pdc.full{color:var(--rc);border-color:color-mix(in srgb,var(--rc) 55%,#7a5428);box-shadow:inset 0 0 0 1px #000,inset 0 0 14px color-mix(in srgb,var(--rc) 30%,transparent),0 0 0 1px #000}
.pdc.full svg{filter:drop-shadow(0 0 5px color-mix(in srgb,var(--rc) 60%,transparent))}
.pdc.sel{outline:2px solid #f2c55a;outline-offset:1px;border-color:#f2c55a}
.pdc:hover{border-color:#c89a55}.pdc:focus-visible{outline:3px solid #f2c55a}
.pdc.dim0{opacity:.4}
.pdc.pde{cursor:default;color:transparent}
.pdl,.pdq{position:absolute;right:3px;bottom:1px;font-style:normal;font-size:11px;font-weight:700;color:#e8dcc4;text-shadow:0 0 3px #000,0 0 3px #000}
.pdk{font-size:26px;line-height:1}
.pdbag{border:2px solid #5a3f1f;border-radius:12px;box-shadow:inset 0 0 0 1px #000,inset 0 0 30px #000;background:#120e0b;padding:10px}
.pdbh{font-family:'Cinzel',Georgia,serif;color:#f0d9a8;margin:0 0 8px;font-size:16px}.pdbh span{font-family:Georgia,serif;font-size:13px;color:#9c8664;margin-left:6px}
.pdgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;max-height:440px;overflow:auto;padding:2px}
.pdgrid .pdc{width:auto;height:auto;aspect-ratio:1}
.pdfoot{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:12px;margin-top:12px}
.pdbelt{display:flex;flex-wrap:wrap;gap:6px;padding:8px;border:2px solid #5a3f1f;border-radius:10px;background:#120e0b;box-shadow:inset 0 0 0 1px #000,inset 0 0 20px #000;clip-path:polygon(0 0,calc(100% - 12px) 0,100% 50%,calc(100% - 12px) 100%,0 100%)}
.pdbelt .pdc{width:54px;height:54px}
.pdbars{display:flex;flex-direction:column;gap:7px;justify-content:center;padding:8px 10px;border:2px solid #5a3f1f;border-radius:10px;background:#120e0b;box-shadow:inset 0 0 0 1px #000}
.pdbar{display:flex;align-items:center;gap:8px}.pdbi{width:20px;text-align:center;font-size:17px}
.pdbar.hp .pdbi{color:#e2413a}.pdbar.mp .pdbi{color:#3d9cf0}.pdbar.xp .pdbi{color:#f0a52a}
.pdbt{flex:1;position:relative;height:18px;border-radius:9px;background:#050403;border:1px solid #4a3620;overflow:hidden}
.pdbt i{position:absolute;inset:0 auto 0 0;border-radius:9px}
.pdbar.hp i{background:linear-gradient(#ff6b5e,#b3221a)}.pdbar.mp i{background:linear-gradient(#6cc3ff,#1d63c4)}.pdbar.xp i{background:linear-gradient(#ffc45a,#c2700e)}
.pdbt span{position:relative;display:block;text-align:center;font-size:12px;font-weight:700;line-height:16px;color:#fff;text-shadow:0 0 3px #000,0 0 3px #000}
.pddet{margin-top:12px}.pdhint{color:#a8957a;font-style:italic;margin:4px 2px}.pdset{margin:6px 0 0;color:#cdbb98}
@media(max-width:820px){.pdbody,.pdfoot{grid-template-columns:1fr}.pdc{width:58px;height:58px}.pddoll{min-height:380px}}
@media(max-width:420px){.pdw{padding:8px}.pdc{width:52px;height:52px}.pdbelt .pdc{width:46px;height:46px}.pddoll{gap:4px;padding:8px}.pdtitle{font-size:17px;padding:8px 20px}}
"""
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w').write(s);print('ok')
