# Modificateurs de brèche, fournitures + énigmes libres, bestiaire, brèche rouge, parangon, marchand de l'Abîme, monstres uniques de chasse
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a);assert n==cnt,(n,a[:100]);s=s.replace(a,b)

# ================= données et fonctions =================
rep("const mpool=()=>Object.keys(MON).filter(n=>!MHIDE.includes(n));","const mpool=()=>Object.keys(MON).filter(n=>!MHIDE.includes(n));"+r"""
/* --- modificateurs de brèche --- */
const GMOD={brume:['Brume épaisse',"−2 à ton attaque. +50 % d'or."],rage:['Monstres enragés',"Les monstres frappent plus fort. +30 % d'XP."],horde:['Horde',"Des groupes plus nombreux. +25 % d'XP."],elites:["Nid d'élites","Quatre fois plus de monstres d'élite."],tresor:['Filon de mana','Monstres +15 % PV. Butin plus fréquent.'],colosse:['Gardien colossal','Le gardien a +35 % PV. Il garde un objet rare ou mieux.'],fragile:['Brèche affaiblie',"Monstres −20 % PV. −25 % d'XP et d'or."],calme:['Brèche paisible','Plus de curios, moins de combats.'],sang:['Lune de sang',"Les monstres drainent ta vie. +40 % d'XP et d'or."],arcane:['Courant arcanique','Tes sorts font +20 % de dégâts.']};
const gmods=dj=>dj&&dj.mods||[];
const gmTags=dj=>gmods(dj).map(k=>`<span class="tag gmod">${tip(GMOD[k][0],GMOD[k][1])}</span>`).join('');
const pickMods=()=>{const k=Object.keys(GMOD),a=[pick(k)];if(R(100)<40)a.push(pick(k.filter(x=>x!==a[0])));return a};
function gmApply(r,boss,a,foes){const dj=findDJ(r.id),m=gmods(dj);if(!m.length)return;const hp=(f,x)=>{f.hp=f.maxhp=Math.max(1,Math.round(f.maxhp*x))},rw=(f,x,g)=>{f.xp=Math.round(f.xp*x);f.gold=Math.round(f.gold*(g==null?x:g))};
 for(const f of foes){if(m.includes('brume'))rw(f,1,1.5);if(m.includes('rage')){f.db+=2+Math.floor(f.lvl/8);rw(f,1.3,1)}if(m.includes('horde'))rw(f,1.25,1);if(m.includes('tresor')){hp(f,1.15);f.lb=1}if(m.includes('fragile')){hp(f,.8);rw(f,.75)}if(m.includes('sang')){f.tr=f.tr||[];if(!f.tr.includes('drain'))f.tr=f.tr.concat('drain');rw(f,1.4)}}
 if(boss&&foes[0]){if(m.includes('colosse')){hp(foes[0],1.35);foes[0].rare=1}if(dj.red){hp(foes[0],1.3);foes[0].atk++}}
 if(m.includes('brume'))a.atk-=2;if(m.includes('arcane'))a.bf.arc=1}
/* --- fournitures d'expédition --- */
const KIT={torche:['Torche',"Éloigne les bêtes et éclaire les runes. En combat : brûle la cible et bloque sa régénération.",20],cle:['Clé de squelette','Ouvre les serrures et les chaînes.',35],herbes:['Herbes médicinales','Soignent sans risque. En combat : rendent quelques PV.',25],eau:['Eau bénite',"Purifie les autels et les failles. En combat : brûle les morts-vivants.",40],antidote:['Antidote','En combat : guérit le poison. Rend aussi les eaux douteuses buvables.',20]};
const kitP=k=>KIT[k][2]+(S&&S.hero?S.hero.lvl*2:0);
const CKIT={coffre:{cle:'loot'},cadavre:{herbes:'potgold'},autel:{eau:'bless'},fontaine:{antidote:'heal'},cristal:{eau:'xp'},cocon:{torche:'captif'},prisonnier:{cle:'libere',eau:'menteur'},champis:{herbes:'herbe',antidote:'vigueur'},coffre2:{cle:'mimvu',torche:'mimfrap'},nid:{torche:'oeuf'},faille:{eau:'ferme'},stele:{torche:'savoir'},blesse:{herbes:'soin'}};
function kitUse(k,a,b){const L=a.lvl;
 if(k==='torche'){const x=d(2,6)+Math.floor(L/2);b.hp=Math.max(0,b.hp-x);b.bf.burn=3;clog(`<b>Torche</b> — ${N(a)} jette une torche enflammée sur ${N(b)} : <span class="c-hp">${dg(x)}</span>.${b.tags&&b.tags.includes('regen')?' <b>Ses chairs brûlées ne repoussent plus.</b>':''}`,'hit');killed(b,C)}
 else if(k==='eau'){const m=b.tags&&b.tags.includes('mort'),x=m?d(3,8)+L:d(1,6);b.hp=Math.max(0,b.hp-x);clog(`<b>Eau bénite</b> — ${N(a)} lance une fiole sur ${N(b)}${m?' : la chair morte grésille':''}. <span class="c-hp">${dg(x)}</span>.`,'hit');killed(b,C)}
 else if(k==='antidote'){a.bf.poison=0;clog(`<b>Antidote</b> — ${N(a)} avale l'antidote. Le poison reflue.`,'heal')}
 else if(k==='herbes'){const x=heal(a,d(2,6)+L);clog(`<b>Herbes</b> — ${N(a)} mâche des herbes amères : +<b>${x}</b> PV.`,'heal')}}
/* --- énigmes à réponse libre --- */
const norm=x=>(' '+String(x||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ')+' ').replace(/ (le|la|les|l|un|une|des|d|du|de|c|est|cest|ce|c est|reponse|je|dirais|pense|que|qu) /g,' ').replace(/ (le|la|les|l|un|une|des|d|du|de|c|est|ce) /g,' ').replace(/\s+/g,' ').trim();
function abcTxt(){const r=S.run,h=S.hero;if(!r||!r.acur)return;const c=ABC[r.acur.id],st=c.steps[r.acur.step];if(!st||!st.ask)return;const el=document.querySelector('#riddle'),raw=(el?el.value:'').trim().slice(0,60),v=norm(raw);if(!v)return;r.ab=r.ab||{};
 const ok=st.ask.acc.some(a=>v===a||(' '+v+' ').includes(' '+a+' '));hist(`Énigme « ${c.n} » : réponse « ${raw} » → ${ok?'juste':'fausse'}`);
 if(!ok&&!r.acur.tr){r.acur.tr=1;r.acur.msg=`« ${esc(raw)} »… Rien ne bouge. Il te reste une seule chance.`;save();render();return}
 r.acur.tr=0;const nx=ok?st.ask.ok:st.ask.ko;if(c.steps[nx]){r.acur.step=nx;r.acur.msg=`« ${esc(raw)} » : c'est juste.`;save();render();return}
 r.acur.msg='';const t=c.end[nx](r,h,abL(r.f));r.acur=null;r.log.push(`<b>${c.n}</b> — « ${esc(raw)} » : ${t}`);hist('Résultat : '+strip(t));save();render()}
/* --- bestiaire --- */
const FAM={betes:['Bêtes',['Rat géant','Loup','Chauve-souris géante','Araignée géante','Hibours',"Panthère d'éclipse",'Basilic','Wiverne','Hydre','Ver pourpre','Fourmi-soldat des brèches']],huma:['Humanoïdes et géants',['Gobelin','Gobelin chaman','Kobold sournois','Orque','Gnoll','Ogre','Troll','Cultiste du Dragon','Harpie','Minotaure','Méduse','Ettin','Géant du givre']],morts:['Morts-vivants',['Squelette','Goule','Ombre','Spectre','Liche mineure','Vampire','Banshie','Liche ancienne']],elem:['Élémentaires et créations',['Vase grise','Pouding noir','Mimique','Golem de pierre','Salamandre','Élémentaire de feu','Golem de fer']],drag:['Dragons et chimères',['Manticore','Jeune dragon','Chimère','Dragon rouge adulte']],abys:['Démons et aberrations',['Rakshasa',"Dévoreur d'esprit",'Vrock','Œil des profondeurs',"Horreur de l'Abîme"]]};
const BEST_SEE=5,BEST_ST=25;
const famOf=n=>Object.keys(FAM).find(k=>FAM[k][1].includes(n));
const famDone=(h,f)=>FAM[f][1].every(n=>(h.best&&h.best[n]||0)>=BEST_ST);
const mkey=x=>x.mk||lpre(MON,x.base||x.name||'');
function bestKill(A){const h=S.hero;if(!h)return;h.best=h.best||{};for(const x of A){const k=mkey(x);if(!k||!MON[k])continue;const b=(h.best[k]||0)+1;h.best[k]=b;if(b===BEST_SEE)addAct('codex','Bestiaire : '+k,'traits révélés');if(b===BEST_ST){addAct('codex',k+' étudié','+2 % de dégâts contre cette espèce');const f=famOf(k);if(f&&famDone(h,f)){addAct('codex','Famille étudiée : '+FAM[f][0],'+3 % de dégâts contre elle');news(`${h.name} a complété la famille « ${FAM[f][0]} » du bestiaire.`)}}}}
function bestMul(t){const h=S.hero;if(!h||!h.best||!t)return 1;const k=mkey(t);if(!k)return 1;let m=1;if((h.best[k]||0)>=BEST_ST)m+=.02;const f=famOf(k);if(f&&famDone(h,f))m+=.03;return m}
const bestHtml=()=>{const h=S.hero;if(!h)return '';const b=h.best||{};return `<h2 style="margin-top:26px">Bestiaire du Codex</h2><p class="dim small">Chaque monstre vaincu s'inscrit ici. ${BEST_SEE} victoires révèlent ses traits. ${BEST_ST} victoires le rendent « étudié » : +2 % de dégâts contre lui. Une famille entièrement étudiée donne +3 % de dégâts contre toute la famille.</p>${Object.entries(FAM).map(([k,[fn,L]])=>{const seen=L.filter(n=>b[n]).length;return `<h3 style="margin:16px 0 6px">${fn} <span class="small dim">${seen} / ${L.length}${famDone(h,k)?' · <b style="color:#2f7a2f">famille étudiée : +3 %</b>':''}</span></h3><table class="stack"><tbody>${L.map(n=>{const c=b[n]||0,tg=[...tagsFor(n).map(x=>x==='mort'?'Mort-vivant':'Régénération'),...trOf(n).map(t=>TRN[t]?tip(TRN[t][0],TRN[t][1]):'')].filter(Boolean);return `<tr><td>${c?`<b>${esc(n)}</b><div class="small dim">niveau ${MON[n][0]}</div>`:'<span class="dim">???</span>'}</td><td class="small">${c>=BEST_SEE?(tg.join(', ')||'—'):c?`<span class="dim">Traits révélés dans ${BEST_SEE-c} victoire${BEST_SEE-c>1?'s':''}</span>`:''}</td><td class="small">${c?`${c} vaincu${c>1?'s':''}`:''}${c>=BEST_ST?' · <b>étudié : +2 %</b>':''}</td></tr>`}).join('')}</tbody></table>`}).join('')}`};
/* --- brèche rouge hebdomadaire --- */
const REDR=[[5,10],[10,15],[15,20],[20,25],[25,30]],RED0=Date.UTC(2026,0,5,5),WK=7*864e5;
const weekId=()=>Math.floor((Date.now()-RED0)/WK);
function redGate(){const w=weekId();if(S.red&&S.red.week===w)return S.red;const [lo,hi]=REDR[((w%5)+5)%5],p=mpool().filter(n=>MON[n][0]<=hi&&MON[n][0]>=lo-1),bn=pick(p.slice().sort((a,b)=>MON[b][0]-MON[a][0]).slice(0,2)),ri=rIdx(hi);
 S.red={id:'red',week:w,gate:1,red:1,rank:RK[ri],ri,n:'La Brèche rouge',lo,hi,min:hi,max:hi,p,bn,mods:['rage','horde'],sealed:0};return S.red}
const redCard=()=>{const h=S.hero,g=redGate(),left=Math.max(1,Math.ceil((RED0+(g.week+1)*WK-Date.now())/864e5)),ok=h.lvl>=g.lo&&h.lvl<=g.hi,done=h.redW===g.week,used=h.redT===g.week;
 return `<div class="card redg"><div class="row"><span class="rk" style="font-size:20px;color:#ff6b5c;border-color:#ff6b5c">R</span><b style="flex:1">La Brèche rouge de la semaine</b></div><div class="small" style="margin-top:6px">Réservée aux niveaux <b>${g.lo} à ${g.hi}</b>. Tous les monstres sont au niveau ${g.hi}, ${djRooms(g)} salles + gardien renforcé, et aucun combat ne permet la fuite. <b>Une seule tentative par semaine.</b><br>Récompense : un objet légendaire, beaucoup d'XP et le titre « Survivant de la brèche rouge ».<br><span style="opacity:.8">${g.p.join(', ')}</span></div><div class="row" style="gap:4px;margin-top:6px">${gmTags(g)}</div><div class="small" style="margin-top:6px;opacity:.8">Se referme dans ${left} jour${left>1?'s':''}.</div>${done?'<p style="margin:8px 0 0"><b>Tu l\'as vaincue cette semaine.</b></p>':used?'<p class="small" style="margin:8px 0 0"><b>Tentative utilisée.</b> Une autre brèche rouge s\'ouvrira la semaine prochaine.</p>':!ok?`<p class="small" style="margin:8px 0 0"><b>Ton niveau (${h.lvl}) ne correspond pas.</b></p>`:'<button class="main" data-a="redgo">Entrer dans la brèche rouge</button>'}</div>`};
/* --- parangon --- */
const PARK={pui:['Puissance','+1 % de dégâts par point'],vig:['Vigueur','+5 PV max par point'],gar:['Garde','+1 CA tous les 4 points'],for:['Fortune',"+3 % d'or par point"]},PARMAX=20;
const parNeed=h=>Math.round(xpNext(29)*(2+.5*(h.par||0))/100)*100;
const parHtml=()=>{const h=S.hero;if(!h||h.lvl<30)return '';const pp=h.pp||{};return `<h3 style="margin-top:22px">Parangon</h3><div class="codex" style="margin-bottom:10px"><div class="cx">[ CODEX ]</div>Au-delà du niveau maximum, chaque exploit nourrit ton parangon. Les points sont rares : le premier demande ${parNeed({par:0}).toLocaleString('fr-CA')} XP, et chacun coûte davantage que le précédent. Parangon <b>${h.par||0}</b> · ${h.xp.toLocaleString('fr-CA')} / ${parNeed(h).toLocaleString('fr-CA')} XP · <b>${h.ppt||0}</b> point${(h.ppt||0)>1?'s':''} à placer.</div><div class="grid">${Object.entries(PARK).map(([k,[n,d2]])=>`<div class="card"><b>${n}</b> <span class="small dim">${pp[k]||0} / ${PARMAX}</span><div class="small dim">${d2}</div><button data-a="parpt" data-v="${k}" ${!h.ppt||(pp[k]||0)>=PARMAX?'disabled':''}>+1 point</button></div>`).join('')}</div>`};
/* --- marchand de l'Abîme --- */
function vendGen(L){const h=S.hero,it=[0,1,2].map(()=>makeItem(pick(['arme','armure','bouclier','tete','mains','pieds','cape','amulette','anneau']),L+1,Math.max(2,lootRar(15)),h.cls));return{items:it,kit:Object.keys(KIT).sort(()=>Math.random()-.5).slice(0,2),pot:2,blood:1}}
const vendHtml=r=>{const v=r.vend,h=S.hero;return `<div class="card" style="background:linear-gradient(160deg,#2a2112,#120d06);color:#f3e7c9;border-color:#a8822f"><div class="small" style="color:#e9b54e;letter-spacing:.08em">RENCONTRE RARE</div><h3 style="margin:2px 0 6px;color:#f3e3bf">Grimbald, la mimique marchande</h3><p style="margin:0 0 10px">Un coffre ouvre un œil. Puis deux. Puis une bouche pleine de dents. « Un client ! Enfin ! » Grimbald déroule une langue chargée de marchandises. « Tout est à vendre. Sauf moi. Surtout pas moi. »</p><p class="small" style="margin:0 0 8px">Tu as <b>${h.gold}</b> pièces d'or.</p>
 <table class="stack"><tbody>${v.items.map((i,k)=>`<tr><td>${itemHtml(i)}</td><td>${i.v*3} or</td><td><button data-a="vbuy" data-v="${k}" ${h.gold<i.v*3?'disabled':''}>Acheter</button></td></tr>`).join('')}
 ${v.pot?`<tr><td>Potion supérieure (${v.pot} en stock)</td><td>220 or</td><td><button data-a="vpot" ${h.gold<220?'disabled':''}>Acheter</button></td></tr>`:''}${v.kit.map(k=>`<tr><td>${KIT[k][0]}</td><td>${kitP(k)*2} or</td><td><button data-a="vkit" data-v="${k}" ${h.gold<kitP(k)*2?'disabled':''}>Acheter</button></td></tr>`).join('')}</tbody></table>
 <div class="acts" style="margin-top:10px">${v.blood?`<button data-a="vblood">« Paie en sang » : −40 % de tes PV pour un objet épique ou mieux</button>`:''}<button data-a="vatk">Attaquer Grimbald et prendre son stock</button><button class="main" data-a="vleave">Le saluer et repartir</button></div></div>`};
/* --- monstres uniques des terres sauvages --- */
const UNQH=[
 {n:'Le Protecteur de la forêt',i:"Les oiseaux se taisent. Les racines se soulèvent autour de tes pieds. <b>Le Protecteur de la forêt t'a trouvé.</b>",tr:['regen','brute','terreur'],sp:'Colère des racines',tele:'enfonce ses bras dans la terre ; tout le sous-bois se met à gronder…',spf:'fait jaillir une forêt de racines sous tes pieds',mv:["abat un bras de chêne sur {t}","enserre {t} dans ses racines","frappe {t} d'un tronc arraché"]},
 {n:'Gorgoth, roi des Collines',i:"Une ombre immense masque le soleil. <b>Gorgoth, roi des Collines, a senti ton odeur.</b>",tr:['brute','enrage','terreur'],sp:'Séisme',tele:'lève sa massue faite d\'un arbre entier au-dessus de sa tête…',spf:'abat sa massue et fend la colline en deux',mv:["écrase {t} sous sa massue","envoie voler {t} d'un revers","piétine {t}"]},
 {n:'La Dame du Marais',i:"La brume s'épaissit et chante ton nom. <b>La Dame du Marais a posé les yeux sur toi.</b>",tr:['malediction','drain','chant'],sp:'Chant de noyade',tele:'ouvre la bouche ; l\'eau du marais se met à monter…',spf:'chante, et l\'eau noire remplit tes poumons',mv:["griffe {t} de ses ongles noirs","effleure {t} d'une main glacée","murmure une malédiction au visage de {t}"]},
 {n:'Le Roc qui marche',i:"La montagne bouge. Puis elle se lève. <b>Le Roc qui marche a remarqué ta présence.</b>",tr:['carapace','brute','terreur'],sp:'Éboulement',tele:'se fige ; des pierres se détachent de la falaise au-dessus de toi…',spf:'fait s\'effondrer la falaise sur toi',mv:["abat un poing de granit sur {t}","écrase {t} contre la roche","balaie {t} d'un bras de pierre"]},
 {n:'Ignaroth, le Phénix noir',i:"Le ciel s'embrase de flammes noires. <b>Ignaroth, le Phénix noir, fond sur toi.</b>",tr:['brasier','drain','terreur'],sp:'Pluie de cendres',tele:'s\'élève haut dans le ciel et déploie ses ailes de feu noir…',spf:'fait pleuvoir des cendres brûlantes sur toi',mv:["lacère {t} de ses serres de braise","frappe {t} d'un coup d'aile enflammé","plonge sur {t} dans une gerbe de feu noir"]},
 {n:"L'Ombre d'Aurvandel",i:"Le Gouffre retient son souffle. Quelque chose d'immense ouvre les yeux. <b>L'Ombre d'Aurvandel s'est réveillée.</b>",tr:['esprit','terreur','intangible'],sp:'Souffle du néant',tele:'aspire toute la lumière du Gouffre…',spf:'souffle un néant qui efface tout sur son passage',mv:["referme sur {t} une mâchoire d'ombre","traverse {t} d'une griffe sans substance","fixe {t}, et {t} se sent disparaître"]}];
function unqFight(z){const h=S.hero,u=UNQH[z];MV[u.n]=u.mv;TELE[u.sp]=u.tele;SPF[u.sp]=u.spf;const m=mkBoss({name:u.n,lvl:45,hp:2600,ca:27,atk:24,dmg:[4,12],db:22,sp:{n:u.sp,every:3,dmg:[12,10],dc:32}});m.tr=u.tr.slice();m.unq=1;m.mk=null;
 hist(`Rencontre unique : ${u.n}`);startFight([m],{kind:'pve',intro:`<b>[ CODEX ] ALERTE</b> — ${u.i}`,fdc:16,back:'aventure',win:()=>{h.titles=h.titles||[];if(!h.titles.includes('Tueur de légendes'))h.titles.push('Tueur de légendes');news(`Incroyable : ${h.name} a terrassé ${u.n} !`);const it=makeItem(pick(['arme','armure','amulette','anneau','cape','tete']),h.lvl+5,4,h.cls);return monWin([m],{item:it})().concat(['<b>Titre obtenu : Tueur de légendes</b>'])}})}""")

rep("abSpread:2,mix:30,elite:6,","abSpread:2,mix:30,elite:6,abShop:4,uniq:15,")

# ================= 1. modificateurs =================
rep("return{id:'g'+(uid++),gate:1,rank:RK[r],ri:r,n:`Brèche de rang ${RK[r]} ${pick(PLACES)}`,min,max,p,bn,sealed,sb:sealed?R(SEALED.length):0}",
    "return{id:'g'+(uid++),gate:1,rank:RK[r],ri:r,n:`Brèche de rang ${RK[r]} ${pick(PLACES)}`,min,max,p,bn,sealed,sb:sealed?R(SEALED.length):0,mods:pickMods()}")
rep("function gateSetup(r,boss){return(a,foes)=>{","function gateSetup(r,boss){return(a,foes)=>{gmApply(r,boss,a,foes);")
rep("if(mul&&mul!==1)dmg=Math.round(dmg*mul);\n","if(mul&&mul!==1)dmg=Math.round(dmg*mul);if(u.bf&&u.bf.arc)dmg=Math.round(dmg*1.2);if(u.fx&&u.fx.pmul)dmg=Math.round(dmg*(1+u.fx.pmul));if(typeof C!=='undefined'&&C&&u===C.a&&C.o&&C.o.kind!=='pvp')dmg=Math.round(dmg*bestMul(t));\n")
rep("drop=A.some(x=>R(100)<(x.boss||x.elite||x.loot?100:28)),el=A.some(x=>x.elite||x.loot);return reward({xp:A.reduce((t,x)=>t+x.xp,0),gold:A.reduce((t,x)=>t+x.gold,0),item:drop?lootItem(boss?10:el?8:A.length>1?3:0):null",
    "drop=A.some(x=>R(100)<(x.boss||x.elite||x.loot?100:x.lb?45:28)),el=A.some(x=>x.elite||x.loot);bestKill(A);return reward({xp:A.reduce((t,x)=>t+x.xp,0),gold:A.reduce((t,x)=>t+x.gold,0),item:drop?(A.some(x=>x.rare)?makeItem(pick(['arme','armure','amulette','anneau','cape','tete']),S.hero.lvl,Math.max(2,lootRar(10)),S.hero.cls):lootItem(boss?10:el?8:A.length>1?3:0)):null")
rep("function enc(pool,L,n){","function enc(pool,L,n,er){")
rep("A.forEach(m=>{if(R(100)<BAL.elite)elite(m)})","A.forEach(m=>{if(R(100)<(er==null?BAL.elite:er))elite(m)})")
rep("if(rr>=BAL.curio){const cd=dj.p.filter(n=>MON[n][0]<=L+1),m=enc(cd.length?cd:dj.p,L,packSize()),gt=gtxt(m);startFight(m,{kind:'pve',back:'donjons',noFlee:dj.sealed?1:0,",
    "const gm=gmods(dj);if(rr>=(gm.includes('calme')?40:BAL.curio)){const cd=dj.p.filter(n=>MON[n][0]<=L+1),m=enc(cd.length?cd:dj.p,L,gm.includes('horde')?Math.min(3,packSize()+1):packSize(),gm.includes('elites')?BAL.elite*4:null),gt=gtxt(m);startFight(m,{kind:'pve',back:'donjons',noFlee:dj.sealed||dj.red?1:0,")
rep("${g.min>h.lvl+3?'<br><b style=\"color:#a02a1e\">Danger mortel pour ton rang</b>':''}</div>",
    "${g.min>h.lvl+3?'<br><b style=\"color:#a02a1e\">Danger mortel pour ton rang</b>':''}</div>${gmods(g).length?`<div class=\"row\" style=\"gap:4px;margin-top:6px\">${gmTags(g)}</div>`:''}")
rep(",r.camp?'<span class=\"tag\">Camp utilisé</span>':''].join('');",",r.camp?'<span class=\"tag\">Camp utilisé</span>':''].join('')+gmTags(dj);")
rep("const djBoss=dj=>dj.gate&&dj.bn?gateBoss(dj):dj.boss,djRooms=dj=>dj.gate&&dj.ri!=null?BAL.roomsBase+Math.floor(dj.ri/BAL.roomsDiv):dj.rooms;",
    "const djBoss=dj=>dj.gate&&dj.bn?gateBoss(dj):dj.boss,djRooms=dj=>dj.gate&&dj.ri!=null?BAL.roomsBase+Math.floor(dj.ri/BAL.roomsDiv)+(dj.red?1:0):dj.rooms;")

# ================= 2. fournitures et énigmes =================
rep(" const [l,st,dc,e1,e2]=c.ch[k];let ok=true,roll='';"," const kit=typeof k==='string'?k.slice(1):null,[l,st,dc,e1,e2]=kit?[`Utiliser : ${KIT[kit][0]}`,null,0,(CKIT[id]||{})[kit]]:c.ch[k];let ok=true,roll='';")
rep("curio:v=>{const r=S.run;if(!r||!r.cur)return;const t=curioDo(r,r.cur,+v);",
    "curio:v=>{const r=S.run,h=S.hero;if(!r||!r.cur)return;if(v[0]==='k'){const it=v.slice(1);h.kit=h.kit||{};if(!h.kit[it]||!KIT[it])return;if(!(CKIT[r.cur]||{})[it]){r.log.push(`${KIT[it][0]} : ça ne sert à rien ici.`);save();render();return}h.kit[it]--}const t=curioDo(r,r.cur,v[0]==='k'?v:+v);")
rep("<button data-a=\"curio\" data-v=\"-1\">Ignorer</button></div></div>`}",
    "${Object.keys(KIT).filter(q=>(h.kit||{})[q]>0).map(q=>`<button data-a=\"curio\" data-v=\"k${q}\" title=\"${esc(KIT[q][1])}\">Utiliser : ${KIT[q][0]} ×${h.kit[q]}</button>`).join('')}<button data-a=\"curio\" data-v=\"-1\">Ignorer</button></div></div>`}")
# énigmes
rep("ch:[{l:'Un trou',go:'s1'},{l:'Une ombre',go:'rate'},{l:'Une dette',go:'rate'},{l:'Ne pas répondre et partir',go:'part'}]",
    "ask:{acc:['trou','fosse','puits','tranchee','creux'],ok:'s1',ko:'rate'},ch:[{l:'Ne pas répondre et partir',go:'part'}]")
rep("ch:[{l:'Le vent',go:'rate'},{l:\"L'écho\",go:'s2'},{l:'Un miroir',go:'rate'}]","ask:{acc:['echo'],ok:'s2',ko:'rate'},ch:[]")
rep("ch:[{l:'Le dragon',go:'rate'},{l:'Le temps',go:'rate'},{l:\"L'être humain\",go:'gagne'}]","ask:{acc:['homme','humain','etre humain','humanite','personne','humains','hommes'],ok:'gagne',ko:'rate'},ch:[]")
rep("ch:[{l:'30',go:'rate'},{l:'36',go:'rate'},{l:'48',go:'s1'}]","ask:{acc:['48','quarante huit','quarantehuit'],ok:'s1',ko:'rate'},ch:[{l:\"Laisser l'horloge\",go:'part'}]")
rep("ch:[{l:'11',go:'rate'},{l:'13',go:'gagne'},{l:'16',go:'rate'}]","ask:{acc:['13','treize'],ok:'gagne',ko:'rate'},ch:[]")
rep("−1 CA jusqu'à ta sortie de l'Abîme.\"}}},\n miroir:","−1 CA jusqu'à ta sortie de l'Abîme.\"},part:()=>\"Tu laisses l'horloge à son silence.\"}},\n miroir:")
rep("<p style=\"margin:0 0 10px\">${st.t}</p><div class=\"acts\">${st.ch.map((x,k)=>`<button class=\"main\" data-a=\"acur\"",
    "<p style=\"margin:0 0 10px\">${st.t}</p>${st.ask?`<div class=\"row\" style=\"gap:8px;margin:0 0 10px\"><input id=\"riddle\" autocomplete=\"off\" maxlength=\"60\" placeholder=\"Ta réponse\" style=\"flex:1;min-width:160px\"><button class=\"main\" data-a=\"acurtxt\">Répondre</button></div>`:''}${r.acur.msg?`<p class=\"small\" style=\"color:#ffcf8a;margin:0 0 10px\">${r.acur.msg}</p>`:''}<div class=\"acts\">${st.ch.map((x,k)=>`<button class=\"main\" data-a=\"acur\"")
rep(" acur:v=>abcDo(v),"," acur:v=>abcDo(v),acurtxt:()=>abcTxt(),")
# fournitures en combat
rep("  else if(v.startsWith('pot')){","  else if(v.startsWith('kit')){const k=v.slice(3);h.kit=h.kit||{};if(!h.kit[k])return;h.kit[k]--;kitUse(k,a,b)}\n  else if(v.startsWith('pot')){")
rep("${cbtn(`data-a=\"act\" data-v=\"def\" ${D}`,'shield','Se défendre'",
    "${['torche','eau','herbes'].concat(a.bf.poison>0?['antidote']:[]).filter(k=>(h.kit||{})[k]>0).map(k=>cbtn(`data-a=\"act\" data-v=\"kit${k}\" ${D} title=\"${esc(KIT[k][1])}\"`,k==='herbes'||k==='antidote'?'heal':'burst',KIT[k][0],`×${h.kit[k]}`)).join('')}${cbtn(`data-a=\"act\" data-v=\"def\" ${D}`,'shield','Se défendre'")
# fuite des uniques
rep("dc=10+Math.floor(Math.max(...alive().map(f=>f.lvl))/2)+(alive().length-1)*2;","dc=C.o.fdc||(10+Math.floor(Math.max(...alive().map(f=>f.lvl))/2)+(alive().length-1)*2);")

# ================= 4. brèche rouge =================
rep("const findDJ=id=>id==='abyss'?abyssDJ(S.run&&S.run.f||1):DJ.find(x=>x.id===id)||(S.gates&&S.gates.list.find(x=>x.id===id));",
    "const findDJ=id=>id==='abyss'?abyssDJ(S.run&&S.run.f||1):id==='red'?(S.red&&S.red.id==='red'?S.red:null):DJ.find(x=>x.id===id)||(S.gates&&S.gates.list.find(x=>x.id===id));")
rep("  return monWin(A)()},lose:()=>{S.run=null;return['La brèche te recrache, brisé.']}});return}",
    "  if(dj.red){h.redW=dj.week;h.titles=h.titles||[];const nt=!h.titles.includes('Survivant de la brèche rouge');if(nt)h.titles.push('Survivant de la brèche rouge');news(`${h.name} a survécu à la Brèche rouge de la semaine !`);const it=makeItem(pick(['arme','armure','amulette','anneau','cape','tete']),dj.hi+2,4,h.cls);return monWin(A,{item:it,xp:Math.round(A.reduce((t,x)=>t+x.xp,0)*3)})().concat(nt?['<b>Titre obtenu : Survivant de la brèche rouge</b>']:[])}\n  return monWin(A)()},lose:()=>{S.run=null;return['La brèche te recrache, brisé.']}});return}")

# ================= 5. parangon =================
rep(" return out;\n}\nconst lootRar="," if(h.lvl>=30){if(h.par==null){h.par=0;h.pp={};h.ppt=0;h.xp=Math.min(h.xp,parNeed(h)-1)}while(h.xp>=parNeed(h)&&h.par<PARMAX*4){h.xp-=parNeed(h);h.par++;h.ppt=(h.ppt||0)+1;out.push(`<b class=\"r5\">[CODEX] PARANGON ${h.par} !</b> +1 point de parangon (onglet Personnage).`);news(`${h.name} atteint le parangon ${h.par}.`);addAct('lvl',`Parangon ${h.par}`,'+1 point de parangon')}}\n return out;\n}\nconst lootRar=")
rep(" f.crit=Math.min(2,f.crit);return f}"," const pp=h.pp||{};f.pmul=(pp.pui||0)/100;f.pv+=5*(pp.vig||0);f.ca+=Math.floor((pp.gar||0)/4);f.gold+=3*(pp.for||0);\n f.crit=Math.min(2,f.crit);return f}")
rep("<i style=\"width:${h.lvl<30?clamp(h.xp/xpNext(h.lvl)*100,0,100):100}%;","<i style=\"width:${h.lvl<30?clamp(h.xp/xpNext(h.lvl)*100,0,100):clamp(h.xp/parNeed(h)*100,0,100)}%;")
rep("${h.lvl<30?`${h.xp} / ${xpNext(h.lvl)} XP`:'Niveau max'}","${h.lvl<30?`${h.xp} / ${xpNext(h.lvl)} XP`:`Parangon ${h.par||0} · ${h.xp} / ${parNeed(h)} XP`}")

# dégâts : parangon et bestiaire sur les attaques d'arme
rep(" if(u.fx||u.isH){if(hasT(t,'carapace'))"," if(u.fx&&u.fx.pmul){dmg=Math.round(dmg*(1+u.fx.pmul));parts.push(`parangon +${Math.round(u.fx.pmul*100)} %`)}if(C&&u===C.a&&C.o&&C.o.kind!=='pvp'){const bm=bestMul(t);if(bm>1){dmg=Math.round(dmg*bm);parts.push(`bestiaire +${Math.round((bm-1)*100)} %`)}}\n if(u.fx||u.isH){if(hasT(t,'carapace'))")

# ================= 6. marchand de l'Abîme, uniques =================
rep(" r.room++;if(r.room>1)roomRegen();\n const rr=R(100);hist(`Abîme étage",
    " r.room++;if(r.room>1)roomRegen();\n if(!r.vendDone&&f>=3&&R(100)<BAL.abShop){r.vendDone=1;r.vend=vendGen(L);r.log.push(`Étage ${f}, salle ${r.room} : une rencontre inattendue.`);hist(`Abîme étage ${f} : marchand-monstre`);save();go('donjon');return}\n const rr=R(100);hist(`Abîme étage")
rep(" else if(r.acur){const c=ABC[r.acur.id]"," else if(r.vend)body=vendHtml(r);\n else if(r.acur){const c=ABC[r.acur.id]")
rep("hunt:v=>{const z=ZONES[+v],h=S.hero,","hunt:v=>{const z=ZONES[+v],h=S.hero;if(h.lvl>=z.min&&R(1000)<BAL.uniq)return unqFight(+v);const ")
rep(" dnext:()=>dRoom(),",r""" dnext:()=>dRoom(),
 redgo:()=>{const h=S.hero,g=redGate();if(h.lvl<g.lo||h.lvl>g.hi||h.redT===g.week||S.run)return;h.redT=g.week;save();H.dungeon('red')},
 parpt:v=>{const h=S.hero;if(!h.ppt||!PARK[v])return;h.pp=h.pp||{};if((h.pp[v]||0)>=PARMAX)return;h.pp[v]=(h.pp[v]||0)+1;h.ppt--;save();render()},
 bkit:v=>{const h=S.hero;if(!KIT[v]||h.gold<kitP(v))return;h.gold-=kitP(v);h.kit=h.kit||{};h.kit[v]=(h.kit[v]||0)+1;save();render()},
 vbuy:v=>{const r=S.run,h=S.hero;if(!r||!r.vend)return;const it=r.vend.items[+v];if(!it||h.gold<it.v*3)return;h.gold-=it.v*3;h.inv.push(it);r.vend.items.splice(+v,1);r.log.push(`Grimbald te vend ${itemHtml(it)}. « Excellent choix ! Enfin, pour toi. »`);save();render()},
 vpot:()=>{const r=S.run,h=S.hero;if(!r||!r.vend||!r.vend.pot||h.gold<220)return;h.gold-=220;h.pots.sup++;r.vend.pot--;save();render()},
 vkit:v=>{const r=S.run,h=S.hero;if(!r||!r.vend||!KIT[v]||h.gold<kitP(v)*2)return;h.gold-=kitP(v)*2;h.kit=h.kit||{};h.kit[v]=(h.kit[v]||0)+1;save();render()},
 vblood:()=>{const r=S.run,h=S.hero;if(!r||!r.vend||!r.vend.blood)return;const x=Math.round(h.hp*.4);h.hp=Math.max(1,h.hp-x);r.vend.blood=0;const it=makeItem(pick(['arme','armure','amulette','anneau','cape','tete']),findDJ('abyss').min+2,Math.max(3,lootRar(25)),h.cls);h.inv.push(it);r.log.push(`Grimbald lèche le sang sur ta paume (−${x} PV). « Délicieux. » Il crache ${itemHtml(it)}.`);save();render()},
 vleave:()=>{const r=S.run;if(!r||!r.vend)return;r.vend=null;r.log.push("Grimbald referme son couvercle. « Reviens quand tu veux ! Enfin, si tu es encore vivant. »");save();render()},
 vatk:()=>{const r=S.run,h=S.hero;if(!r||!r.vend)return;const L=findDJ('abyss').min,stock=r.vend.items,m=elite(mkMon('Mimique',L+3));m.name=m.base='Grimbald, la mimique marchande';m.hp=m.maxhp=m.maxhp*2;m.loot=1;m.tr=['charge','acide'];r.vend=null;
  startFight([m],{kind:'pve',back:'donjons',setup:gateSetup(r,0),intro:"« Un voleur ! » Grimbald claque son couvercle et montre toutes ses dents.",win:()=>{stock.forEach(it=>h.inv.push(it));r.log.push('Tu as vaincu Grimbald et pris son stock.');return monWin([m])().concat(stock.map(it=>'stock de Grimbald : '+itemHtml(it)))},lose:()=>{S.run=null;return["L'Abîme te recrache vers la surface. Ton record est conservé."]},flee:()=>{S.run=null}})},""")
rep("const CBLOCK=['savei',","const CBLOCK=['redgo','parpt','bkit','vbuy','vpot','vkit','vblood','vleave','vatk','acurtxt','savei',")

# ================= vues : brèche rouge, bestiaire, parangon, boutique =================
rep("\nconst H={\n",r"""
{const _d=V.donjons;V.donjons=()=>{const o=_d(),i=o.indexOf('<div class="grid">');return i<0?o:o.slice(0,i)+`<div style="margin-bottom:14px">${redCard()}</div>`+o.slice(i)}}
{const _l=V.lore;V.lore=()=>_l()+bestHtml()}
{const _p=V.perso;V.perso=()=>_p()+parHtml()}
{const _m=V.marche;V.marche=()=>{const h=S.hero,o=_m(),k='<h3 style="margin-top:18px">Étal du forgeron</h3>';return o.replace(k,`<h3 style="margin-top:18px">Fournitures d'expédition</h3><p class="dim small">Certains curios réagissent à ces objets. À toi de découvrir lesquels.</p><div class="grid">${Object.entries(KIT).map(([q,[n,d2]])=>`<div class="card"><b>${n}</b><div class="small dim">${d2}</div><div class="small">Tu en as ${(h.kit||{})[q]||0}</div><button data-a="bkit" data-v="${q}" ${h.gold<kitP(q)?'disabled':''}>Acheter · ${kitP(q)} or</button></div>`).join('')}</div>`+k)}}
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target&&e.target.id==='riddle'){e.preventDefault();H.acurtxt()}});
const H={
""")

# CSS
rep("#main.vcombat .cside .cutil{","\n.tag.gmod{border-color:#6b4fa3;color:#4a2f80;background:#efe6ff}.card.redg{background:linear-gradient(160deg,#3a0f0c,#160605);color:#ffe2dc;border-color:#c2392b;box-shadow:0 0 18px #c2392b55}.card.redg .tag.gmod{background:#2a0f2a;color:#f0d0ff;border-color:#a06ad0}\n#main.vcombat .cside .cutil{")

open(P,'w').write(s)
print('ok')
