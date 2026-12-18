import re
P='/home/claude/guildedragon/index.html';s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)

# ---------- combat : fuite à la limite de tours ----------
rep("if(C.o.maxTurns&&C.turn>C.o.maxTurns&&C.a.hp>0){clog(`<b>Le titan</b> te repousse hors de la brèche d'un revers d'aile. L'assaut est terminé.`,'sys');end(true);return true}",
    "if(C.o.maxTurns&&C.turn>C.o.maxTurns&&C.a.hp>0){if(C.o.tmsg){C.esc=1;clog(C.o.tmsg,'bad')}else clog(`<b>Le titan</b> te repousse hors de la brèche d'un revers d'aile. L'assaut est terminé.`,'sys');end(true);return true}")
rep("if(win&&o.kind!=='pvp'&&!o.titan){const n=C.foes.length;","if(win&&o.kind!=='pvp'&&!o.titan&&!C.esc){const n=C.foes.length;")
rep("const r=win?o.win&&o.win():o.lose&&o.lose();","const r=win?(C.esc?o.esc&&o.esc():o.win&&o.win()):o.lose&&o.lose();")
rep("C.res=`<h3>${win?'Victoire !':'Défaite…'}</h3>`","C.res=`<h3>${C.esc?'Il s\\'est échappé…':win?'Victoire !':'Défaite…'}</h3>`")

# ---------- marchand ----------
rep("function vendGen(L){const h=S.hero,",
"function vendGen(L){const h=S.hero,g=h.grim;if(g&&g.dead)return{k:'v',items:[0,1,2].map(()=>makeItem(pick(['arme','armure','bouclier','tete','mains','pieds','cape','amulette','anneau']),L+1,Math.max(2,lootRar(20)),h.cls)),kit:[],pot:0,blood:0};const ")
rep("const vendHtml=r=>{const v=r.vend,h=S.hero;return `",
"const vendHtml=r=>{const v=r.vend,h=S.hero;if(v.k==='v')return vermHtml(r);return `")
GRIM=r'''
/* --- Grimbald : ce qu'il en coûte de le tuer --- */
const bloodCost=(h,i)=>Math.ceil(maxHP(h)*[.2,.25,.3,.45,.65,.8][i.r]);
const CODX=t=>`<div class="codex" style="margin:10px 0"><span class="cx">[ CODEX ]</span> ${t}</div>`;
function vermHtml(r){const v=r.vend,h=S.hero,g=h.grim,first=!g.vmet;
 const intro=first?`<p>Le coffre est plus grand que celui de Grimbald, et plus vieux. Ses ferrures sont noires de sang séché. Quand il s'ouvre, il n'y a pas de marchandises dedans, mais des flacons rouges, des centaines, qui tintent doucement.</p><p>« Alors c'est toi. » La voix est douce, presque tendre. « Je suis Vermeille. Grimbald était mon frère. Il vendait pour de l'or, le pauvre idiot. Il croyait que l'or protège. Tu lui as prouvé le contraire. »</p><p>« Moi, je ne prends plus d'or. Je prends ce que tu lui as fait couler. Un peu de ton sang pour chaque objet. Et ne crains rien, je ne gaspille jamais une goutte. Le sang, ça se façonne. Ça marche, ça parle, ça te ressemble. Mes petits viendront te rendre visite. »</p>${CODX(`Grimbald n'est plus. Sa sœur Vermeille ne prend que du sang : chaque objet te coûte des PV. Chaque achat crée aussi un <b>Reflet de sang</b>, une copie de toi qui te traquera dans les terres sauvages et dans l'Abîme, au pire moment.`)}`
  :`<p>« Tu reviens saigner ? » Vermeille fait tinter ses flacons. « Tes enfants vont bien, merci. ${g.clones?`Il y en a ${g.clones} dehors qui te cherchent.`:'Ils me manquent. Fais-m\'en d\'autres.'} »</p>`;
 return `<div class="card" style="background:linear-gradient(160deg,#2e0c0c,#120505);color:#f3e1d6;border-color:#9b2c2c"><div class="small" style="color:#ff8a7a;letter-spacing:.08em">RENCONTRE RARE</div><h3 style="margin:2px 0 6px;color:#ffd9cf">Vermeille, la mimique saignante</h3>${intro}<p class="small" style="margin:0 0 8px">Tu as <b>${h.hp}</b> PV sur ${maxHP(h)}.</p>
 <div class="vgrid">${v.items.map((i,k)=>{const c=bloodCost(h,i);return `<div class="vit"><div class="vimg">${itVis(i,h,40)}</div><div class="vtx">${itemHtml(i)}</div><div class="vbuy"><b style="color:#ff8a7a">${c} PV</b><button data-a="vbuy" data-v="${k}" ${h.hp<=c?'disabled':''}>Saigner</button></div><div class="vcmp">${cmpFold(h,i)}</div></div>`}).join('')}</div>
 <div class="acts" style="margin-top:10px"><button data-a="vatk">Attaquer Vermeille</button><button class="main" data-a="vleave">Partir sans un mot</button></div></div>`}
const GCLUES=["« Cette éraflure sur ta lame… on dirait de l'acide de mimique. Curieux, non ? »","« Tu sens le vieux chêne verni. Exactement comme feu Grimbald. »","« Un témoin, un tabouret de la taverne, t'a vu descendre dans l'Abîme ce jour-là. Les tabourets ne mentent jamais. »","« On a retrouvé une molaire dans ta botte. Je la reconnaîtrais entre mille : c'était la sienne. »","« Ton sac porte encore une étiquette de prix écrite de sa main. Il avait une si jolie écriture. »","« Le registre de Grimbald s'arrête net à ton nom. Coïncidence, sans doute. »"];
function grimSet(h){h.grim={dead:Date.now(),clues:0,visits:0,st:'enq',amb:0,clones:0,bribes:0}}
function grimBan(h){const g=h.grim;if(!g||!g.dead)return '';const p=[];
 if(g.st==='enq')p.push(`<b>🔎 Enquête de la Guilde des Coffres</b> — indices contre toi : <b>${g.clues} / 3</b>. L'inspecteur Prunelle peut surgir quand tu chasses ou descends dans l'Abîme.`);
 if(g.st==='contrat')p.push(`<b>🗡 Contrat sur ta tête</b> — la Confrérie du Couvercle te traque (${g.amb} / 4 tueurs vaincus avant que leur maître se montre). Les marchands de Brumefosse te font payer 25 % de plus. <button data-a="gbuyc" ${h.gold<grimBuy(h)?'disabled':''}>Racheter le contrat (${grimBuy(h)} or)</button>`);
 if(g.clones>0)p.push(`<b>🩸 Reflets de sang en liberté : ${g.clones}</b> — ils portent ton visage et font des choses en ton nom.`);
 return p.length?`<div class="card" style="border-color:#9b2c2c;background:#2a1210;color:#f3e1d6;margin-bottom:14px">${p.join('<br>')}</div>`:''}
const grimBuy=h=>h.lvl*350;
/* quand un événement se déclenche : true = il prend la main ; une chaîne = un méfait à raconter */
function grimEv(where,r){const h=S.hero,g=h.grim;if(!g||!g.dead)return false;
 if(g.clones>0&&R(100)<14){if(where==='hunt'&&R(100)<35){let t;const k=R(3);
   if(k===0&&h.gold>0){const x=Math.min(h.gold,Math.round(h.gold*.04)+h.lvl*5);h.gold-=x;t=`Au marché, un boutiquier te salue : « Merci pour tout à l'heure ! » Un Reflet de sang a fait des achats à ton nom. −${x} or.`}
   else if(k===1&&h.pots.std>0){h.pots.std--;t="Ta ceinture est plus légère. Une potion a disparu, remplacée par un flacon de sang encore tiède."}
   else t="Sur le forum de la taverne, un message signé de ton nom insulte la barbe de Borin. Tu ne l'as jamais écrit.";
   hist('Reflet de sang : '+strip(t));return t}
  return grimClone(where,r)}
 if(g.st==='enq'&&R(100)<(g.visits?18:30)){S.gev={step:0,clue:pick(GCLUES),back:where==='abyss'?'donjon':'aventure'};hist("L'inspecteur Prunelle t'interpelle");view='grimev';save();render();return true}
 if(g.st==='contrat'&&R(100)<15)return grimAmbush(where,r);
 return false}
function grimClone(where,r){const h=S.hero,g=h.grim,c=JSON.parse(JSON.stringify(h));c.npc=1;c.name='Reflet sanglant de '+h.name;const o=combatant(c);o.hp=o.maxhp=Math.round(o.maxhp*.8);
 const ab=where==='abyss';startFight(o,{kind:'pve',back:ab?'donjons':'aventure',setup:ab&&r?gateSetup(r,0):null,intro:`Quelqu'un marche vers toi avec ta démarche, ton visage et ton équipement. Sa peau est rouge et luisante. Il sourit avec ta bouche. « Vermeille te salue. »${g.ck?'':' '+CODX(`Un Reflet de sang : chaque objet acheté à Vermeille en a créé un. Il connaît tes techniques, parce que ce sont les siennes.`)}`,
  win:()=>{g.clones=Math.max(0,g.clones-1);g.ck=(g.ck||0)+1;return reward({xp:Math.round(monXp(h.lvl)*2)},'Reflet dissous').concat([`Le reflet s'effondre en une flaque rouge qui s'infiltre entre les pierres. ${g.clones?`Il en reste ${g.clones}.`:'Plus aucun ne rôde, pour l\'instant.'}`])},
  lose:()=>{if(ab)S.run=null;return[ab?"L'Abîme te recrache vers la surface. Ton reflet, lui, reste en bas.":"Ton reflet s'éloigne en sifflotant ton air préféré."]},flee:()=>{if(ab)S.run=null}});return true}
function grimAmbush(where,r){const h=S.hero,g=h.grim,L=h.lvl+1,ab=where==='abyss';let m,intro,boss=g.amb>=4;
 if(boss){const b=elite(mkMon('Mimique',L+2));b.name=b.base='Maître Serrure, chef de la Confrérie';b.hp=b.maxhp=b.maxhp*4;b.tr=['charge','vol','engloutir'];const k=['A','B'].map(()=>{const x=mkMon('Ombre',L);x.name=x.base='Coupe-gorge du Couvercle';return x});m=[b,...k];intro=`La porte d'une armoire grince derrière toi. L'armoire a des dents. « Quatre de mes meilleurs couvercles, refermés pour toujours. » Maître Serrure, chef de la Confrérie du Couvercle, sort en personne. « Je vais te ranger moi-même. »`}
 else{m=[0,1].map(()=>{const x=mkMon('Ombre',L);x.name=x.base='Coupe-gorge du Couvercle';return x});if(g.amb>=2){const t=mkMon('Mimique',L);t.name=t.base="Tonneau qui n'en est pas un";m.push(t)}
  intro=`${pick(["Le tonneau sur lequel tu allais t'asseoir ouvre un œil.","Une malle abandonnée au bord du chemin se met à te suivre.","Une ombre se détache d'un buffet. Un buffet, ici ?"])} « Rien de personnel. C'est un contrat. »${g.amb?'':' '+CODX(`La Guilde des Coffres a confié ta tête à la Confrérie du Couvercle : des tueurs qui se cachent dans les meubles. Vaincs-en assez et leur maître viendra en personne. Tu peux aussi racheter le contrat depuis la page des quêtes.`)}`}
 startFight(m,{kind:'pve',back:ab?'donjons':'aventure',setup:(a,f)=>{if(ab&&r)gateSetup(r,0)(a,f);addTm(a,'ca',-2,1,'Pris par surprise')},intro,
  win:()=>{const out=monWin(m)();if(boss){g.st='clos';g.end='brise';h.titles=h.titles||[];if(!h.titles.includes('Briseur de contrats'))h.titles.push('Briseur de contrats');news(`${h.name} a refermé pour de bon le couvercle de Maître Serrure.`);out.push("Sur Maître Serrure, le contrat à ton nom, déchiré en deux. La Confrérie du Couvercle ne viendra plus. Titre : « Briseur de contrats ».")}else{g.amb++;out.push(`Sur un des tueurs, une note froissée : « Contrat Grimbald. Prime doublée. » (${g.amb} / 4)`)}return out},
  lose:()=>{if(ab)S.run=null;return["Les tueurs fouillent tes poches et s'en vont en refermant leur couvercle. Le contrat reste ouvert."]},flee:()=>{if(ab)S.run=null}});return true}
V.grimev=()=>{const h=S.hero,g=h.grim,e=S.gev;if(!e||!g){view='aventure';return V.aventure()}
 const first=!g.visits;let body;
 if(e.step===0){body=`${first?`<p>Un œil gros comme un tonneau flotte au-dessus du chemin. Il porte un monocle, un chapeau melon minuscule et un insigne de cuivre : <b>GUILDE DES COFFRES — INSPECTION</b>.</p><p>« Inspecteur Prunelle. On a retrouvé Grimbald, enfin, ce qu'il en reste. Un coffre, c'est fait pour durer des siècles, vous savez. Pas pour finir en petit bois. » Il te fixe sans jamais cligner. « Simple routine. Quelques questions. »</p>${CODX(`Grimbald était membre de la Guilde des Coffres. L'inspecteur Prunelle cherche des preuves. S'il en réunit <b>trois</b>, la Guilde mettra un contrat sur ta tête. Il reviendra quand tu chasses ou descends dans l'Abîme, toujours au mauvais moment. S'il ne trouve rien après six visites, l'affaire sera classée.`)}`:`<p>${pick(["Une ombre ronde passe sur toi. Prunelle, encore.","« Ah, te voilà ! » L'inspecteur Prunelle surgit de derrière un arbre, monocle en avant.","Quelqu'un tousse poliment derrière toi. Un œil géant, un chapeau melon. Prunelle."])} « Juste une petite chose qui me tracasse… »</p>`}
   <p><i>${e.clue}</i></p><p class="small">Indices contre toi : <b>${g.clues} / 3</b> · visite ${g.visits+1} sur 6</p>
   <div class="acts"><button data-a="gev" data-v="mentir">Mentir avec aplomb (Charisme, DD ${12+2*g.visits})</button><button data-a="gev" data-v="soudoyer" ${h.gold<grimBribe(h)?'disabled':''}>Glisser ${grimBribe(h)} or dans son chapeau</button><button data-a="gev" data-v="fuir">Prendre la fuite (Dextérité, DD 14)</button><button data-a="gev" data-v="avouer">Tout avouer et payer l'amende (${Math.round(h.gold*.25)} or)</button><button data-a="gev" data-v="tuer">Faire taire l'inspecteur</button></div>`}
 else body=`<p>${e.res}</p><div class="acts"><button class="main" data-a="gevx">Continuer</button></div>`;
 return `<div class="card" style="background:linear-gradient(160deg,#16202a,#0b1016);color:#e6eef3;border-color:#4d7a9b"><div class="small" style="color:#8fc6ea;letter-spacing:.08em">ENQUÊTE</div><h3 style="margin:2px 0 8px;color:#dff1fb">L'inspecteur Prunelle</h3>${body}</div>`};
const grimBribe=h=>h.lvl*50*Math.pow(2,(h.grim&&h.grim.bribes)||0);
function gevDo(v){const h=S.hero,g=h.grim,e=S.gev;if(!e||e.step)return;let t='',clue=0;
 if(v==='mentir'){const s=chk(h,'cha',12+2*g.visits);if(s.ok)t=`${s.t} Prunelle cligne enfin, une fois, très lentement. Il raye quelque chose dans son carnet. « Pour cette fois. »`;else{t=`${s.t} Ta voix déraille sur le dernier mot. Prunelle note, souligne deux fois.`;clue=1}}
 else if(v==='soudoyer'){const x=grimBribe(h);h.gold-=x;g.bribes++;t=`Les pièces disparaissent dans le chapeau melon. « Je n'ai rien vu. » Il marque une pause. « Mais mon prix monte, la prochaine fois. »`}
 else if(v==='fuir'){const s=chk(h,'dex',14);if(s.ok)t=`${s.t} Tu plonges dans un fourré. Un œil géant, ça vole vite, mais ça tourne mal.`;else{t=`${s.t} Il te rattrape en flottant, vexé. « On ne fuit pas un inspecteur. C'est très suspect, ça. »`;clue=1}}
 else if(v==='avouer'){const x=Math.round(h.gold*.25);h.gold-=x;g.st='clos';g.end='avoue';h.titles=h.titles||[];if(!h.titles.includes('Honnête, au fond'))h.titles.push('Honnête, au fond');t=`Prunelle écoute tout, sans cligner. Il encaisse ${x} or d'amende. « La Guilde apprécie la franchise. Affaire close. » Il s'éloigne, puis se retourne : « Sa sœur, par contre, ne pardonne pas. »`}
 else if(v==='tuer'){const L=h.lvl+4,m=elite(mkMon('Œil des profondeurs',L));m.name=m.base="L'inspecteur Prunelle";S.gev=null;startFight([m],{kind:'pve',back:e.back==='donjon'?'donjons':'aventure',intro:"« Agression d'un officier de la Guilde ! » Le monocle de Prunelle s'allume d'une lueur rouge.",win:()=>{g.st='contrat';g.amb=g.amb||0;return monWin([m])().concat(["Le monocle roule à tes pieds. Il n'y aura plus d'enquête : il y aura un contrat. La Guilde des Coffres a signé dans l'heure.",CODX("Tu as tué un inspecteur. Un <b>contrat</b> est ouvert sur ta tête : la Confrérie du Couvercle peut frapper à tout moment, et les marchands de Brumefosse te font payer 25 % de plus.")])},lose:()=>["Prunelle te verbalise pendant que tu reprends tes esprits. Une preuve de plus."].concat((g.clues++,[]))});return}
 if(clue)g.clues++;g.visits++;
 if(g.st==='enq'&&g.clues>=3){g.st='contrat';g.amb=0;t+=CODX("Trois indices. Prunelle referme son carnet d'un coup sec. « La Guilde a assez entendu. » Un <b>contrat</b> est ouvert sur ta tête : la Confrérie du Couvercle peut frapper à tout moment, et les marchands de Brumefosse te font payer 25 % de plus. Vaincs leurs tueurs ou rachète le contrat.")}
 else if(g.st==='enq'&&g.visits>=6){g.st='clos';g.end='classe';h.titles=h.titles||[];if(!h.titles.includes('Innocent, officiellement'))h.titles.push('Innocent, officiellement');t+=CODX("Six visites, pas assez de preuves. L'affaire Grimbald est classée sans suite. Titre : « Innocent, officiellement ».")}
 hist('Enquête Prunelle : '+v+' → indices '+g.clues+'/3');e.step=1;e.res=t;save();render()}
'''
rep("/* --- monstres uniques des terres sauvages --- */",GRIM+"/* --- monstres uniques des terres sauvages --- */")

# ---------- actions ----------
rep(" vbuy:v=>{const r=S.run,h=S.hero;if(!r||!r.vend)return;const it=r.vend.items[+v];",
    " vbuy:v=>{const r=S.run,h=S.hero;if(!r||!r.vend)return;const it=r.vend.items[+v];if(it&&r.vend.k==='v'){const c=bloodCost(h,it);if(h.hp<=c)return;h.hp-=c;h.grim.clones++;h.grim.vmet=1;h.inv.push(it);r.vend.items.splice(+v,1);r.log.push(`Vermeille recueille ${c} PV de ton sang dans un flacon et le berce. « Celui-là aura tes yeux. » Elle te donne ${itemHtml(it)}.`);hist(`Vermeille : ${c} PV contre ${strip(itemHtml(it))}`);save();render();return}")
rep(" vleave:()=>{const r=S.run;if(!r||!r.vend)return;r.vend=null;r.log.push(\"Grimbald referme son couvercle. « Reviens quand tu veux ! Enfin, si tu es encore vivant. »\");",
    " vleave:()=>{const r=S.run;if(!r||!r.vend)return;const vv=r.vend.k==='v';if(vv)S.hero.grim.vmet=1;r.vend=null;r.log.push(vv?\"Vermeille referme son couvercle sans bruit. Les flacons tintent encore un moment dans le noir.\":\"Grimbald referme son couvercle. « Reviens quand tu veux ! Enfin, si tu es encore vivant. »\");")
old=s[s.index(" vatk:()=>{const r=S.run,h=S.hero;if(!r||!r.vend)return;"):s.index(" acin:()=>acctDo('in')")]
new=r''' vatk:()=>{const r=S.run,h=S.hero;if(!r||!r.vend)return;const AL=findDJ('abyss').min,stock=r.vend.items,vv=r.vend.k==='v';r.vend=null;
  if(vv){const g=h.grim,m=elite(mkMon('Mimique',Math.max(h.lvl,AL)+5));m.name=m.base='Vermeille, la mimique saignante';m.hp=m.maxhp=m.maxhp*5;m.loot=1;m.tr=['charge','acide','drain','engloutir'];g.vmet=1;
   startFight([m],{kind:'pve',back:'donjons',setup:gateSetup(r,0),maxTurns:10,tmsg:"<b>Vermeille</b> s'enfonce dans la pierre en riant. « Mes petits finiront le travail. » Elle emporte son stock.",intro:"« Comme mon frère, alors. » Vermeille ouvre grand son couvercle. Des centaines de flacons se brisent en même temps.",
    win:()=>{g.vdead=1;if(g.st!=='contrat'){g.st='contrat';g.amb=0}stock.forEach(it=>h.inv.push(it));return monWin([m])().concat(stock.map(it=>'stock de Vermeille : '+itemHtml(it)),["Il n'y aura plus de marchand dans l'Abîme. Et la Guilde des Coffres ne se contente plus d'enquêter.",CODX("Un <b>contrat</b> est ouvert sur ta tête : la Confrérie du Couvercle peut frapper à tout moment, et les marchands de Brumefosse te font payer 25 % de plus.")])},
    esc:()=>{g.clones++;return["Vermeille a disparu. Une flaque de ton sang, restée derrière elle, se lève et s'en va. Un Reflet de plus."]},
    lose:()=>{S.run=null;return["L'Abîme te recrache vers la surface. Vermeille a gardé un peu de ton sang en souvenir."].concat((g.clones++,[]))},flee:()=>{S.run=null}});return}
  const m=elite(mkMon('Mimique',Math.max(h.lvl,AL)+3));m.name=m.base='Grimbald, la mimique marchande';m.hp=m.maxhp=Math.round(m.maxhp*3.5);m.loot=1;m.tr=['charge','acide','vol'];
  startFight([m],{kind:'pve',back:'donjons',setup:gateSetup(r,0),maxTurns:8,tmsg:"<b>Grimbald</b> avale sa marchandise d'un coup et s'enfouit dans la pierre, avec tout l'or qu'il t'a arraché. « Plus jamais de crédit pour toi ! »",intro:"« Un voleur ! » Grimbald claque son couvercle et montre toutes ses dents. Il a l'air beaucoup moins aimable, tout à coup.",
   win:()=>{if(m.stolen)h.gold+=m.stolen;stock.forEach(it=>h.inv.push(it));grimSet(h);r.log.push('Tu as vaincu Grimbald et pris son stock.');hist('Grimbald est mort');return monWin([m])().concat(stock.map(it=>'stock de Grimbald : '+itemHtml(it)),m.stolen?[`Tu récupères les ${m.stolen} or qu'il t'avait arrachés.`]:[],["Dans la pénombre, quelque chose a tout vu. Un tabouret, peut-être."])},
   esc:()=>["Grimbald s'est enfui avec son stock et ton or. Tu le recroiseras peut-être, s'il te pardonne."],
   lose:()=>{S.run=null;return["L'Abîme te recrache vers la surface. Ton record est conservé."]},flee:()=>{S.run=null}})},
 gev:v=>gevDo(v),gevx:()=>{const e=S.gev;S.gev=null;go(e&&e.back||'aventure')},
 gbuyc:()=>{const h=S.hero,g=h.grim,x=grimBuy(h);if(!g||g.st!=='contrat'||h.gold<x)return;h.gold-=x;g.st='clos';g.end='rachete';hist(`Contrat racheté : ${x} or`);news(`${h.name} a racheté le contrat de la Confrérie du Couvercle. Cher.`);save();render()},
'''
s=s.replace(old,new)

# ---------- déclencheurs ----------
rep("if(!qz)hd.n++;if(h.lvl>=z.min&&R(1000)<BAL.uniq)return unqFight(+v);",
    "if(!qz)hd.n++;const ge=grimEv('hunt');if(ge===true)return;if(h.lvl>=z.min&&R(1000)<BAL.uniq)return unqFight(+v);")
rep("startFight(m,{kind:'pve',intro:`${z.n} : ${esc(gtxt(m))}","startFight(m,{kind:'pve',intro:`${ge?ge+' ':''}${z.n} : ${esc(gtxt(m))}")
rep(" r.room++;if(r.room>1)roomRegen();\n if(!r.vendDone&&f>=3&&R(100)<BAL.abShop){",
    " r.room++;if(r.room>1)roomRegen();\n if(grimEv('abyss',r)===true)return;\n if(!r.vendDone&&f>=3&&!(h.grim&&h.grim.vdead)&&R(100)<BAL.abShop){")
# ---------- prix du marché sous contrat ----------
rep("shopCard(h,i,i.v*2,'buy','Acheter',1)","shopCard(h,i,mkP(h,i),'buy','Acheter',1)")
rep(" buy:v=>{const h=S.hero,i=S.shop.items.findIndex(x=>x.id==v),it=S.shop.items[i];if(h.gold<it.v*2)return;h.gold-=it.v*2;",
    " buy:v=>{const h=S.hero,i=S.shop.items.findIndex(x=>x.id==v),it=S.shop.items[i],p=mkP(h,it);if(h.gold<p)return;h.gold-=p;")
rep("const grimBuy=h=>h.lvl*350;","const grimBuy=h=>h.lvl*350;\nconst mkP=(h,i)=>Math.round(i.v*2*(h.grim&&h.grim.st==='contrat'?1.25:1));")
# bannière
rep("return `<h2>Le récit</h2><p class=\"qacth\">","return `${grimBan(h)}<h2>Le récit</h2><p class=\"qacth\">")
# blocage double clic
rep("const CBLOCK=['wbgo',","const CBLOCK=['gev','gevx','gbuyc','wbgo',")
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 12h30'",s)
open(P,'w').write(s)
print('ok')
