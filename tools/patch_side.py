import re
P='/home/claude/guildedragon/index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
old=s[s.index(" return `<div class=\"who\">${heroEmb(h,44)"):s.index("+musCtl();\n}",s.index(" return `<div class=\"who\">${heroEmb(h,44)"))]
new=r''' const SV=(p,sz=22)=>`<svg viewBox="0 0 24 24" width="${sz}" height="${sz}" aria-hidden="true">${p}</svg>`;
 const sbar=(cl,ic,l,v,m)=>`<div class="sbx ${cl}"><span class="sbi">${SV(ic,24)}</span><div><div class="sbl"><span>${l}</span><span>${v} / ${m}</span></div><div class="sbt"><i style="width:${clamp(v/m*100,0,100)}%"></i></div></div></div>`;
 const rkL=RK[rIdx(h.lvl)];
 return `<span class="spen" aria-hidden="true"><img src="favicon.png" alt=""></span><div class="who"><div class="swp"><img src="${esc(heroPor(h))}" alt="">${heroEmb(h,26)?`<span class="swe">${heroEmb(h,26)}</span>`:''}</div><div><b>${esc(h.name)}</b><div class="swl">${raceN(h)} ${clsN(h).toLowerCase()} · niv. ${h.lvl}</div><span class="srk" title="Rang ${rkL}">${rkL}</span></div></div>
 <div class="sstat">${sbar('hp',SKI.heart,'PV',cu?cu.hp:h.hp,maxHP(h))}${sbar('mp',SKI.bolt,'Énergie',cu?cu.mp:h.mp,maxMP(h))}<div class="spills"><span class="spill">${SV(SKI.coin,20)}${h.gold} or</span><button data-a="potnav" class="spill" title="Voir et boire tes potions">${SV(SKI.flask,20)}Potions ${h.pots.min}/${h.pots.std}/${h.pots.sup}</button></div>${(()=>{const n=hasSK(h)?skPts(h):talPts(h);return n&&!(C&&!C.over)?`<button data-a="nav" data-v="perso" class="spts">✦ ${n} point${n>1?'s':''} de ${hasSK(h)?'compétence':'talent'}</button>`:''})()}</div><div class="sdiv" aria-hidden="true"><span>◆</span></div>${nav}`'''
s=s.replace(old,new)
CSS=r'''
/* colonne de gauche : cuir sombre, cadre doré */
.wrap{grid-template-columns:250px minmax(0,1fr) 280px}
@media(max-width:1180px){.wrap{grid-template-columns:250px minmax(0,1fr)}}
#side{position:relative;background:radial-gradient(120% 60% at 30% 0,#2c221b,#16110d 70%),repeating-linear-gradient(37deg,#ffffff05 0 2px,transparent 2px 5px),#16110d;border:2px solid #8c6a2c;box-shadow:inset 0 0 0 4px #16110d,inset 0 0 0 5px #6e1f1a,inset 0 0 0 7px #16110d,inset 0 0 0 8px #8c6a2c55,0 4px 14px #0008;border-radius:6px;padding:16px 0 14px;color:#efe2c6}
#side::before,#side::after{content:'❧';position:absolute;top:6px;left:8px;color:#b8913f;font-size:18px;line-height:1;pointer-events:none}#side::after{content:'❧';top:auto;bottom:6px;left:auto;right:8px;transform:rotate(180deg)}
.spen{position:absolute;top:-2px;right:14px;width:44px;height:64px;background:linear-gradient(#7a1f1a,#5a1411);clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%);display:grid;place-items:start center;padding-top:8px;filter:drop-shadow(0 2px 2px #000)}
.spen img{width:30px;height:30px;object-fit:contain}
.spen::before{content:'';position:absolute;inset:0;border:1.5px solid #c9a24f;clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%)}
#side .who{display:flex;gap:12px;align-items:center;padding:6px 60px 0 16px}
.swp{position:relative;flex:none;width:74px;height:74px}.swp>img{width:74px;height:74px;border-radius:50%;object-fit:cover;object-position:50% 15%;border:3px solid #c9a24f;box-shadow:0 0 0 2px #3a2a12,0 2px 8px #000a}
.swe{position:absolute;right:-8px;bottom:-6px}.swe svg{width:26px!important;height:30px!important}
#side .who b{font-size:22px;font-family:'Cinzel',Georgia,serif;color:#f6e7c6;display:block;line-height:1.1}
.swl{font-size:14px;color:#cdbb92;margin-top:2px}
.srk{display:inline-grid;place-items:center;width:30px;height:30px;margin-top:4px;border-radius:50%;border:2px solid #c9a24f;color:#f2c55a;font-weight:700;font-family:'Cinzel',Georgia,serif;background:radial-gradient(#3a2a12,#1a120a);box-shadow:0 0 0 2px #1a120a,0 0 0 3px #8c6a2c88}
.sstat{padding:12px 14px 0}
.sbx{display:grid;grid-template-columns:30px 1fr;gap:6px;align-items:center;padding:7px 10px;margin-bottom:8px;border:1.5px solid #8c6a2c;border-radius:8px;background:linear-gradient(#1f1813,#120d0a);box-shadow:inset 0 1px 0 #ffffff10}
.sbi{display:grid;place-items:center}.sbx.hp .sbi{color:#d8352a}.sbx.mp .sbi{color:#f2c55a}
.sbl{display:flex;justify-content:space-between;font-size:15px;color:#efe2c6}
.sbt{height:10px;margin-top:4px;border-radius:9px;background:#0a0705;border:1px solid #6b5220;overflow:hidden}.sbt i{display:block;height:100%;border-radius:9px}
.sbx.hp .sbt i{background:linear-gradient(#e0473a,#9a1a12)}.sbx.mp .sbt i{background:linear-gradient(#4f8fe0,#1c4fa8)}
.spills{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.spill{display:flex;align-items:center;justify-content:center;gap:5px;min-height:34px;padding:2px 6px;border:1.5px solid #8c6a2c;border-radius:8px;background:linear-gradient(#1f1813,#120d0a);color:#efe2c6;font-size:13px;font-weight:600;white-space:nowrap;box-shadow:none}
.spill svg{color:#e2b44a;flex:none}button.spill:hover{color:#f2c55a}
.spts{width:100%;min-height:32px;margin-top:8px;padding:0 9px;background:#3a2810;color:#f2c55a;border:1.5px solid #e9b54e;border-radius:8px;font-size:14px}
.sdiv{display:flex;align-items:center;gap:8px;margin:14px 22px 2px;color:#b8913f;font-size:11px}.sdiv::before,.sdiv::after{content:'';flex:1;height:1px;background:linear-gradient(90deg,transparent,#b8913f,transparent)}
#side nav{gap:2px;margin-top:6px}
#side nav button{position:relative;padding:9px 18px 9px 22px;font-size:18px;font-family:Georgia,serif;color:#f1e2c0;border-radius:0}
#side nav button svg{width:30px;height:30px;color:#d6b56a;stroke-width:1.5}
#side nav button.on{background:linear-gradient(#8a2620,#5e1712);color:#fff3d6;margin:0 6px;padding-left:16px;clip-path:polygon(10px 0,calc(100% - 10px) 0,100% 50%,calc(100% - 10px) 100%,10px 100%,0 50%);box-shadow:inset 0 0 0 1.5px #c9a24f}
#side nav button.on::before,#side nav button.on::after{content:'';position:absolute;top:0;bottom:0;width:12px;border:1.5px solid #c9a24f}
#side nav button.on svg{color:#f2c55a}
#side .smus{border-top:1px solid #4a3a20!important}
@media(max-width:820px){.wrap{grid-template-columns:minmax(0,1fr)}#side::before,#side::after,.spen{display:none}#side .who{padding-right:16px}#side nav button.on{clip-path:none;margin:0;border-radius:8px}}
</style>'''
# insérer après le bloc de style principal de la colonne (avant la fin de ce <style>)
anchor="@keyframes shk{0%,100%{transform:none}"
k=s.index(anchor);e=s.index('</style>',k)
s=s[:e]+CSS+s[e+len('</style>'):]
s=s.replace(" body.cview.sideopen .wrap{grid-template-columns:220px minmax(0,1fr);"," body.cview.sideopen .wrap{grid-template-columns:250px minmax(0,1fr);")
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 16h50'",s)
open(P,'w').write(s);print('ok')
