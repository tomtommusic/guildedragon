# Nouveaux monstres, traits de combat, groupes mixtes, élites, nouvelles zones et curios
import re,subprocess
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:80])
    s=s.replace(a,b)

# ---------- 1. Monstres ----------
newmon=subprocess.check_output(['node','/home/claude/guildedragon/tools/genmon.js']).decode().strip()
rep(" 'Golem de pierre':[11,70,17,8,[2,10],5],'Manticore':[12,68,16,9,[3,8],5],'Liche mineure':[14,74,17,10,[4,6],6],'Jeune dragon':[15,84,18,10,[2,10],7]\n};",
    " 'Golem de pierre':[11,70,17,8,[2,10],5],'Manticore':[12,68,16,9,[3,8],5],'Liche mineure':[14,74,17,10,[4,6],6],'Jeune dragon':[15,84,18,10,[2,10],7],\n "+newmon+"\n};"+r"""
/* --- traits des monstres : un comportement propre à chaque créature --- */
const MHIDE=['Mimique'];
const MTR={'Rat géant':['poison'],'Gobelin chaman':['soigneur'],'Gobelin':['vol'],'Loup':['meute'],'Kobold sournois':['charge'],'Orque':['enrage'],'Gnoll':['meute'],'Goule':['par'],'Ogre':['brute'],'Ombre':['intangible'],'Wiverne':['charge'],'Golem de pierre':['carapace'],'Manticore':['poison'],'Liche mineure':['malediction'],'Jeune dragon':['ignifuge'],
 'Chauve-souris géante':['esquive'],'Mimique':['charge'],'Araignée géante':['toile'],'Vase grise':['acide'],'Harpie':['chant'],'Cultiste du Dragon':['malediction'],'Hibours':['multi'],"Panthère d'éclipse":['esquive'],'Basilic':['petrif'],'Pouding noir':['scission','acide'],'Spectre':['drain','intangible'],'Minotaure':['charge','enrage'],'Salamandre':['brasier'],
 'Ettin':['multi'],'Élémentaire de feu':['brasier'],'Méduse':['petrif','poison'],'Hydre':['multi'],"Dévoreur d'esprit":['esprit','par'],'Géant du givre':['brute','givre'],'Fourmi-soldat des brèches':['meute','poison'],'Vampire':['drain'],'Golem de fer':['carapace','ignifuge'],'Banshie':['intangible','terreur'],'Chimère':['multi'],'Rakshasa':['antimagie','malediction'],'Vrock':['chant','poison'],'Œil des profondeurs':['rayons'],'Dragon rouge adulte':['terreur','ignifuge'],'Ver pourpre':['engloutir'],'Liche ancienne':['drain','terreur'],"Horreur de l'Abîme":['scission','esprit']};
const MSP={'Dragon rouge adulte':'Souffle de feu','Liche ancienne':'Rayon nécrotique'};
const TRN={poison:['Venin','Ses coups peuvent t\'empoisonner (sauvegarde de Constitution).'],par:['Paralysie','Ses coups peuvent te paralyser un tour (sauvegarde de Constitution).'],drain:['Drain de vie','Se soigne de la moitié des dégâts qu\'il t\'inflige.'],meute:['Meute','+2 à l\'attaque tant qu\'un de ses alliés est debout.'],charge:['Charge','Son premier coup du combat frappe avec deux fois plus de dés.'],multi:['Attaques multiples','Frappe deux fois par tour.'],enrage:['Rage','Frappe plus fort une fois sous la moitié de ses PV.'],esquive:['Insaisissable','Un coup d\'arme sur quatre ne touche que du vide.'],carapace:['Carapace','Réduit les dégâts des armes. Les sorts passent.'],intangible:['Intangible','Les armes le traversent en partie (−25 %). Les sorts passent.'],antimagie:['Antimagie','Ne subit que la moitié des dégâts des sorts.'],brasier:['Brasier','Brûle qui le frappe. Immunisé au feu, vulnérable au froid.'],givre:['Givre','Immunisé au froid, vulnérable au feu.'],ignifuge:['Ignifugé','Immunisé au feu.'],scission:['Scission','Se divise en deux une fois blessé.'],soigneur:['Soigneur','Soigne ses alliés blessés.'],chant:['Chant','Son chant peut te figer un tour (sauvegarde de Sagesse).'],petrif:['Regard pétrifiant','Son regard peut te ralentir (sauvegarde de Constitution).'],toile:['Toile','Peut t\'entraver dans sa toile (sauvegarde de Dextérité).'],acide:['Acide','Ronge ton armure : −1 CA par morsure, jusqu\'à −3.'],malediction:['Maléfice','Affaiblit tes attaques : −1, jusqu\'à −3 (sauvegarde de Sagesse).'],esprit:['Dévoreur','Chaque coup te vole de l\'énergie.'],terreur:['Terreur','Sa présence peut te glacer d\'effroi (sauvegarde de Sagesse).'],rayons:['Rayons','Chaque tour, un rayon différent.'],engloutir:['Engloutissement','Peut t\'avaler : l\'acide te ronge plusieurs tours (sauvegarde de Dextérité).'],vol:['Chapardeur','Vole ton or. Tu le récupères si tu le tues.'],brute:['Coups écrasants','Un coup sur trois frappe avec deux fois plus de dés.']};
const lpre=(o,n)=>{let b=null;for(const k in o)if(n.startsWith(k)&&(!b||k.length>b.length))b=k;return b};
const trOf=n=>{const k=lpre(MTR,n||'');return k?MTR[k].slice():[]};
const hasT=(x,k)=>!!(x&&x.tr&&x.tr.includes(k));
const mpool=()=>Object.keys(MON).filter(n=>!MHIDE.includes(n));""")

# mkMon : traits + souffle
rep("const hp=Math.round(b[1]*(1+BAL.monHp*k));return{name,lvl:L2,hp,maxhp:hp,ca:b[2]+Math.floor(k/BAL.monCa),atk:b[3]+Math.floor(k/BAL.monAtk),dmg:b[4],db:b[5]+Math.floor(k/BAL.monDb),bf:{},xp:monXp(L2),gold:d(1,L2*6)+L2*2};",
    "const hp=Math.round(b[1]*(1+BAL.monHp*k)),m={name,mk:name,lvl:L2,hp,maxhp:hp,ca:b[2]+Math.floor(k/BAL.monCa),atk:b[3]+Math.floor(k/BAL.monAtk),dmg:b[4],db:b[5]+Math.floor(k/BAL.monDb),bf:{},xp:monXp(L2),gold:d(1,L2*6)+L2*2};if(MSP[name])m.sp={n:MSP[name],every:4,dmg:[Math.max(2,Math.floor(L2/BAL.spDiv)),8],dc:10+Math.floor(L2/2)};return m;")

# images et textes : préfixe le plus long
rep("const monImg=n=>{if(!n)return null;const k=Object.keys(MIMG).find(k=>n.startsWith(k));",
    "const monImg=n=>{if(!n)return null;const k=lpre(MIMG,n);")
rep("function atkTxt(u){if(u.fam)return pick(WV[u.fam]);const k=Object.keys(MV).find(k=>u.name.includes(k));",
    "function atkTxt(u){if(u.fam)return pick(WV[u.fam]);const k=Object.keys(MV).filter(k=>u.name.includes(k)).sort((a,b)=>b.length-a.length)[0];")

# textes d'attaque
mv={
'Chauve-souris':["plonge sur {t} en piaillant","mord {t} au cou","griffe le visage de {t} au passage"],
'Gobelin chaman':["frappe {t} de son bâton à grelots","lance une poignée de poudre brûlante sur {t}","fait claquer une étincelle verte contre {t}"],
'Araignée':["plante ses crochets dans {t}","fouette {t} de ses longues pattes","bondit sur {t} depuis le plafond"],
'Vase grise':["s'abat sur {t} dans un bruit mouillé","enveloppe le bras de {t}","projette un jet de boue acide sur {t}"],
'Harpie':["lacère {t} de ses serres","fond sur {t} en hurlant","frappe {t} d'un coup d'aile"],
'Cultiste':["frappe {t} d'une dague courbe","récite une prière impie en griffant {t}","abat sa masse ornée d'écailles sur {t}"],
'Hibours':["serre {t} entre ses pattes","donne un coup de bec à {t}","griffe {t} de toute sa masse"],
'Mimique':["referme sa gueule de bois sur {t}","fouette {t} d'une langue collante","se jette sur {t} dans un claquement de charnières"],
'Panthère':["bondit sur {t} d'un endroit où elle n'était pas","fouette {t} de ses tentacules","lacère {t} de ses griffes"],
'Basilic':["mord {t} de ses crocs jaunis","fouette {t} de sa queue écailleuse","charge {t} tête baissée"],
'Pouding':["s'étale sur {t}","frappe {t} d'un pseudopode brûlant","engloutit la jambe de {t}"],
'Spectre':["traverse {t} d'une main glacée","hurle au visage de {t}","effleure {t} et lui vole sa chaleur"],
'Minotaure':["abat sa grande hache sur {t}","encorne {t}","piétine {t} de ses sabots"],
'Salamandre':["fouette {t} de sa queue enflammée","frappe {t} de sa lance chauffée à blanc","mord {t} dans une gerbe d'étincelles"],
'Ettin':["abat ses deux massues sur {t}","frappe {t} pendant que l'autre tête rit","écrase {t} sous son poing"],
'Élémentaire de feu':["enveloppe {t} de flammes","frappe {t} d'un poing de braise","s'abat sur {t} comme un incendie"],
'Méduse':["mord {t} de ses cheveux-serpents","décoche une flèche sur {t}","frappe {t} de sa dague"],
'Hydre':["mord {t} d'une de ses têtes","referme deux mâchoires sur {t}","fouette {t} d'un long cou écailleux"],
'Dévoreur':["enfonce ses tentacules dans le crâne de {t}","frappe l'esprit de {t} d'une onde silencieuse","griffe {t} de ses longs doigts violets"],
'Géant du givre':["abat sa hache de glace sur {t}","lance un bloc de glace sur {t}","piétine {t}"],
'Fourmi':["referme ses mandibules sur {t}","pique {t} de son dard","charge {t} dans un cliquetis de carapace"],
'Vampire':["mord {t} à la gorge","griffe {t} d'une main pâle","frappe {t} avec une force inhumaine"],
'Golem de fer':["abat son poing de fer sur {t}","frappe {t} de son épée d'acier","souffle une vapeur brûlante sur {t}"],
'Banshie':["hurle sa douleur au visage de {t}","effleure {t} de doigts glacés","traverse {t} en sanglotant"],
'Chimère':["mord {t} de sa tête de lion","encorne {t} de sa tête de bouc","crache une gerbe de feu sur {t}"],
'Rakshasa':["lacère {t} de ses griffes","frappe {t} d'un éclair violet","murmure une malédiction en griffant {t}"],
'Vrock':["lacère {t} de ses serres","frappe {t} de son bec","fond sur {t} dans une pluie de plumes"],
'Œil':["fixe {t} d'un rayon brûlant","mord {t} de sa large gueule","frappe {t} d'un rayon de force"],
'Dragon rouge':["referme ses mâchoires sur {t}","balaie {t} de sa queue","lacère {t} de ses griffes"],
'Ver pourpre':["s'abat sur {t} de toute sa masse","mord {t} de sa gueule immense","pique {t} de son dard empoisonné"],
'Liche ancienne':["projette un trait de nuit sur {t}","touche {t} d'une main décharnée","murmure un mot qui fait saigner {t}"],
'Horreur':["déchire {t} de ses membres trop nombreux","hurle dans l'esprit de {t}","referme sur {t} une mâchoire qui n'a pas de fond"]}
mvs=','.join("'%s':[%s]"%(k.replace("'","\\'"),','.join('"%s"'%x for x in v)) for k,v in mv.items())
rep("const MV={'Matriarche':","const MV={"+mvs+",'Matriarche':")

# mort-vivants, régénération
rep("const TAGK={mort:['Squelette','Goule','Ombre','Liche','Ysmaël','Chevalier sans visage'],regen:['Troll']};",
    "const TAGK={mort:['Squelette','Goule','Ombre','Liche','Ysmaël','Chevalier sans visage','Spectre','Vampire','Banshie'],regen:['Troll','Hydre']};")

# résistances élémentaires
rep("function dmult(t,dt,c){if(!dt||!t.tags)return[1,''];",
    """const TRES={brasier:{feu:0,froid:1.5},givre:{froid:0,feu:1.5},ignifuge:{feu:0}};
function dmult(t,dt,c){if(!dt||!t.tags)return[1,''];if(t.tr)for(const k of t.tr){const m=TRES[k]&&TRES[k][dt];if(m!=null)return m===0?[0,` <b>${esc(t.name)} est immunisé ${dt==='feu'?'au feu':'au froid'} !</b>`]:[m,` <b>Vulnérable ${dt==='feu'?'au feu':'au froid'} : ×1,5 !</b>`]}""")

# sorts : antimagie, immunité
rep(" const [mu,mn]=dmult(t,SPDT[name],c);dmg=Math.max(1,Math.round(dmg*mu));",
    " let [mu,mn]=dmult(t,SPDT[name],c);dmg=Math.max(mu===0?0:1,Math.round(dmg*mu));if(hasT(t,'antimagie')&&dmg>1){dmg=Math.round(dmg/2);mn+=' <i>Antimagie : la moitié du sort se dissipe.</i>'}")

# swing : affichage des effets temporaires, esquive, carapace, intangible, effets au toucher
rep("const ap=ATKSRC.filter(([k])=>u.bf[k]).map(([k,n,v])=>`${sg(v)} ${n}`);if(o.atk)",
    "const ap=ATKSRC.filter(([k])=>u.bf[k]).map(([k,n,v])=>`${sg(v)} ${n}`);if(u.bf.tm)u.bf.tm.filter(e=>e.k==='atk').forEach(e=>ap.push(`${sg(e.v)} ${e.n}`));if(o.atk)")
rep(" const wr=d(u.dmg[0]*(o.mult||1)*(crit?2:1),u.dmg[1]),parts=",
    " if(!crit&&(u.fx||u.isH)&&hasT(t,'esquive')&&R(100)<25){c.log(txt+' <span class=\"c-miss\">'+fill(pick(['Le coup traverse une image : {t} était déjà ailleurs.','{t} se dérobe au tout dernier instant.']),u,t)+' <i>(insaisissable)</i></span>','miss');return false}\n const wr=d(u.dmg[0]*(o.mult||1)*(crit?2:1),u.dmg[1]),parts=")
rep(" if(u.dm)dmg=Math.round(dmg*u.dm);",
    " if(u.fx||u.isH){if(hasT(t,'carapace')){const x=2+Math.floor(t.lvl/6);dmg-=x;parts.push(`carapace −${x}`)}if(hasT(t,'intangible')){dmg=Math.round(dmg*.75);parts.push('intangible −25 %')}}if(u.dm)dmg=Math.round(dmg*u.dm);")
rep("killed(t,c);heroAfter(u,t,c,dmg,o);return true;\n}",
    "killed(t,c);heroAfter(u,t,c,dmg,o);trHit(u,t,c,dmg,o);return true;\n}"+r"""
/* --- traits : sauvegardes et effets temporaires sur le héros --- */
function hSave(t,st,dc){const x=d(1,20),b=mod((t.st||{})[st]||10)+prof(t.lvl)+(t.fx?t.fx.save:0);return{ok:x+b>=dc,t:` <span class="dim small">(sauvegarde de ${STN[st]} ${x+b} contre DD ${dc})</span>`}}
function addTm(x,k,v,t,n,mx){x.bf.tm=x.bf.tm||[];let e=x.bf.tm.find(e=>e.n===n&&e.k===k);if(e){const nv=mx?Math.max(-mx,e.v+v):e.v;x.bf[k]=(x.bf[k]||0)+(nv-e.v);e.v=nv;e.t=Math.max(e.t,t);e.fr=1;return}x.bf[k]=(x.bf[k]||0)+v;x.bf.tm.push({k,v,t,n,fr:1})}
function tmTick(x){if(!x.bf.tm)return;for(const e of x.bf.tm.slice()){if(e.fr){e.fr=0;continue}if(--e.t<=0){x.bf[e.k]=(x.bf[e.k]||0)-e.v;x.bf.tm.splice(x.bf.tm.indexOf(e),1);clog(`${e.n} : l'effet se dissipe sur ${N(x)}.`,'sys')}}}
const canPar=a=>!a.bf.par&&!(a.bf.parI>=C.turn-1);
function trHit(u,t,c,dmg,o){
 if((u.fx||u.isH)&&hasT(t,'brasier')&&u.hp>0){const x=d(1,6)+Math.floor(t.lvl/4);u.hp=Math.max(0,u.hp-x);c.log(`<b>Brasier</b> — Frapper ${N(t)}, c'est mettre la main dans le feu : <span class="c-he">${dg(x)}</span> pour ${N(u)}.`,'bad')}
 if(!u.tr||!u.tr.length||!(t.fx||t.isH)||t.hp<=0)return;
 const L=u.lvl,dc=10+Math.floor(L/2);
 if(hasT(u,'drain')&&u.hp>0){const x=Math.min(u.maxhp-u.hp,Math.ceil(dmg/2));if(x>0){u.hp+=x;c.log(`<b>Drain de vie</b> — ${N(u)} se nourrit de la force ${de(t)} : +${x} PV.`,'bad')}}
 if(hasT(u,'esprit')&&t.maxmp){const x=Math.min(t.mp,2+Math.floor(L/6));if(x>0){t.mp-=x;c.log(`<b>Dévoreur</b> — ${N(u)} aspire ${x} points d'énergie ${de(t)}.`,'bad')}}
 if(hasT(u,'vol')&&C&&C.o&&C.o.kind!=='pvp'&&S.hero&&S.hero.gold>0){const g=Math.min(S.hero.gold,d(1,6)+L*2);S.hero.gold-=g;u.stolen=(u.stolen||0)+g;c.log(`<b>Chapardeur</b> — ${N(u)} arrache ${g} pièces d'or à ta bourse !`,'bad')}
 if(hasT(u,'poison')&&!t.bf.poison&&R(100)<40){const s=hSave(t,'con',dc);if(s.ok)c.log(`${N(t)} résiste au venin ${de(u)}.${s.t}`,'sys');else{t.bf.poison=2;t.bf.pd=1+Math.floor(L/8);c.log(`<b>Venin</b> — Le venin ${de(u)} brûle dans les veines ${de(t)} : empoisonné 2 tours.${s.t}`,'bad')}}
 if(hasT(u,'engloutir')&&!t.bf.poison&&R(100)<20){const s=hSave(t,'dex',dc);if(s.ok)c.log(`${N(t)} échappe de justesse à la gueule ${de(u)}.${s.t}`,'sys');else{t.bf.poison=3;t.bf.pd=2+Math.floor(L/8);c.log(`<b>Englouti !</b> — ${N(u)} avale ${N(t)} tout entier. L'acide le ronge pendant qu'il se débat pour sortir : 3 tours.${s.t}`,'bad')}}
 if(hasT(u,'par')&&canPar(t)&&R(100)<25){const s=hSave(t,'con',dc);if(s.ok)c.log(`${N(t)} sent ses membres s'engourdir, mais résiste.${s.t}`,'sys');else{t.bf.par=1;t.bf.parN='Paralysé';c.log(`<b>Paralysie</b> — Les membres ${de(t)} se raidissent d'un coup.${s.t}`,'bad')}}
 if(hasT(u,'toile')&&R(100)<35){const s=hSave(t,'dex',dc);if(s.ok)c.log(`${N(t)} arrache les fils collants avant qu'ils ne prennent.${s.t}`,'sys');else{addTm(t,'ca',-2,2,'Entravé');addTm(t,'atk',-2,2,'Entravé');c.log(`<b>Toile</b> — ${N(t)} est pris dans la soie : −2 CA et −2 à l'attaque pendant 2 tours.${s.t}`,'bad')}}
 if(hasT(u,'acide')&&R(100)<50){const e=(t.bf.tm||[]).find(e=>e.n==='Armure rongée');if(!e||e.v>-3){addTm(t,'ca',-1,99,'Armure rongée',3);c.log(`<b>Acide</b> — L'armure ${de(t)} fume et se perce : −1 CA jusqu'à la fin du combat.`,'bad')}}
 if(hasT(u,'malediction')&&R(100)<40){const e=(t.bf.tm||[]).find(e=>e.n==='Maléfice');if(!e||e.v>-3){const s=hSave(t,'sag',dc);if(s.ok)c.log(`${N(t)} chasse le murmure ${de(u)} de son esprit.${s.t}`,'sys');else{addTm(t,'atk',-1,99,'Maléfice',3);c.log(`<b>Maléfice</b> — Un murmure ${de(u)} s'accroche à ${N(t)} : −1 à l'attaque jusqu'à la fin du combat.${s.t}`,'bad')}}}
}
function monTurn0(b){
 if(hasT(b,'enrage')&&!b.enr&&b.hp<b.maxhp/2){b.enr=1;const x=2+Math.floor(b.lvl/6);b.db+=x;clog(`<b>Rage</b> — Blessé, ${N(b)} entre en furie : +${x} dégâts.`,'warn')}
 if(hasT(b,'scission')&&!b.spl&&!b.child&&b.hp<b.maxhp/2&&alive().length<5){b.spl=1;const m=mkMon(b.mk||b.base,b.lvl);m.hp=m.maxhp=Math.max(3,Math.round(b.maxhp*.35));m.child=1;m.atk=b.atk;m.db=Math.max(0,b.db-2);m.name=m.base=(b.base||b.name)+' (rejeton)';m.tags=b.tags;m.tr=b.tr;m.xp=Math.round(b.xp*.3);m.gold=0;C.foes.push(m);clog(`<b>Scission</b> — ${N(b)} se déchire en deux : un rejeton s'en détache !`,'bad')}
}
function monAct(b,a){
 const L=b.lvl,dc=10+Math.floor(L/2);
 if(hasT(b,'soigneur')&&(b.hcd||0)<=C.turn){const w=alive().filter(f=>f.hp<f.maxhp*.6).sort((x,y)=>x.hp/x.maxhp-y.hp/y.maxhp)[0];if(w){const x=Math.round(w.maxhp*.25);w.hp=Math.min(w.maxhp,w.hp+x);b.hcd=C.turn+3;clog(`<b>Prière noire</b> — ${N(b)} soigne ${w===b?'ses propres plaies':N(w)} : +${x} PV.`,'bad');return}}
 if(hasT(b,'chant')&&!b.sang&&canPar(a)){b.sang=1;const s=hSave(a,'sag',dc);if(s.ok)clog(`<b>Chant</b> — ${N(b)} entonne un chant envoûtant. ${N(a)} se bouche les oreilles à temps.${s.t}`,'sys');else{a.bf.par=1;a.bf.parN='Envoûté';clog(`<b>Chant</b> — ${N(b)} entonne un chant envoûtant. ${N(a)} baisse son arme, les yeux dans le vague.${s.t}`,'bad')}return}
 if(hasT(b,'petrif')&&R(100)<30&&!(a.bf.tm||[]).some(e=>e.n==='Pétrification')){const s=hSave(a,'con',dc);if(s.ok)clog(`<b>Regard pétrifiant</b> — ${N(b)} plante ses yeux dans ceux ${de(a)}, qui détourne la tête à temps.${s.t}`,'sys');else{addTm(a,'ca',-2,2,'Pétrification');addTm(a,'atk',-2,2,'Pétrification');clog(`<b>Regard pétrifiant</b> — La peau ${de(a)} se couvre de pierre : −2 CA et −2 à l'attaque pendant 2 tours.${s.t}`,'bad')}return}
 if(hasT(b,'rayons')){const k=R(4);
  if(k===1){const s=hSave(a,'con',dc);if(s.ok)clog(`<b>Rayon de lenteur</b> — ${N(a)} roule hors du rayon.${s.t}`,'sys');else{addTm(a,'ca',-2,2,'Lenteur');addTm(a,'atk',-2,2,'Lenteur');clog(`<b>Rayon de lenteur</b> — Le temps s'épaissit autour ${de(a)} : −2 CA et −2 à l'attaque pendant 2 tours.${s.t}`,'bad')}return}
  if(k===2){const s=hSave(a,'dex',dc),x=s.ok?0:Math.min(a.mp,4+Math.floor(L/4));if(x){a.mp-=x;clog(`<b>Rayon d'épuisement</b> — ${N(b)} vide ${N(a)} de ses forces : −${x} énergie.${s.t}`,'bad')}else clog(`<b>Rayon d'épuisement</b> — Le rayon frôle ${N(a)} sans l'atteindre.${s.t}`,'sys');return}
  if(k===3){const s=hSave(a,'sag',dc);if(s.ok)clog(`<b>Rayon de terreur</b> — ${N(a)} soutient le regard de l'œil.${s.t}`,'sys');else{addTm(a,'atk',-2,2,'Effroi');clog(`<b>Rayon de terreur</b> — Une peur sans nom saisit ${N(a)} : −2 à l'attaque pendant 2 tours.${s.t}`,'bad')}return}
  swing(b,a,C,{ab:'Rayon de désintégration',verb:'fixe {t} d\'un rayon vert qui ronge tout ce qu\'il touche'});return}
 const o={};if(hasT(b,'meute')&&alive().some(f=>f!==b)){o.atk=2;o.ab='Tactique de meute'}
 if(hasT(b,'charge')&&!b.chg1){b.chg1=1;o.mult=2;o.ab='Charge'}
 b.nat=(b.nat||0)+1;if(hasT(b,'brute')&&b.nat%3===0){o.mult=2;o.ab='Coup écrasant'}
 swing(b,a,C,o);
 if(hasT(b,'multi')&&a.hp>0&&b.hp>0)swing(b,a,C,{atk:-2,ab:'Seconde attaque'});
}""")

# vol récupéré à la mort
rep("function killed(t,c){if(t.hp<=0&&!t.dead){t.dead=1;c.log(fill(pick(KILLT),t,t),'sys')}}",
    "function killed(t,c){if(t.hp<=0&&!t.dead){t.dead=1;c.log(fill(pick(KILLT),t,t),'sys');if(t.stolen&&S.hero){S.hero.gold+=t.stolen;c.log(`Tu récupères les ${t.stolen} pièces que ${N(t)} t'avait volées.`,'heal');t.stolen=0}}}")

# startFight : traits + terreur
rep("foes.forEach(f=>{f.base=f.base||f.name;f.tags=f.isH?[]:tagsFor(f.base);cnt[f.base]=(cnt[f.base]||0)+1});",
    "foes.forEach(f=>{f.base=f.base||f.name;f.tags=f.isH?[]:tagsFor(f.base);if(!f.isH&&!f.tr)f.tr=trOf(f.base);cnt[f.base]=(cnt[f.base]||0)+1});")
rep(" if(o.intro)clog(o.intro,foes.some(f=>f.boss)?'bossin':'sys');",
    " if(o.intro)clog(o.intro,foes.some(f=>f.boss)?'bossin':'sys');\n if(o.kind!=='pvp'){const tf=foes.find(f=>hasT(f,'terreur'));if(tf){const s=hSave(a,'sag',10+Math.floor(tf.lvl/2));if(s.ok)clog(`<b>Terreur</b> — La présence ${de(tf)} pèse sur la salle, mais ${N(a)} tient bon.${s.t}`,'sys');else{addTm(a,'atk',-2,3,'Effroi');clog(`<b>Terreur</b> — La seule présence ${de(tf)} glace ${N(a)} d'effroi : −2 à l'attaque pendant 3 tours.${s.t}`,'bad')}}}")

# tour ennemi
rep("  if(b.mech==='reform'&&!b.ref&&b.hp<b.maxhp/2)",
    "  if(!b.isH)monTurn0(b);\n  if(b.mech==='reform'&&!b.ref&&b.hp<b.maxhp/2)")
rep("  if(b.isH)aiAct(b,a);else swing(b,a,C);",
    "  if(b.isH)aiAct(b,a);else monAct(b,a);")
rep("if(a.fx.mpr)a.mp=Math.min(a.maxmp,a.mp+a.fx.mpr)}check();C.turn++;\n}",
    "if(a.fx.mpr)a.mp=Math.min(a.maxmp,a.mp+a.fx.mpr)}tmTick(a);if(check())return;C.turn++;\n if(a.bf.par&&a.hp>0){const n=a.bf.parN||'Paralysé';a.bf.par=0;a.bf.parI=C.turn;clog(`<b>${n}</b> — ${N(a)} ne peut pas bouger et perd son tour !`,'bad');enemyTurn()}\n}")

# étiquettes
rep("if(x.tags&&x.tags.includes('mort'))t.push(",
    "if(x.elite)t.unshift('★ Élite');if(x.tr)x.tr.forEach(k=>{if(TRN[k])t.push(tip(TRN[k][0],TRN[k][1]))});if(x.bf.tm)x.bf.tm.forEach(e=>t.push(`${e.n} ${sg(e.v)} ${e.k==='ca'?'CA':'att.'}${e.t<50?` (${e.t} t.)`:''}`));if(x.bf.par)t.push(x.bf.parN||'Paralysé');if(x.stolen)t.push(`A volé ${x.stolen} po`);if(x.tags&&x.tags.includes('mort'))t.push(")

# ---------- 2. Groupes mixtes et élites ----------
rep("function pack(name,L,n){const A=Array.from({length:n},()=>mkMon(name,L));if(n>1)A.forEach(m=>weak(m,n));return A}",
    "function pack(name,L,n){const A=Array.from({length:n},()=>mkMon(name,L));if(n>1)A.forEach(m=>weak(m,n));return A}"+r"""
function elite(m){m.elite=1;m.name=m.base=m.name+" d'élite";m.hp=m.maxhp=Math.round(m.maxhp*1.6);m.ca++;m.atk++;m.db+=2;m.xp=Math.round(m.xp*2.5);m.gold=Math.round(m.gold*2.5);return m}
function enc(pool,L,n){pool=pool.filter(x=>!MHIDE.includes(x));const nm=pick(pool),oth=pool.filter(x=>x!==nm);let A;
 if(n>=2&&oth.length&&R(100)<BAL.mix)A=[...Array.from({length:n-1},()=>mkMon(nm,L)),mkMon(pick(oth),L)];else A=Array.from({length:n},()=>mkMon(nm,L));
 if(n>1)A.forEach(m=>weak(m,n));if(S.hero&&S.hero.lvl>=3)A.forEach(m=>{if(R(100)<BAL.elite)elite(m)});return A}""")
rep("abSpread:2,","abSpread:2,mix:30,elite:6,")
rep("drop=A.some(x=>R(100)<(x.boss?100:28));return reward({xp:A.reduce((t,x)=>t+x.xp,0),gold:A.reduce((t,x)=>t+x.gold,0),item:drop?lootItem(boss?10:A.length>1?3:0):null",
    "drop=A.some(x=>R(100)<(x.boss||x.elite||x.loot?100:28)),el=A.some(x=>x.elite||x.loot);return reward({xp:A.reduce((t,x)=>t+x.xp,0),gold:A.reduce((t,x)=>t+x.gold,0),item:drop?lootItem(boss?10:el?8:A.length>1?3:0):null")
rep("m=abMod(pack(pick(cd.length?cd:dj.p),L,abPackSize()))","m=abMod(enc(cd.length?cd:dj.p,L,abPackSize()))",2)
rep("m=pack(pick(cd.length?cd:dj.p),L,packSize())","m=enc(cd.length?cd:dj.p,L,packSize())")
rep("m=pack(pick(cand.length?cand:z.p),L,packSize())","m=enc(cand.length?cand:z.p,L,packSize())")
rep("rs=[Math.max(0,i-1),i,i,Math.min(5,i+1)],names=Object.keys(MON);","rs=[Math.max(0,i-1),i,i,Math.min(5,i+1)],names=mpool();")
rep("function abyssDJ(f){const L=abL(f),names=Object.keys(MON);","function abyssDJ(f){const L=abL(f),names=mpool();")

# ---------- 3. Zones de chasse et donjons ----------
rep("const ZONES=[{n:'Bois de Brumefosse',min:1,max:4,p:['Rat géant','Gobelin','Loup','Kobold sournois']},{n:'Collines grises',min:4,max:8,p:['Orque','Gnoll','Squelette','Ogre']},{n:\"Marais d'Ysmaël\",min:7,max:12,p:['Goule','Ombre','Troll','Ogre']},{n:'Pics de Sombrécaille',min:10,max:30,p:['Wiverne','Golem de pierre','Manticore','Liche mineure','Jeune dragon']}];",
    "const ZONES=[{n:'Bois de Brumefosse',min:1,max:4,p:['Rat géant','Gobelin','Loup','Kobold sournois','Chauve-souris géante','Araignée géante','Gobelin chaman']},{n:'Collines grises',min:4,max:8,p:['Orque','Gnoll','Squelette','Ogre','Harpie','Hibours','Vase grise','Cultiste du Dragon']},{n:\"Marais d'Ysmaël\",min:7,max:12,p:['Goule','Ombre','Troll','Ogre','Basilic','Pouding noir',\"Panthère d'éclipse\",'Spectre']},{n:'Pics de Sombrécaille',min:10,max:18,p:['Wiverne','Golem de pierre','Manticore','Liche mineure','Jeune dragon','Minotaure','Salamandre']},{n:'Terres de cendre',min:16,max:24,p:['Ettin','Élémentaire de feu','Méduse','Hydre',\"Dévoreur d'esprit\",'Géant du givre','Fourmi-soldat des brèches','Vampire','Golem de fer','Banshie']},{n:\"Gouffre d'Aurvandel\",min:22,max:30,p:['Chimère','Rakshasa','Vrock','Œil des profondeurs','Dragon rouge adulte','Ver pourpre','Liche ancienne',\"Horreur de l'Abîme\"]}];")
rep("p:['Rat géant','Gobelin','Kobold sournois','Loup'],adds:","p:['Rat géant','Gobelin','Kobold sournois','Loup','Chauve-souris géante','Araignée géante','Gobelin chaman'],adds:")
rep("p:['Squelette','Goule','Ombre'],adds:","p:['Squelette','Goule','Ombre','Cultiste du Dragon','Spectre'],adds:")
rep("p:['Troll','Wiverne','Golem de pierre','Manticore'],boss:","p:['Troll','Wiverne','Golem de pierre','Manticore','Minotaure','Salamandre','Basilic'],boss:")

open(P,'w').write(s)
print('ok')
