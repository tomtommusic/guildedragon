import re,sys
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n,(c,a[:80])
    s=s.replace(a,b)

TAL=open('/home/claude/guildedragon/tools/talents.js').read()
# 1. insert talents module before heroFx
rep("/* total des effets de l'équipement, des panoplies et des dons */",TAL+"\n/* total des effets de l'équipement, des panoplies, des dons et des talents */")
# 2. heroFx merges talents
rep("if(f.sets.echo)f.regen+=3;f.crit=Math.min(2,f.crit);return f}",
 "if(f.sets.echo)f.regen+=3;\n const t=talFx(h);for(const k of ['atk','dmg','ca','pv','mp','mpr','crit','ls','regen','init','save','dr','gold','pot'])if(t[k])f[k]=(f[k]||0)+t[k];for(const[k,v]of Object.entries(t.st))f.st[k]=(f.st[k]||0)+v;if(t.pvl)f.pv+=t.pvl*h.lvl;Object.assign(f.pow,t.pow);f.tal=t;\n f.crit=Math.min(2,f.crit);return f}")
# 3. combatant: dc and ability list
rep("dc:8+prof(h.lvl)+mod(e[CL[h.cls].main]),bf:{},av:h.av,race:h.race}}",
 "dc:8+prof(h.lvl)+mod(e[CL[h.cls].main])+(h.npc?0:talFx(h).dc),bf:{},av:h.av,race:h.race,abs:abList(h)}}")
# 4. ability cost
rep("const abCost=(u,x)=>x.c?Math.max(1,x.c-(u.fx&&u.fx.pow.econome?1:0)):0;",
 "const abCost=(u,x)=>x.c?Math.max(1,x.c-(u.fx&&u.fx.pow.econome?1:0)-(u.fx&&u.fx.tal?u.fx.tal.cost[x.n]||0:0)):0;")
# 5. heal bonus from talents (only while an ability is being used)
rep("const heal=(u,n)=>{const b=u.hp;",
 "const heal=(u,n)=>{if(u._hb)n=Math.round(n*(1+u._hb/100));const b=u.hp;")
# 6. spell: talent dice and damage
rep("function spell(u,t,c,name,dice,bonus,saveHalf){\n let dmg=d(dice[0],dice[1])+bonus+(u.bf&&u.bf.aig?2:0),note='';",
 "function spell(u,t,c,name,dice,bonus,saveHalf){\n let dmg=d(dice[0]+tdx(u,name),dice[1])+bonus+tdb(u,name)+(u.bf&&u.bf.aig?2:0),note='';")
# 7. swing: talent damage on named abilities
rep(" if(u.bf.die){const x=d(1,u.bf.die);dmg+=x;parts.push(`${u.bf.dsrc||'bonus'} +${x}`)}",
 " if(u.bf.die){const x=d(1,u.bf.die);dmg+=x;parts.push(`${u.bf.dsrc||'bonus'} +${x}`)}\n {const k=o.abk||o.ab,x=k?tdb(u,k):0;if(x){dmg+=x;parts.push(`talents +${x}`)}}")
# 8. defend: no energy for casters
rep("function doDefend(a){a.bf.def=1;a.mp=Math.min(a.maxmp,a.mp+2);clog(`<b>Défense</b> — ${N(a)} lève sa garde et attend le coup : dégâts reçus réduits de moitié ce tour, +2 énergie.`,'heal')}",
 "function doDefend(a){a.bf.def=1;const g=!CASTERS.includes(a.cls);if(g)a.mp=Math.min(a.maxmp,a.mp+2);clog(`<b>Défense</b> — ${N(a)} lève sa garde et attend le coup : dégâts reçus réduits de moitié ce tour${g?', +2 énergie':''}.`,'heal')}")
# 9. player ability use
rep("else if(v.startsWith('ab')){const ab=CL[a.cls].ab[+v.slice(2)],ac=abCost(a,ab);if(a.mp<ac)return;a.mp-=ac;if(ab.aoe)for(const f of alive())ab.f(a,f,C);else ab.f(a,b,C)}",
 "else if(v.startsWith('ab')){const ab=a.abs[+v.slice(2)],ac=abCost(a,ab);if(!ab||a.mp<ac||(ab.once&&a.bf[ab.once]))return;if(ab.sig){if(!chgLeft(h,ab))return;h.chg=h.chg||{};h.chg[ab.n]=(h.chg[ab.n]||0)+1}a.mp-=ac;const fresh=ab.once&&!a.bf[ab.once];a._hb=a.fx&&a.fx.tal?a.fx.tal.hb:0;if(ab.aoe)for(const f of alive())ab.f(a,f,C);else ab.f(a,b,C);a._hb=0;if(ab.once)a.bf[ab.once]=1;\n   const bf=a.fx&&a.fx.tal&&a.fx.tal.abf[ab.n];if(bf&&(fresh||!ab.once)){const q=[];if(bf.atk){a.bf.atk=(a.bf.atk||0)+bf.atk;q.push(`${sg(bf.atk)} attaque`)}if(bf.ca){a.bf.ca=(a.bf.ca||0)+bf.ca;q.push(`${sg(bf.ca)} CA`)}if(bf.db){a.db+=bf.db;q.push(`+${bf.db} dégâts`)}if(q.length)clog(`<b>Talents</b> — ${ab.n} : ${q.join(', ')}.`,'heal')}}")
# 10. AI uses its own list
rep(" const abs=CL[u.cls].ab.filter(x=>x.l<=u.lvl&&x.c<=u.mp&&!(x.once&&u.bf[x.once])),he=abs.filter(x=>x.h),of=abs.filter(x=>!x.h);",
 " const abs=(u.abs||CL[u.cls].ab).filter(x=>x.l<=u.lvl&&abCost(u,x)<=u.mp&&!(x.once&&u.bf[x.once])&&!(x.sig&&u.used&&u.used[x.n]>=2)),he=abs.filter(x=>x.h),of=abs.filter(x=>!x.h);")
rep(" if(ab){u.mp-=ab.c;ab.f(u,t,C)}else swing(u,t,C);",
 " if(ab){u.mp-=abCost(u,ab);if(ab.sig){u.used=u.used||{};u.used[ab.n]=(u.used[ab.n]||0)+1}if(ab.aoe&&ab.f)ab.f(u,t,C);else ab.f(u,t,C);if(ab.once)u.bf[ab.once]=1}else swing(u,t,C);")
# 11. combat buttons
old=re.search(r"\+CL\[a\.cls\]\.ab\.filter\(x=>x\.l<=a\.lvl\)\.map\(x=>`<button data-a=\"act\" data-v=\"ab\$\{CL\[a\.cls\]\.ab\.indexOf\(x\)\}\".*?\.join\(''\)\+`<button data-a=\"act\" data-v=\"def\" \$\{D\} style=\"text-align:left;line-height:1.2\">Se défendre<span style=\"display:block;font-size:13px;font-weight:400;margin-top:2px\">½ dégâts ce tour · \+2 én\.</span></button>`",s,re.S).group(0)
new=("+a.abs.filter(x=>x.l<=a.lvl).map(x=>{const i=a.abs.indexOf(x),ac=abCost(a,x),sig=x.sig?chgLeft(h,x):-1,mx=x.sig?chgMax(h,x):0,off=a.mp<ac||(x.once&&a.bf[x.once])||sig===0;"
     "return `<button data-a=\"act\" data-v=\"ab${i}\" ${off?'disabled':D} title=\"${esc(x.d)}\" style=\"text-align:left;line-height:1.2\">${x.n}${x.once&&a.bf[x.once]?' (actif)':''}${x.sig?` <span class=\"pips\" aria-label=\"${sig} charge${sig>1?'s':''} sur ${mx}\">${'●'.repeat(sig)}${'○'.repeat(mx-sig)}</span>`:''}<span style=\"display:block;font-size:13px;font-weight:400;margin-top:2px\">${(x.sh||SH[x.n]||(()=>''))(a)}${ac?` · ${ac} én.`:' · gratuit'}</span></button>`}).join('')"
     "+`<button data-a=\"act\" data-v=\"def\" ${D} style=\"text-align:left;line-height:1.2\">Se défendre<span style=\"display:block;font-size:13px;font-weight:400;margin-top:2px\">½ dégâts ce tour${CASTERS.includes(a.cls)?'':' · +2 én.'}</span></button>`")
s=s.replace(old,new)
# 12. rests restore charges
rep("if(k==='rest'){const x=Math.round(mx*BAL.campHeal);h.hp=Math.min(mx,h.hp+x);h.mp=maxMP(h);return `Tu allumes un petit feu et dors quelques heures. +${x} PV, énergie restaurée.`}",
 "if(k==='rest'){const x=Math.round(mx*BAL.campHeal);h.hp=Math.min(mx,h.hp+x);h.mp=maxMP(h);restChg(h);return `Tu allumes un petit feu et dors quelques heures. +${x} PV, énergie et charges restaurées.`}")
rep("const innCost=h=>{const hp=Math.max(0,maxHP(h)-h.hp),mp=Math.max(0,maxMP(h)-h.mp);return{hp,mp,c:Math.ceil(hp/3)+Math.ceil(mp/4)}};",
 "const innCost=h=>{const hp=Math.max(0,maxHP(h)-h.hp),mp=Math.max(0,maxMP(h)-h.mp),ch=Object.values(h.chg||{}).reduce((a,b)=>a+b,0);return{hp,mp,ch,c:Math.ceil(hp/3)+Math.ceil(mp/4)+ch*h.lvl}};")
rep("Tu paies ce que tu récupères : 1 or pour 3 PV, 1 or pour 4 points d'énergie.</div><div class=\"small\" style=\"margin-top:4px\">À récupérer : ${q.hp} PV · ${q.mp} énergie</div>",
 "Tu paies ce que tu récupères : 1 or pour 3 PV, 1 or pour 4 points d'énergie, ${h.lvl} or par charge de capacité signature.</div><div class=\"small\" style=\"margin-top:4px\">À récupérer : ${q.hp} PV · ${q.mp} énergie${q.ch?` · ${q.ch} charge${q.ch>1?'s':''}`:''}</div>")
rep("h.gold-=p;h.hp=maxHP(h);h.mp=maxMP(h);save();render();$('#inn')","h.gold-=p;h.hp=maxHP(h);h.mp=maxMP(h);restChg(h);save();render();$('#inn')")
rep("stable:()=>{const h=S.hero;h.hp=Math.max(h.hp,Math.ceil(maxHP(h)/2));h.mp=maxMP(h);","stable:()=>{const h=S.hero;h.hp=Math.max(h.hp,Math.ceil(maxHP(h)/2));h.mp=maxMP(h);restChg(h);")
rep("Gratuit. Énergie au maximum, la moitié des PV seulement, et une odeur tenace.","Gratuit. Énergie et charges au maximum, la moitié des PV seulement, et une odeur tenace.")
rep("else{h.hp=mx;h.mp=maxMP(h);b='PV et énergie restaurés'}","else{h.hp=mx;h.mp=maxMP(h);restChg(h);b='PV, énergie et charges restaurés'}")
rep("gagne:(r,h)=>{h.hp=maxHP(h);h.mp=maxMP(h);","gagne:(r,h)=>{h.hp=maxHP(h);h.mp=maxMP(h);restChg(h);")
open(P,'w').write(s)
print('ok')
