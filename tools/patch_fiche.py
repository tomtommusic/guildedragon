import re
P='/home/claude/guildedragon/index.html';s=open(P).read()
i=s.index('V.perso=()=>{');j=s.index('/* fenêtre des compétences',i)
NEW=r'''V.perso=()=>{
 const h=S.hero,e=eff(h),c=CL[h.cls],f=heroFx(h),T=h.titles||[];
 const SICON={for:II.fist,dex:SKI.dagger,con:SKI.ward,int:SKI.book,sag:SKI.eye,cha:SKI.note};
 const sv=(k,sz=30)=>`<svg viewBox="0 0 24 24" width="${sz}" height="${sz}" aria-hidden="true">${k}</svg>`;
 const nx=Math.ceil((h.lvl+1)/4)*4,mh=maxHP(h),mm=maxMP(h);
 const fx=[];if(f.crit)fx.push(`Critique sur ${20-f.crit}-20`);if(f.ls)fx.push(`Vol de vie ${f.ls} %`);if(f.regen)fx.push(`Régénération ${f.regen} PV/tour`);if(f.dr)fx.push(`Dégâts reçus −${f.dr}`);if(f.init)fx.push(`Initiative ${sg(f.init)}`);if(f.save)fx.push(`Sauvegarde ${sg(f.save)}`);if(f.gold)fx.push(`Or +${f.gold} %`);if(f.pot)fx.push(`Potions +${f.pot} %`);if(f.mf)fx.push(`Trouvaille +${f.mf} %`);Object.keys(f.pow).forEach(k=>POW[k]&&fx.push(tip(POW[k][0],POW[k][1])));Object.keys(f.sets).forEach(k=>fx.push(UNIQ[k].set));
 const sDoneN=STORY.filter(q=>sDone(q.id)).length;
 const ex=[[SKI.skull,'Monstres vaincus',h.kills],[SKI.swords,'Arène',`${h.w} victoire${h.w>1?'s':''} · ${h.l} défaite${h.l>1?'s':''}`],[SKI.crown,'Honneur',h.honor],[SKI.wall,'Donjons achevés',`${Object.keys(h.clears).length} / ${DJ.length}`],[SKI.quill,'Quêtes du récit',`${sDoneN} / ${STORY.length}`],[SKI.banner,'Titres',T.length]];
 const bar=(l,v,m,cl,ic)=>`<div class="fsbar ${cl}"><span class="fsbi">${sv(ic,20)}</span><b>${l}</b><span class="fsbv">${v} / ${m}</span><i><em style="width:${clamp(v/m*100,0,100)}%"></em></i></div>`;
 return `<div class="fsheet">
 <div class="fshead"><div class="fspor"><img src="${esc(heroPor(h))}" alt="Portrait de ${esc(h.name)}"></div>
  <div class="fsid"><div class="fsban">${avSvg(h.av,64)}</div><div><h2>${esc(h.name)}</h2>${T.length?`<div class="fstit">✦ ${esc(T[T.length-1])}</div>`:''}<div class="fsline">${raceN(h)} ${clsN(h).toLowerCase()} de niveau ${h.lvl} · rang ${rk(h.lvl).replace(/<[^>]+>/g,'').trim()||''}</div>${h.guild?`<div class="fsguild">❦ ${GU[h.guild].n}</div>`:''}${T.length>1?`<details class="fstits"><summary>${T.length} titres</summary>${T.map(t=>`<span>✦ ${esc(t)}</span>`).join('')}</details>`:''}</div></div>
  <div class="fslvl"><small>NIVEAU</small><b>${h.lvl}</b></div>
  <div class="fsbars">${bar('PV',h.hp,mh,'hp',SKI.heart)}${bar('Énergie',h.mp,mm,'mp',SKI.bolt)}<p>${h.pts?`<b>${h.pts} point${h.pts>1?'s':''} à dépenser</b> : ajoute-les à tes caractéristiques${h.pts>=2?' ou prends un don':''}.`:`Tous les 4 niveaux, le Codex t'offre 2 points de caractéristique ou un don. <b>Prochain choix au niveau ${nx}.</b>`}</p></div></div>
 <div class="fsstats">${ST.map(k=>`<div class="fsst"><div class="fsst1">${sv(SICON[k],30)}<span>${STN[k]}</span></div><b>${tip(e[k],why(h,k))}</b><small>${sg(mod(e[k]))}${e[k]!==h.stats[k]?` · base ${h.stats[k]}`:''}</small>${h.pts&&h.stats[k]<STCAP?`<button data-a="pt" data-v="${k}" aria-label="Ajouter un point en ${STN[k]}">+</button>`:''}</div>`).join('')}</div>
 <div class="fspanels">
  <section class="fsp"><h3>${sv(SKI.swords,22)} Combat</h3><div class="fscomb"><div class="fsca">${tip(`<small>CA</small><b>${CA(h)}</b>`,why(h,'ca'))}</div><dl><dt>Attaque</dt><dd>${tip(sg(ATK(h)),why(h,'atk'))}</dd><dt>Dégâts</dt><dd>${tip(`${h.eq.arme?h.eq.arme.dmg.join('d'):'1d4'} ${sg(DB(h))}`,why(h,'dmg'))}</dd><dt>Maîtrise</dt><dd>${sg(prof(h.lvl))}</dd></dl></div>${h.eq.armure&&h.eq.armure.w==='lourd'?'<p class="fsnote">Armure lourde : DEX max +1 pour la CA.</p>':''}${fx.length?`<p class="fsfx">${fx.join(' · ')}</p>`:''}</section>
  <section class="fsp"><h3>${sv(SKI.book,22)} Exploits</h3>${ex.map(([ic,l,v])=>`<div class="fsex">${sv(ic,20)}<span>${l}</span><b>${v}</b></div>`).join('')}</section>
  <section class="fsp"><h3>${sv(SKI.gem,22)} Dons</h3>${Object.keys(h.feats||{}).length?Object.keys(h.feats).map(k=>`<div class="fsdon"><b>${FEATS[k][0]}</b><span>${FEATS[k][1]}</span></div>`).join(''):`<div class="fsempty">✧<p>Aucun don pour l'instant.</p><small>Prochain choix au niveau ${nx}.</small></div>`}</section>
 </div>
 ${h.pts>=2?`<details class="fsfeat" open><summary><b>Choisir un don</b> (coûte 2 points)</summary><div class="grid" style="margin-top:8px">${Object.entries(FEATS).filter(([k])=>!(h.feats||{})[k]).map(([k,[n,d]])=>`<div class="card"><b>${n}</b><div class="small dim">${d}</div><button data-a="feat" data-v="${k}">Choisir</button></div>`).join('')}</div></details>`:''}
 <section class="fsp fsabs"><h3>${sv(SKI.note,22)} Capacités <span>Les sorts mineurs sont gratuits. Les capacités <b>signature</b> ont des charges qui reviennent seulement au repos : camp, auberge ou écurie.</span></h3>
  ${abList(h).map(a=>{const lk=a.l>h.lvl,ml=a.sig?chgMax(h,a):0,cl=a.sig?chgLeft(h,a):0;return `<div class="fsab${lk?' lk':''}"><span class="fsabi">${ci(abIco(a),26)}</span><div class="fsabn"><b>${a.n}</b>${a.sig?`<span class="fssig">signature ${'●'.repeat(cl)}${'○'.repeat(ml-cl)}</span>`:''}${a.tal?'<span class="fssig tal">talent</span>':''}${lk?`<span class="fssig">niveau ${a.l}</span>`:''}</div><div class="fsabd">${a.d}</div><span class="fscost">${a.c?a.c+' én.':'gratuit'}</span></div>`}).join('')}</section>
 </div>
 ${talHtml(h)}`;
};
'''
s=s[:i]+NEW+s[j:]
CSS=r'''
.fsheet{--ink:#2b1d10;--gold:#a8822f;--gold2:#c9a24f;--wine:#7a2a1e;--pap:#fbf4e3;--pap2:#f3e6c8;color:var(--ink)}
.fsheet .tip{border-bottom:none}
.fshead{display:grid;grid-template-columns:150px minmax(0,1fr) auto minmax(220px,300px);gap:16px;align-items:center;background:linear-gradient(135deg,#fdf8ea,#f1e2c0);border:2px solid var(--gold);border-radius:12px;padding:14px;box-shadow:inset 0 0 0 1px #fff8,0 3px 10px #6b4a1a22}
.fspor{width:150px;height:190px;border-radius:10px;overflow:hidden;border:2px solid var(--gold);box-shadow:0 2px 8px #0003}.fspor img{width:100%;height:100%;object-fit:cover;object-position:50% 15%}
.fsid{display:flex;gap:12px;align-items:flex-start;min-width:0}.fsban svg{display:block}
.fsid h2{margin:0;font-size:34px;line-height:1.05;font-family:'Cinzel',Georgia,serif}
.fstit{display:inline-block;margin:6px 0 4px;padding:2px 12px;border:1.5px solid var(--gold);border-radius:99px;background:#fff6dd;color:#7a5410;font-weight:700;font-size:14px}
.fsline{font-size:16px}.fsguild{font-style:italic;color:#5d4a2c;font-size:15px}
.fstits{margin-top:4px;font-size:13px}.fstits summary{cursor:pointer;color:#7a5410}.fstits span{display:inline-block;margin:3px 6px 0 0;padding:0 8px;border:1px solid var(--gold2);border-radius:99px;background:#fffaf0}
.fslvl{width:92px;height:92px;border-radius:50%;display:grid;place-items:center;align-content:center;background:radial-gradient(#fffaf0,#f0deb4);border:3px double var(--gold);box-shadow:0 0 0 4px #f6ecd4,0 0 0 5px var(--gold2)}
.fslvl small{font-size:10px;letter-spacing:.12em;color:#7a5410}.fslvl b{font-size:36px;line-height:1;font-family:'Cinzel',Georgia,serif}
.fsbars p{margin:8px 0 0;font-size:13px;line-height:1.4}
.fsbar{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:4px 8px;padding:6px 10px;border-radius:8px;margin-bottom:6px;border:1.5px solid}
.fsbar.hp{background:#f8e3dc;border-color:#b5483a}.fsbar.mp{background:#dfe9f6;border-color:#3f6fb0}
.fsbar .fsbi{color:inherit;display:grid}.fsbar.hp .fsbi{color:#b3261e}.fsbar.mp .fsbi{color:#2f62b3}
.fsbv{font-weight:700}.fsbar i{grid-column:1/-1;height:7px;border-radius:9px;background:#0001;overflow:hidden}.fsbar em{display:block;height:100%}
.fsbar.hp em{background:linear-gradient(90deg,#c0392b,#e0604f)}.fsbar.mp em{background:linear-gradient(90deg,#2f6fc0,#58a0e8)}
.fsstats{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px;margin:14px 0}
.fsst{background:linear-gradient(#fffaf0,#f3e6c8);border:1.5px solid var(--gold);border-radius:10px;padding:10px 8px;text-align:center;display:grid;gap:2px;justify-items:center}
.fsst1{display:flex;align-items:center;gap:6px;color:var(--wine);font-weight:700;letter-spacing:.06em}.fsst1 svg{color:#9a6a1c}
.fsst>b{font-size:34px;line-height:1.1;font-family:'Cinzel',Georgia,serif}.fsst small{color:#5d4a2c}
.fsst button{min-height:30px;padding:0 14px;margin-top:4px}
.fspanels{display:grid;grid-template-columns:1.15fr 1fr 1fr;gap:12px}
.fsp{background:var(--pap);border:1.5px solid var(--gold);border-radius:10px;overflow:hidden;padding:0 12px 12px}
.fsp h3{margin:0 -12px 10px;padding:8px 12px;background:linear-gradient(90deg,#7a2a1e,#9c3d2a);color:#fff2d8;font-family:'Cinzel',Georgia,serif;font-size:19px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.fsp h3 svg{color:#ffd98a}.fsp h3 span{font:13px/1.35 inherit;font-family:inherit;color:#f6e3c0;flex:1 1 320px;font-weight:400}
.fscomb{display:flex;gap:14px;align-items:center}
.fsca{width:78px;height:88px;flex:0 0 78px;display:grid;place-items:center;align-content:center;background:linear-gradient(#fffaf0,#ead5a6);border:2px solid var(--gold);border-radius:12px 12px 40px 40px;text-align:center}
.fsca small{display:block;font-size:13px;font-weight:700;color:#7a5410}.fsca b{font-size:32px;line-height:1;font-family:'Cinzel',Georgia,serif}
.fscomb dl{flex:1;margin:0;display:grid;grid-template-columns:1fr auto;gap:6px 10px}.fscomb dt{border-bottom:1px dotted #c9a24f}.fscomb dd{margin:0;font-weight:700;text-align:right;border-bottom:1px dotted #c9a24f}
.fsfx{margin:10px 0 0;font-size:13px;line-height:1.5;color:#4a3a22}.fsnote{margin:8px 0 0;font-size:12px;color:#8a5a0a}
.fsex{display:grid;grid-template-columns:24px 1fr auto;gap:8px;align-items:center;padding:6px 0;border-bottom:1px dotted #c9a24f}.fsex svg{color:#8a5a1c}.fsex b{text-align:right}
.fsdon{padding:6px 0;border-bottom:1px dotted #c9a24f}.fsdon b{display:block;color:#2e6b2a}.fsdon span{font-size:13px}
.fsempty{text-align:center;color:#7a6440;padding:10px 0}.fsempty p{margin:6px 0;font-style:italic;font-size:16px}
.fsfeat{margin:12px 0}
.fsabs{margin-top:12px}.fsab{display:grid;grid-template-columns:44px minmax(150px,220px) 1fr auto;gap:12px;align-items:center;padding:8px 0;border-bottom:1px dotted #c9a24f}.fsab:last-child{border-bottom:none}
.fsab.lk{opacity:.55}.fsabi{width:44px;height:44px;border-radius:8px;display:grid;place-items:center;background:linear-gradient(#8f3a26,#5e2016);color:#ffe2a0;border:1.5px solid var(--gold)}
.fsabn b{font-size:17px;display:block}.fssig{display:inline-block;margin-top:3px;padding:0 9px;border:1.5px solid var(--gold);border-radius:99px;font-size:12px;color:#7a5410;background:#fff6dd;margin-right:4px}.fssig.tal{color:#5c2a6b;border-color:#a98bc0;background:#f5ecfa}
.fsabd{font-size:14px;line-height:1.4}.fscost{padding:3px 12px;border:1.5px solid var(--gold);border-radius:8px;background:#fffaf0;font-weight:700;white-space:nowrap}
@media(max-width:900px){.fshead{grid-template-columns:110px minmax(0,1fr) auto}.fspor{width:110px;height:140px}.fsbars{grid-column:1/-1}.fsid h2{font-size:28px}.fsstats{grid-template-columns:repeat(3,minmax(0,1fr))}.fspanels{grid-template-columns:1fr}}
@media(max-width:560px){.fshead{grid-template-columns:90px minmax(0,1fr)}.fspor{width:90px;height:116px}.fslvl{width:66px;height:66px;grid-column:2;justify-self:start}.fslvl b{font-size:26px}.fsban{display:none}.fsab{grid-template-columns:40px 1fr auto}.fsabd{grid-column:2/-1;grid-row:2}.fsabi{width:40px;height:40px}}
</style><script>new MutationObserver'''
a="</style><script>new MutationObserver"
assert s.count(a)==1;s=s.replace(a,CSS)
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 15h05'",s)
open(P,'w').write(s);print('ok')
