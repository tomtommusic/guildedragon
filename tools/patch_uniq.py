# Objets uniques à tous les niveaux : 18 par tranches de niveaux + 6 armes (une par famille), très rares
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
cat=r"""/* objets uniques des chasses et des brèches : 3 par tranche de 5 niveaux + 1 arme par famille (tous niveaux) */
const UNQI=[
 {id:'braco',lv:[1,5],slot:'tete',n:'Capuchon du Braconnier',af:{dex:1,init:2},pow:'premier',lore:"Il sent la fumée de bois et le lièvre volé. Son ancien propriétaire n'a jamais été pris."},
 {id:'taupe',lv:[1,5],slot:'anneau',n:'Anneau de la Taupe',af:{gold:2,con:1},pow:'econome',lore:"Trouvé au fond d'un terrier de kobold. Il a un faible pour l'or enfoui."},
 {id:'messager',lv:[1,5],slot:'pieds',n:'Bottes du Messager',af:{init:2,dex:1,pv:1},pow:'riposte',lore:"Le messager a livré sa dernière lettre. Les bottes, elles, n'ont jamais voulu s'arrêter."},
 {id:'pendu',lv:[6,10],slot:'cape',n:'Cape du Pendu',af:{save:2,dex:1,regen:1},pow:'phenix',lore:"La corde a cassé. Le pendu est reparti à pied, sans un mot, en laissant sa cape au gibet."},
 {id:'loupgris',lv:[6,10],slot:'amulette',n:'Dent du Loup gris',af:{atk:2,ls:1,for:1},pow:'fureur',lore:"Le croc d'un loup qui avait tué douze chasseurs. Il mord encore, parfois, quand on le serre trop fort."},
 {id:'fossoyeur',lv:[6,10],slot:'mains',n:'Gants du Fossoyeur',af:{dmg:2,con:1},pow:'soif',lore:"Ils ont creusé mille tombes. Ils savent exactement où frapper pour en remplir une de plus."},
 {id:'serments',lv:[11,15],slot:'armure',n:'Cotte des Sept Serments',af:{pv:2,ca:1,dr:1},pow:'egide',lore:"Sept chevaliers y ont gravé leur serment. Six les ont tenus."},
 {id:'archiviste',lv:[11,15],slot:'anneau',n:"Sceau de l'Archiviste",af:{main:2,mp:2},pow:'econome',lore:"Il a scellé les grimoires interdits de Brumefosse. Il se souvient de chaque page."},
 {id:'givre',lv:[11,15],slot:'tete',n:'Couronne de Givre',af:{save:2,mp:1,pv:1},pow:'phenix',lore:"Une reine l'a portée pendant cent hivers. Le froid ne l'a jamais quittée, ni la reine."},
 {id:'cendre',lv:[16,20],slot:'pieds',n:'Pas de Cendre',af:{init:2,dr:1,gold:1},pow:'tempete',lore:"Elles laissent des empreintes fumantes, même sur la pierre mouillée."},
 {id:'gorgone',lv:[16,20],slot:'amulette',n:'Œil de la Gorgone',af:{crit:1,atk:2,save:1},pow:'premier',lore:"Ne le regarde pas trop longtemps. Il te regarde, lui."},
 {id:'corbeau',lv:[16,20],slot:'cape',n:'Manteau du Corbeau',af:{ca:1,init:2,pot:1},pow:'riposte',lore:"Cousu de plumes noires qui frémissent avant chaque coup."},
 {id:'ettin',lv:[21,25],slot:'mains',n:"Poignes de l'Ettin",af:{dmg:2,atk:1,for:1},pow:'fureur',lore:"Les deux têtes de l'ettin se disputaient tout. Sauf qui frapperait le premier."},
 {id:'geant',lv:[21,25],slot:'armure',n:'Plastron du Géant de givre',af:{pv:3,dr:1,con:1},pow:'phenix',lore:"Taillé dans une seule plaque de glace éternelle. Il ne fond pas, même près du feu."},
 {id:'rakshasa',lv:[21,25],slot:'anneau',n:'Anneau du Rakshasa',af:{main:2,crit:1,ca:1},pow:'tempete',lore:"Un démon l'a perdu au jeu. Il le cherche encore, sous d'autres visages."},
 {id:'ysmael',lv:[26,30],slot:'tete',n:"Couronne d'Ysmaël",af:{main:2,mp:2,save:1},pow:'soif',lore:"Le roi-liche est tombé. Sa couronne, elle, cherche une nouvelle tête."},
 {id:'brasier',lv:[26,30],slot:'amulette',n:'Cœur de Brasier',af:{con:2,regen:2,pv:2},pow:'phenix',lore:"Il bat encore. Plus fort quand tu saignes."},
 {id:'abime',lv:[26,30],slot:'pieds',n:"Bottes de l'Abîme",af:{init:2,dr:2,dex:1},pow:'riposte',lore:"Elles ont marché au fond du gouffre et en sont remontées. Leur porteur, non."},
 {id:'w_lame',w:'lame',slot:'arme',n:'Brise-Serment',af:{main:2,atk:1,crit:1},pow:'fureur',lore:"L'épée d'un traître. Elle a appris à frapper dans le dos, puis de face."},
 {id:'w_dague',w:'dague',slot:'arme',n:'Dernier Murmure',af:{main:2,crit:1,ls:1},pow:'premier',lore:"On n'entend jamais le premier coup. Seulement le dernier soupir."},
 {id:'w_baton',w:'baton',slot:'arme',n:'Bâton des Mille Lunes',af:{main:2,atk:1,ls:1},pow:'econome',lore:"Chaque nuit, une nouvelle lune s'allume dans le cristal. Il en compte déjà neuf cent quatre-vingt-dix."},
 {id:'w_arc',w:'arc',slot:'arme',n:"Arc du Chasseur d'Étoiles",af:{main:2,atk:2},pow:'tempete',lore:"Sa corde est tressée de lumière d'étoile filante. Ses flèches ne manquent que par politesse."},
 {id:'w_masse',w:'masse',slot:'arme',n:"Marteau de l'Aube",af:{main:2,dmg:1,regen:1},pow:'soif',lore:"Forgé le jour où le soleil s'est levé deux fois."},
 {id:'w_poings',w:'poings',slot:'arme',n:'Poings du Tonnerre',af:{main:2,dmg:2},pow:'riposte',lore:"Bandes de soie tressées par un moine qui avait frappé la foudre. Elle a reculé."}];
const UNQ_TOT=UNQI.length+6;
function mkUnq(u,lvl,cls){const c=CL[cls],it={id:uid++,slot:u.slot,r:5,lvl,uq:u.id,pow:u.pow,lore:u.lore};itemBase(it,c);
 const T=itT(lvl),af={};for(const[a,m]of Object.entries(u.af)){const key=a==='main'?c.main:a,[lo,hi]=AFX[key][2](T);af[key]=key==='crit'?1:Math.max(af[key]||0,Math.max(1,Math.round(hi*m/2)+(m>1?1:0)))}it.af=af;it.n=u.n;it.v=Math.round((10+lvl*8)*30);return it}
/* ‰ de chances qu'un butin soit unique : 2 de base, plus selon la qualité du butin (boss, coffres, brèches) */
const UNQ_PM=b=>2+Math.floor(b/5);
function uqRoll(boost,L){const h=S.hero;if(R(1000)>=UNQ_PM(boost||0))return null;
 const own=new Set([...h.inv,...Object.values(h.eq)].filter(Boolean).map(i=>i.uq)),fam=CL[h.cls].fam[0];
 const pool=UNQI.filter(u=>!own.has(u.id)&&(u.w?u.w===fam:L>=u.lv[0]&&L<=u.lv[1]));if(!pool.length)return null;
 const it=mkUnq(pick(pool),L,h.cls);h.uqf=h.uqf||[];if(!h.uqf.includes(it.uq))h.uqf.push(it.uq);hist(`OBJET UNIQUE : ${it.n}`);news(`${h.name} a trouvé un objet unique : ${it.n} !`);return it}
"""
rep("const UNQ_BOSS=['matriarche','chevalier','echo'];","const UNQ_BOSS=['matriarche','chevalier','echo'];\n"+cat)
rep("const lootItem=(boost,L)=>{const h=S.hero;return makeItem(","const lootItem=(boost,L)=>{const h=S.hero;return uqRoll(boost,L||h.lvl)||makeItem(")
# les uniques d'abîme comptent dans la collection
s=s.replace("function makeUnique(boss,k,lvl,cls){const u=UNIQ[boss].items[k],c=CL[cls],","function makeUnique(boss,k,lvl,cls){{const h=S&&S.hero;if(h){h.uqf=h.uqf||[];if(!h.uqf.includes(boss+k))h.uqf.push(boss+k)}}const u=UNIQ[boss].items[k],c=CL[cls],",1)
# collection dans l'inventaire
rep("<div class=\"pdbh\">Sac <span>${h.inv.length} objet${h.inv.length>1?'s':''}</span></div>",
    "<div class=\"pdbh\">Sac <span>${h.inv.length} objet${h.inv.length>1?'s':''}</span><span class=\"pduq\" title=\"Objets uniques déjà trouvés\">✦ ${(h.uqf||[]).length} / ${UNQ_TOT} uniques</span></div>")
s=s.replace(".pdbh span{",".pdbh .pduq{float:right;color:#e8b730;font-size:12px}.pdbh span{",1)
# bulle : tranche de niveaux de l'unique
rep("${it.lore?`<div class=\"ttl\">${esc(it.lore)}</div>`:''}${it.set?","${it.lore?`<div class=\"ttl\">${esc(it.lore)}</div>`:''}${it.uq&&UNQI.find(u=>u.id===it.uq)?`<div class=\"ttf\">${(u=>u.w?'Arme unique de ta famille d\\'armes, trouvable à tout niveau.':`Unique des niveaux ${u.lv[0]} à ${u.lv[1]}.`)(UNQI.find(u=>u.id===it.uq))}</div>`:''}${it.set?")
open(P,'w').write(s);print('ok')
