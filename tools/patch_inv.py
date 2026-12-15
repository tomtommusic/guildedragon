import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
start=s.index("V.fiche=()=>{");end=s.index("\n};",start)+3
old=s[start:end]
# keep apparence + notes tail
tail=old[old.index(' <h3 id="apparence"'):]
NEW=r'''const II={
 sword:'<path d="M15 3h6v6L9.5 20.5 7 18l-3.5 3.5-1-1L6 17l-2.5-2.5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M5.5 12.5l6 6" stroke="currentColor" stroke-width="1.6"/>',
 dagger:'<path d="M17 3l4 4-9.5 9.5-4-4z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M6 12l6 6M8.5 15.5L4 20" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
 staff:'<path d="M6 21L17 6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="18.5" cy="4.8" r="2.6" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M15 3.5l-1.5-1M21.5 8l1 1.5" stroke="currentColor" stroke-width="1.4"/>',
 bow:'<path d="M6 3c8 2 13 7 15 15" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M6 3L21 18M4 20l9-9M4 20h4M4 20v-4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>',
 mace:'<path d="M4 20l9-9" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="16" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M16 2v2M22 8h-2M20.5 3.5l-1.4 1.4M20.5 12.5l-1.4-1.4M11.5 3.5l1.4 1.4" stroke="currentColor" stroke-width="1.5"/>',
 fist:'<path d="M7 11V7a1.5 1.5 0 013 0v3M10 10V5.5a1.5 1.5 0 013 0V10M13 10V6.5a1.5 1.5 0 013 0V11M16 11V8.5a1.5 1.5 0 013 0V14c0 4-3 7-7 7s-6-2.5-6-6v-3a1.5 1.5 0 013 0" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>',
 shield:'<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M12 6l2 4 4 .5-3 2.8.8 4L12 15.5 8.2 17.3l.8-4-3-2.8 4-.5z" fill="currentColor" opacity=".55"/>',
 orb:'<circle cx="12" cy="10" r="6.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M9 8a3 3 0 013-2" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><path d="M7 19h10l-1.5-3h-7z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>',
 helm:'<path d="M4 15a8 8 0 0116 0v4h-5v-4H9v4H4z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M12 7v8" stroke="currentColor" stroke-width="1.5"/>',
 armor:'<path d="M8 3l4 2 4-2 4 3-2 4v10H6V10L4 6z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M9 11h6M9 15h6" stroke="currentColor" stroke-width="1.4"/>',
 glove:'<path d="M7 21v-4L4 12l2-1 3 3V5a1.3 1.3 0 012.6 0v6-7.5a1.3 1.3 0 012.6 0V11 5a1.3 1.3 0 012.6 0v7c0 3-1 5-2 6v3z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>',
 boot:'<path d="M8 3h6v9l5 3c1.5.8 2 2 2 3.5V20H5v-5c1-1 2-2 2-4z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M5 17h16" stroke="currentColor" stroke-width="1.4"/>',
 cape:'<path d="M8 3h8l1 3c2 5 3 10 3 15-3-1-5-1-8 0-3-1-5-1-8 0 0-5 1-10 3-15z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><circle cx="12" cy="5" r="1.3" fill="currentColor"/>',
 amulet:'<path d="M5 3c0 5 3 8 7 9 4-1 7-4 7-9" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M12 12l4 4-4 5-4-5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
 ring:'<ellipse cx="12" cy="15" rx="7" ry="6" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M9 5l3-3 3 3-3 4z" fill="currentColor" opacity=".7"/>',
 flask:'<path d="M9 2h6M10 2v6L4.5 18a2.5 2.5 0 002.2 3.7h10.6a2.5 2.5 0 002.2-3.7L14 8V2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M6.5 15h11l1.5 3a1.5 1.5 0 01-1.3 2H6.3A1.5 1.5 0 015 18z" fill="#b3261e"/>',
 bag:'<path d="M5 8h14l-1 13H6z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M9 8V6a3 3 0 016 0v2M9 13h6" stroke="currentColor" stroke-width="1.6"/>',
 hand:'<path d="M9 11V4.5a1.5 1.5 0 013 0V10V3.5a1.5 1.5 0 013 0V10V5a1.5 1.5 0 013 0v9c0 4-3 7-6.5 7S6 19 5 16l-1.5-4a1.4 1.4 0 012.5-1.2L7.5 13" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>',
 out:'<path d="M14 4h6v16h-6M10 8l-4 4 4 4M6 12h10" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>'};
const ii=(k,sz=34)=>`<svg viewBox="0 0 24 24" width="${sz}" height="${sz}" aria-hidden="true">${II[k]}</svg>`;
const WICO={lame:'sword',dague:'dagger',baton:'staff',arc:'bow',masse:'mace',poings:'fist'};
const SICO={tete:'helm',armure:'armor',mains:'glove',pieds:'boot',cape:'cape',amulette:'amulet',anneau:'ring',anneau2:'ring'};
const itIco=(it,h)=>it.slot==='arme'?WICO[CL[h.cls].fam[0]]||'sword':it.slot==='bouclier'?(it.kind==='talisman'?'orb':'shield'):SICO[it.slot]||'bag';
const ibtn=(attrs,icon,label,gold)=>`<button ${attrs} class="ib${gold?' gold':''}">${ii(icon,20)}<span>${label}</span></button>`;
const irow=(it,h,acts,extra='')=>`<div class="irow" style="--rc:${['#8a7d6a','#3f8a2a','#2f6fc0','#8a43b5','#d06a14','#d9a520'][it.r]}"><div class="iico">${ii(itIco(it,h))}</div><div class="iinfo"><div class="inm"><b class="r${it.r}">${esc(it.n)}</b> <span class="rbadge" style="background:${['#6b5f50','#2f6b1f','#1f5296','#6d2c8f','#b35400','#9a7413'][it.r]}">${STAR[it.r]} ${RAR[it.r]}</span></div><div class="idesc">${itemTxt(it)}</div>${extra}</div><div class="iqty">niv. ${it.lvl}</div><div class="iact">${acts}</div></div>`;
V.fiche=()=>{
 const h=S.hero,e=eff(h),c=CL[h.cls];
 const dupP=k=>{const it=h.eq[k];if(!it||!it.pow)return '';const o=SLOTS.map(x=>x[0]).filter(q=>q!==k&&h.eq[q]&&h.eq[q].pow===it.pow);const tf=talFx(h).pow[it.pow];return o.length&&SLOTS.findIndex(x=>x[0]===o[0])<SLOTS.findIndex(x=>x[0]===k)||tf?`<div class="small" style="color:#8a5a0a">${POW[it.pow][0]} est déjà actif ${tf?'grâce à tes talents':'sur un autre objet'} : il ne se cumule pas.</div>`:''};
 const eqn=Object.values(h.eq).filter(Boolean).length,np=POTS.reduce((t,[k])=>t+h.pots[k],0);
 const slot=(k,l)=>h.eq[k]?irow(h.eq[k],h,ibtn(`data-a="unequip" data-v="${k}"`,'out','Retirer'),`<div class="small dim">${l}</div>${dupP(k)}`):`<div class="irow iempty"><div class="iico">${ii(k==='arme'?WICO[c.fam[0]]||'sword':k==='bouclier'?(c.sh?'shield':'orb'):SICO[k]||'bag')}</div><div class="iinfo"><div class="inm"><b>${l}</b></div><div class="idesc dim">Emplacement libre</div></div><div></div><div></div></div>`;
 return `<div class="ihead">${ii('bag',42)}<h2>Inventaire</h2><span class="ihl"></span><span class="icount" title="Objets dans le sac">${ii('bag',22)} ${h.inv.length}</span></div>
 ${h.pts?`<div class="codex" style="margin:0 0 14px"><span class="cx">[ CODEX ]</span> Tu as <b>${h.pts}</b> point${h.pts>1?'s':''} à dépenser. <button data-a="nav" data-v="perso" style="margin-left:8px;min-height:34px">Aller à Personnage</button></div>`:''}
 <h3 id="potions" class="ish">Potions <span class="dim small">(${np})</span></h3>${POTS.map(([k,n,ef],i)=>`<div class="irow" style="--rc:${['#8a7d6a','#2f6fc0','#8a43b5'][i]}"><div class="iico">${ii('flask')}</div><div class="iinfo"><div class="inm"><b>${n}</b></div><div class="idesc">Rend ${ef} PV${h.race==='xiongmao'?' (+25 % pour toi)':''}.</div></div><div class="iqty">× ${h.pots[k]}</div><div class="iact">${ibtn(`data-a="drink" data-v="${k}" ${!h.pots[k]||h.hp>=maxHP(h)?'disabled':''}`,'hand',!h.pots[k]?'Aucune':h.hp>=maxHP(h)?'PV au max':'Boire')}</div></div>`).join('')}<p id="pmsg" class="small" style="color:#2e6b2a;font-weight:700;margin:4px 0 0"></p>
 <h3 class="ish">Équipé <span class="dim small">(${eqn} / ${SLOTS.length})</span></h3>${SLOTS.map(([k,l])=>slot(k,k==='bouclier'?(c.sh?'Bouclier':'Main secondaire (talisman)'):l)).join('')}${Object.entries(UNIQ).filter(([k])=>Object.values(h.eq).some(i=>i&&i.set===k)).map(([k,u])=>`<p class="small" style="margin:6px 0 0"><span class="r5"><b>${u.set}</b></span> (${Object.values(h.eq).filter(i=>i&&i.set===k).length}/2) — ${u.bonus}</p>`).join('')}
 <h3 class="ish">Sac <span class="dim small">(${h.inv.length})</span></h3>${h.inv.length?h.inv.map(i=>irow(i,h,`${cmpBtn(h,i)}${i.slot==='anneau'?ibtn(`data-a="equip" data-v="${i.id}" data-s="anneau" title="Équiper à la main gauche"`,'ring','Gauche',1)+ibtn(`data-a="equip" data-v="${i.id}" data-s="anneau2" title="Équiper à la main droite"`,'ring','Droite',1):ibtn(`data-a="equip" data-v="${i.id}"`,'bag','Équiper',1)}`,`${i.pow&&heroFx(h).pow[i.pow]?`<div class="small" style="color:#8a5a0a">Tu as déjà ${POW[i.pow][0]} : ce pouvoir ne se cumule pas.</div>`:''}${i.lore?`<div class="small dim"><i>${esc(i.lore)}</i></div>`:''}`)).join(''):'<p class="dim">Vide. Les monstres finiront bien par lâcher quelque chose.</p>'}
'''+tail
s=s[:start]+NEW+s[end:]
css=r"""
/* ===== inventaire (maquette) ===== */
.ihead{display:flex;align-items:center;gap:12px;margin:0 0 14px;color:#2a1f14}
.ihead h2{margin:0;font-size:34px}
.ihl{flex:1;height:2px;background:linear-gradient(90deg,#8c5d17,transparent);position:relative}
.ihl::after{content:'◇';position:absolute;left:40%;top:-11px;color:#8c5d17;font-size:16px;background:var(--paper,#f5ead2);padding:0 4px}
.icount{display:inline-flex;align-items:center;gap:6px;border:1px solid #b8862f;border-radius:999px;padding:4px 14px;font-weight:700;font-size:18px;background:#fbf4e3}
.ish{margin:20px 0 8px;border-bottom:1px solid #d6c39c;padding-bottom:4px}
.irow{display:grid;grid-template-columns:64px minmax(0,1fr) auto auto;gap:14px;align-items:center;padding:10px 14px;margin-bottom:8px;border:1px solid #cdb68a;border-radius:10px;background:linear-gradient(#fbf4e3,#f2e4c4);box-shadow:0 1px 3px #0001}
.irow:hover{border-color:#c38a24;box-shadow:0 0 0 1px #e9b54e88 inset,0 2px 8px #c38a2433}
.irow.iempty{opacity:.6;background:#f4ead2}
.iico{width:60px;height:60px;border-radius:9px;display:grid;place-items:center;color:#f2c55a;background:radial-gradient(circle at 50% 35%,#3d2c1b,#120c07);border:2px solid var(--rc,#8a7d6a);box-shadow:0 0 0 1px #0006 inset,0 0 10px color-mix(in srgb,var(--rc,#8a7d6a) 40%,transparent)}
.iempty .iico{color:#8a7d6a;border-style:dashed}
.iinfo{min-width:0}
.inm{display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px}.inm b{font-size:18px}
.rbadge{display:inline-block;color:#fff;font-size:12.5px;font-weight:700;border-radius:999px;padding:2px 9px;letter-spacing:.01em;white-space:nowrap}
.idesc{font-size:14.5px;color:#4a3d2c;margin-top:3px}
.iqty{border:1px solid #b8862f;border-radius:999px;padding:4px 12px;font-weight:700;background:#fbf4e3;white-space:nowrap;font-size:15px}
.iact{display:flex;gap:6px;align-items:center;justify-content:flex-end;flex-wrap:wrap}
.ib{display:inline-flex!important;align-items:center;gap:8px;min-height:42px;padding:6px 14px!important;background:linear-gradient(#2e2218,#17110b)!important;color:#f3e9d8!important;border:1px solid #b8862f!important;border-radius:8px!important;font-weight:700;margin:0!important;width:auto!important}
.ib svg{color:#f2c55a;flex:none}
.ib.gold{background:linear-gradient(#3a2810,#1c1208)!important;border-color:#e9b54e!important;box-shadow:0 0 0 1px #e9b54e44 inset}
.ib:hover:not([disabled]){border-color:#f2c55a!important;box-shadow:0 0 8px #e9b54e66}
.ib[disabled]{opacity:.45}
@media(max-width:700px){.irow{grid-template-columns:48px minmax(0,1fr);gap:8px 10px;padding:8px 10px}.iico{width:46px;height:46px}.iico svg{width:26px;height:26px}.iqty{grid-column:1;justify-self:start;font-size:13px;padding:2px 8px}.iact{grid-column:2}.ihead h2{font-size:26px}.inm b{font-size:16px}}
"""
i=s.find('</style>');s=s[:i]+css+s[i:]
open(P,'w').write(s);print('ok')
