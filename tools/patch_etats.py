import re
P='/home/claude/guildedragon/index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)

# 1. avantage / désavantage dans swing
rep("function swing(u,t,c,o={}){\n const r=1+R(20),bonus=",
"""function swing(u,t,c,o={}){
 const r1=1+R(20),r2=1+R(20),am=Math.sign((o.adv?1:0)-(o.dis?1:0)+(C&&t===C.a&&t.bf.par>0?1:0)),r=am>0?Math.max(r1,r2):am<0?Math.min(r1,r2):r1,rT=am?`${r1} et ${r2}, ${am>0?'avantage':'désavantage'} → ${r}`:r,bonus=""")
rep("(d20 : ${r} ${sg(bonus)} = ${tot} contre CA ${ca}","(d20 : ${rT} ${sg(bonus)} = ${tot} contre CA ${ca}")

# 2. Englouti : vrai état pour le héros
rep("if(hasT(u,'engloutir')&&!t.bf.poison&&R(100)<20){const s=hSave(t,'dex',dc);if(s.ok)c.log(`${N(t)} échappe de justesse à la gueule ${de(u)}.${s.t}`,'sys');else{",
    "if(hasT(u,'engloutir')&&!t.bf.poison&&!t.bf.sw&&R(100)<20){const s=hSave(t,'dex',dc);if(s.ok)c.log(`${N(t)} échappe de justesse à la gueule ${de(u)}.${s.t}`,'sys');else if(C&&t===C.a&&C.o.kind!=='pvp'){t.bf.sw=u;t.bf.swT=4;t.bf.swD=2+Math.floor(L/8);t.bf.swDC=dc;c.log(`<b>Englouti !</b> — ${N(u)} avale ${N(t)} tout entier. Le noir, la chaleur, l'odeur. Les parois se resserrent et l'acide commence son œuvre.${s.t}`,'bad')}else{")
# fonctions d'état
rep("const canPar=a=>",
"""/* --- états à choix : englouti, paralysé / envoûté --- */
function swFree(a,msg){const w=a.bf.sw;a.bf.sw=null;a.bf.swT=0;if(msg)clog(msg,'heal');return w}
function swCheck(a){const w=a.bf.sw;if(w&&w.hp<=0)swFree(a,`<b>Libéré</b> — ${N(w)} s'effondre ; ${N(a)} s'extirpe de sa carcasse, couvert de bile.`)}
function swAct(a,k){const w=a.bf.sw;if(!w)return;
 if(k==='atk'){swing(a,w,C,{dis:1,ab:'De l\\'intérieur',verb:'frappe à l\\'aveugle les entrailles {t}'});killed(w,C);swCheck(a);return}
 const s=hSave(a,'for',a.bf.swDC);if(s.ok)swFree(a,`<b>Libéré</b> — ${N(a)} écarte les chairs à la force des bras et jaillit hors ${de(w)}.${s.t}`);else clog(`<b>Englouti</b> — ${N(a)} pousse contre les parois, qui ne cèdent pas.${s.t}`,'bad')}
function parAct(a){const n=a.bf.parN||'Paralysé',st=a.bf.parS||'con',s=hSave(a,st,a.bf.parDC||12);
 if(s.ok){a.bf.par=0;a.bf.parI=C.turn;clog(`<b>${n}</b> — ${N(a)} ${st==='sag'?'chasse le chant de son esprit et reprend ses sens':'force ses muscles raidis et se libère'} !${s.t}`,'heal');return true}
 a.bf.par--;clog(`<b>${n}</b> — ${N(a)} ${st==='sag'?'reste perdu dans le chant':'n\\'arrive pas à bouger'} et perd son tour.${s.t}`,'bad');if(a.bf.par<=0){a.bf.par=0;a.bf.parI=C.turn+1;clog(`${n} : l'effet se dissipe sur ${N(a)}.`,'sys')}return false}
const canPar=a=>""")
# paralysie du héros : 2 tours max, jet à chaque tour
rep("else{t.bf.par=1;t.bf.parN='Paralysé';c.log(`<b>Paralysie</b> — Les membres ${de(t)} se raidissent d'un coup.${s.t}`,'bad')}",
    "else{t.bf.par=C&&t===C.a?2:1;t.bf.parN='Paralysé';t.bf.parS='con';t.bf.parDC=dc;c.log(`<b>Paralysie</b> — Les membres ${de(t)} se raidissent d'un coup.${s.t}`,'bad')}")
rep("else{a.bf.par=1;a.bf.parN='Envoûté';","else{a.bf.par=2;a.bf.parN='Envoûté';a.bf.parS='sag';a.bf.parDC=dc;")
rep("\n if(a.bf.par&&a.hp>0){const n=a.bf.parN||'Paralysé';a.bf.par=0;a.bf.parI=C.turn;clog(`<b>${n}</b> — ${N(a)} ne peut pas bouger et perd son tour !`,'bad');enemyTurn()}\n}","\n}")

# acide de l'englouti à chaque tour, recraché au bout de 4 tours
rep("function tick(x){if(x.bf.poison>0){",
"""function tick(x){if(x.bf.sw){const w=x.bf.sw;if(w.hp<=0)swCheck(x);else{const p=d(x.bf.swD||2,6);x.hp=Math.max(0,x.hp-p);clog(`<b>Englouti</b> — Les sucs ${de(w)} rongent ${N(x)} : <span class="c-he">${dg(p)}</span>.`,'bad');if(x.hp<=0&&!x.dead){x.dead=1;clog(`${N(x)} est digéré par ${N(w)}.`,'sys')}else if(--x.bf.swT<=0)swFree(x,`${N(w)} se tord et recrache ${N(x)} dans un flot de bile.`)}}if(x.bf.poison>0){""")
# les autres monstres ne peuvent pas atteindre le héros englouti ; l'avaleur digère
rep("  if(!b.isH)monTurn0(b);\n","  if(a.bf.sw&&a.bf.sw.hp>0){if(a.bf.sw!==b&&R(3)===0)clog(`${N(b)} tourne autour ${de(a.bf.sw)} sans pouvoir atteindre ${N(a)}.`,'sys');continue}\n  if(!b.isH)monTurn0(b);\n")

# actions du héros
rep("  if(v==='def')doDefend(a);",
"""  if(a.bf.sw&&!['swatk','swout'].includes(v))return;if(a.bf.par>0&&v!=='parx')return;
  if(v==='parx'){if(parAct(a)){render();return}}
  else if(v==='swatk')swAct(a,'atk');else if(v==='swout')swAct(a,'out');
  else if(v==='def')doDefend(a);""")
# interface
rep(" else{const D=C.busy?'disabled':'';const ab=a.abs.filter(x=>x.l<=a.lvl);\n  acts=",
""" else if(a.bf.sw&&a.bf.sw.hp>0){const D=C.busy?'disabled':'',w=a.bf.sw;acts=`<div class="cstate"><b>Englouti par ${esc(w.name)}</b> — l'acide te ronge à chaque tour. Plus rien d'autre ne peut t'atteindre.</div>`+cbtn(`data-a="act" data-v="swatk" ${D}`,'sword','Frapper de l\\'intérieur',`désavantage · ${a.dmg.join('d')}${sg(a.db)} dmg`,'main')+cbtn(`data-a="act" data-v="swout" ${D}`,'flee','T\\'extirper',`jet de FOR · DD ${a.bf.swDC}`)}
 else if(a.bf.par>0){const D=C.busy?'disabled':'',sg2=a.bf.parS==='sag';acts=`<div class="cstate"><b>${a.bf.parN||'Paralysé'}</b> — ${sg2?'le chant t\\'engourdit l\\'esprit':'tes membres ne répondent plus'}. Les ennemis te frappent avec avantage.</div>`+cbtn(`data-a="act" data-v="parx" ${D}`,sg2?'swirl':'shield',sg2?'Reprendre tes esprits':'Forcer tes muscles',`jet de ${sg2?'SAG':'CON'} · DD ${a.bf.parDC||12} · ${a.bf.par} tour${a.bf.par>1?'s':''} au plus`,'main')}
 else{const D=C.busy?'disabled':'';const ab=a.abs.filter(x=>x.l<=a.lvl);
  acts=""")
# badges
rep("if(x.bf.par)t.push(x.bf.parN||'Paralysé');",
    "if(x.bf.par)t.push(tip('⛓ '+(x.bf.parN||'Paralysé')+(x.bf.par>1?` (${x.bf.par} t.)`:''),x.bf.parS==='sag'?'Un chant envoûtant te fige. Les ennemis te frappent avec avantage. Jet de SAG pour te reprendre.':'Tes membres sont raidis. Les ennemis te frappent avec avantage. Jet de CON pour te libérer.'));if(x.bf.sw&&x.bf.sw.hp>0)t.push(tip(`🜂 Englouti (${x.bf.swT} t.)`,`Avalé par ${esc(x.bf.sw.name)}. L'acide te ronge à chaque tour, mais les autres ennemis ne peuvent plus t'atteindre. Frappe de l'intérieur (désavantage) ou force la sortie (FOR).`));if(C&&C.a&&C.a.bf.sw===x&&x.hp>0)t.push(`A englouti ${esc(C.a.name)}`);")
rep("if(x.bf.poison>0)t.push(`Empoisonné (${x.bf.poison} tours)`);",
    "if(x.bf.poison>0)t.push(x.bf.pk==='acide'?`Rongé par l'acide (${x.bf.poison} t.)`:tip(`☠ Empoisonné (${x.bf.poison} t.)`,'Le poison te ronge à chaque tour. Un antidote l\\'arrête.'));")
# style
s=s.replace("</style>",".cstate{width:100%;padding:10px 12px;margin:0 0 8px;border:1px solid #8a5a2b;border-radius:8px;background:rgba(122,26,20,.08);font-size:.95em}\n.fc.fswal .fcimg img{filter:sepia(.6) hue-rotate(40deg) saturate(1.6) brightness(.55)}\n</style>",1)
rep("return `<div class=\"card fc${sel?' fsel':''}","return `<div class=\"card fc${x.bf&&x.bf.sw&&x.bf.sw.hp>0?' fswal':''}${sel?' fsel':''}")
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-19 08h40'",s)
open(P,'w').write(s);print('ok')
