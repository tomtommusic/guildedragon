# Indicateurs de quête, chasses de quête hors limite, ramifications (acte I)
import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)

# --- ramifications : L'œil fermé ---
i=s.index("{id:'oeil',act:1");j=s.index("{id:'grishnak',act:1",i)
oeil=r'''{id:'oeil',act:1,main:1,lvl:4,req:['caravane'],n:"L'œil fermé",hook:"Personne ne sait lire l'écaille gravée trouvée sur la route du sud.",nodes:{
 start:{t:"L'écaille gravée d'un œil fermé ne te quitte plus. Au poste de la milice, personne n'a su la lire ; le sergent l'a même tenue du bout des doigts, comme si elle allait mordre. Par où commencer ?",ch:[
  {l:"Chercher quelqu'un qui s'y connaît",go:'ask'},
  {l:"Fouiller la bibliothèque du Bureau",chk:{s:'int',dc:12,ok:'lib',ko:'libko'}},
  {l:"Demander à la Main Grise",chk:{s:'cha',dc:13,ok:'mg',ko:'mgko'}}]},
 ask:{t:"Borin se gratte la barbe en examinant l'écaille. « Des symboles anciens ? Va voir Nyssa Feuilledor, chez les Veilleurs du Bois-Sombre. Elle lit tout ce qui a été écrit, et même ce qui ne l'a pas été. »",ch:[{l:"Aller voir Nyssa",go:'nyssa'}]},
 libko:{t:"Des heures à tourner des pages moisies, pour rien. En te voyant bâiller, le jeune commis Tibère se penche vers toi. « Pour les vieux symboles, demandez plutôt à Nyssa Feuilledor, des Veilleurs. »",ch:[{l:"Aller voir Nyssa",go:'nyssa'}]},
 mgko:{t:"Le portier de la Main Grise te claque la porte au nez. Un gamin des rues, plus aimable, te glisse en tendant la main : « Les vieux signes ? Les Veilleurs du Bois. Nyssa. » Tu lui donnes une pièce.",ch:[{l:"Aller voir Nyssa",go:'nyssa'}]},
 nyssa:{set:{oeil:'nyssa'},t:"Nyssa Feuilledor te reçoit sous les grands arbres du Bois-Sombre. Elle retourne l'écaille entre ses doigts fins. « Un œil fermé. Le signe du Culte du Dragon. On le croyait mort avec la Fracture. » Elle te dévisage. « Le Bureau ne bougera pas sans preuves. Rapporte-moi d'autres écailles. Les cultistes en donnent à ceux qu'ils paient : les bêtes et les brigands du Bois en portent sûrement. »",ch:[{l:"Partir chasser dans le Bois",task:{k:'drop',z:0,item:'une écaille gravée',n:3,p:35,next:'n1',txt:"Rapporter 3 écailles gravées à Nyssa (chasses du Bois de Brumefosse)"}}]},
 n1:{t:"Trois écailles sur la table de Nyssa. Elle les aligne, puis déplie une carte du Bois couverte d'annotations. « Ceux qui les portaient venaient tous du même côté. Regarde bien. »",ch:[{l:"Lire la carte avec elle",chk:{s:'int',dc:12,ok:'n2',ko:'n2b'}},{l:"Te fier à ton instinct de pisteur",chk:{s:'sag',dc:12,ok:'n2',ko:'n2b'}}]},
 lib:{set:{oeil:'biblio'},t:"Entre deux étagères, un traité poussiéreux sur les sectes d'avant la Fracture. Un dessin : l'œil fermé du Culte du Dragon. Dans la marge, une écriture plus récente a noté : « Les fidèles se retrouvent au vieux puits du Bois, les soirs de nouvelle lune. » Tu lèves les yeux vers la fenêtre. Ce soir, il n'y a pas de lune.",ch:[{l:"Aller au vieux puits cette nuit",go:'n2'},{l:"Y aller avec prudence, à l'aube",chk:{s:'sag',dc:12,ok:'n2',ko:'n2b'}}]},
 mg:{set:{oeil:'maingrise'},t:"Une halfeline au capuchon gris te conduit dans une arrière-boutique enfumée. Mordecai Cendrebrume, chef de la Main Grise, examine l'écaille sans la toucher. « Le Culte du Dragon. Ils paient les brigands du Bois avec ça, au lieu d'or. Très mauvais pour les affaires. » Il sourit. « Rapporte-moi deux autres écailles, et je te dirai où ils se réunissent. Gratuitement. Pour cette fois. »",ch:[{l:"Partir chasser dans le Bois",task:{k:'drop',z:0,item:'une écaille gravée',n:2,p:35,next:'mg2',txt:"Rapporter 2 écailles gravées à Mordecai (chasses du Bois de Brumefosse)"}}]},
 mg2:{set:{mordecai:'dette'},t:"Mordecai pèse les écailles dans sa main gantée. « Le vieux puits asséché, au nord du Bois. Ils y comptent leur or chaque soir. » Au moment où tu te lèves, il ajoute : « Et maintenant, tu me dois une faveur. » Ce n'était pas gratuit, finalement.",ch:[{l:"Aller au vieux puits",go:'n2'}]},
 n2:{t:"Les traces convergent vers un vieux puits asséché. Tu y arrives avant la relève : un cultiste en robe sombre compte de l'or à côté d'un gobelin chaman.",ch:[{l:"Les surprendre",fight:{m:[{n:'Cultiste du Dragon',L:4,lead:1},'Gobelin chaman'],first:1,win:'n3'}}]},
 n2b:{t:"Tu tournes en rond jusqu'à la nuit. Quand tu trouves enfin le vieux puits, ce sont eux qui te voient les premiers.",ch:[{l:"Combattre",fight:{m:[{n:'Cultiste du Dragon',L:4,lead:1},'Gobelin chaman','Gobelin'],win:'n3'}}]},
 n3:{note:"Une lettre signée « V. » : Grishnak, roi des gobelins, creuse pour le Culte vers une salle sous le Dragon Ivre.",t:(h,f)=>"Sur le cultiste, une lettre cachetée de cire noire : « Grishnak creuse bien. Encore trois coudées et il atteindra la salle sous la taverne. Payez-le en or, pas en promesses. — V. » "+(f.oeil==='nyssa'?"Nyssa la relit deux fois, puis lève les yeux vers toi. « La salle sous la taverne… Le Dragon Ivre ? »":"Tu la relis deux fois. La salle sous la taverne… Il n'y a qu'une taverne qui compte à Brumefosse. Le Dragon Ivre."),rw:{xpf:.35,gold:60,item:1}}}},

'''
s=s[:i]+oeil+s[j:]

# --- ramifications : Le roi des Caves ---
rep('''+"Une chose est sûre : certaines brèches qui s'ouvrent autour de Brumefosse donnent sur les Caves. Il faudra entrer, et voir.",ch:[{l:"Chercher les Caves dans les brèches",task:{k:'dj',dj:'brume',next:'g1',txt:"Trouver les Caves de Brumefosse en entrant dans les brèches, et vaincre Grishnak"}}]},''',
 '''+"Une chose est sûre : certaines brèches qui s'ouvrent autour de Brumefosse donnent sur les Caves.",ch:[
  {l:"Suivre le gobelin",if:(h,f)=>f.gob==='fui',set:{leadX:1},task:{k:'dj',dj:'brume',next:'g1',txt:"Le gobelin te guide : entre dans les brèches pour trouver les Caves de Brumefosse, et vaincre Grishnak"}},
  {l:"Descendre dans les égouts de la ville",chk:{s:'sag',dc:12,ok:'eg',ko:'egko'}},
  {l:"Chercher les Caves au hasard des brèches",task:{k:'dj',dj:'brume',next:'g1',txt:"Trouver les Caves de Brumefosse en entrant dans les brèches, et vaincre Grishnak"}}]},
 eg:{set:{leadX:1},t:"Sous le marché, entre deux égouts, tu trouves des marques de griffes et des os rongés : un passage gobelin. Il finit sur une déchirure bleutée pas plus grande qu'une porte de four, qui pulse comme un cœur. Les Caves sont de l'autre côté. Elle se referme sous tes yeux, mais tu connais maintenant leur odeur de terre humide et de fumée.",ch:[{l:"Guetter les brèches qui sentent comme ça",task:{k:'dj',dj:'brume',next:'g1',txt:"Tu reconnais l'odeur des Caves : entre dans les brèches pour les trouver, et vaincre Grishnak"}}]},
 egko:{t:"Les égouts sont un labyrinthe puant. Au détour d'un tunnel, trois gobelins te tombent dessus.",ch:[{l:"Combattre",fight:{m:['Gobelin','Gobelin',{n:'Gobelin chaman',lead:1}],win:'egw'}}]},
 egw:{set:{leadX:1},t:"Sur le chaman, une petite carte griffonnée au charbon : un cercle autour d'une déchirure, au nord des moulins, et une couronne mal dessinée. Grishnak.",ch:[{l:"Guetter les brèches de ce côté",task:{k:'dj',dj:'brume',next:'g1',txt:"Grâce à la carte du chaman, entre dans les brèches pour trouver les Caves de Brumefosse, et vaincre Grishnak"}}]},''')
rep("const p=f.lead===dj.id?(f.gob==='fui'&&dj.id==='brume'?70:50):3;","const p=f.lead===dj.id?(f.leadX?75:45):3;")

# --- objectif courant et indicateurs ---
rep("const tleft=t=>","""/* où le joueur doit aller pour avancer dans le récit */
function sGoals(){const h=S.hero;if(!h||!h.sq)return [];const g=[];for(const [id,x] of Object.entries(h.sq)){const q=sFind(id);if(!q)continue;
 if(x.st==='ready')g.push({to:'aventure',q,txt:`${q.n} : tu peux reprendre la quête.`});
 else if(x.st==='task'){const t=x.task;if(t.k==='drop')g.push({to:'aventure',zone:t.z,q,txt:t.txt,prog:`${Math.min(t.c||0,t.n)} / ${t.n}`});else g.push({to:'donjons',q,txt:t.txt})}}return g}
const goalTo=k=>sGoals().some(g=>g.to===k);
const qZone=z=>sGoals().find(g=>g.zone===z);
const nBadge=k=>goalTo(k)?'<span class="nbadge" title="Une quête t\\'attend ici">!</span>':'';
const tleft=t=>""")
rep("""<button data-a="nav" data-v="${k}" class="${on(k)?'on':''}">${svgI(IC[k])}${l}</button>""","""<button data-a="nav" data-v="${k}" class="${on(k)?'on':''}">${svgI(IC[k])}${l}${nBadge(k)}</button>""")
rep("""const b=(k,l)=>`<button data-a="mnav" data-v="${k}" class="${!mMore&&mOnNav(k)?'on':''}">${svgI(IC[k],'ico')}<span>${l}</span></button>`;""",
    """const b=(k,l)=>`<button data-a="mnav" data-v="${k}" class="${!mMore&&mOnNav(k)?'on':''}">${svgI(IC[k],'ico')}<span>${l}</span>${nBadge(k)}</button>`;""")
# bannière d'objectif
rep("const tleft=t=>","const goalBar=to=>sGoals().filter(g=>g.to===to).map(g=>`<div class=\"qgoal\"><span class=\"qgi\" aria-hidden=\"true\">!</span><div><b>Quête : ${esc(g.q.n)}</b><div>${esc(g.txt)}${g.prog?` · ${g.prog}`:''}</div></div>${g.to==='aventure'&&!g.zone?`<button class=\"main\" data-a=\"quest\" data-v=\"${g.q.id}\">Reprendre</button>`:''}</div>`).join('');\nconst tleft=t=>")
# page des quêtes : bannière + zone ciblée, chasse de quête hors limite
rep("<h2 style=\"margin-top:22px\">Chasse dans les terres sauvages</h2>","${goalBar('aventure')}<h2 style=\"margin-top:22px\" id=\"chasse\">Chasse dans les terres sauvages</h2>")
rep("<div class=\"grid\">${ZONES.map((z,i)=>`<div class=\"card\"><b>${z.n}</b>","<div class=\"grid\">${ZONES.map((z,i)=>`<div class=\"card${qZone(i)?' qtarget':''}\">${qZone(i)?`<div class=\"qtag\">! Quête : cherche ici (${qZone(i).prog})</div>`:''}<b>${z.n}</b>")
rep("<button data-a=\"hunt\" data-v=\"${i}\" ${h.hp<=0||huntDay().n>=BAL.huntDay?'disabled':''}>Chasser</button>","<button data-a=\"hunt\" data-v=\"${i}\" ${qZone(i)?'class=\"main\" ':''}${h.hp<=0||(huntDay().n>=BAL.huntDay&&!qZone(i))?'disabled':''}>Chasser</button>")
rep("hd=huntDay();if(hd.n>=BAL.huntDay){view='aventure';render();return}hd.n++;","hd=huntDay(),qz=qZone(+v);if(hd.n>=BAL.huntDay&&!qz){view='aventure';render();return}if(!qz)hd.n++;")
rep("`<p class=\"small\"><b>${left>0?`Encore ${left} chasse${left>1?'s':''} aujourd'hui.`:'Tu as assez chassé pour aujourd\\'hui. Tes jambes refusent d\\'aller plus loin : reviens demain.'}</b></p>`",
    "`<p class=\"small\"><b>${left>0?`Encore ${left} chasse${left>1?'s':''} aujourd'hui.`:'Tu as assez chassé pour aujourd\\'hui. Tes jambes refusent d\\'aller plus loin : reviens demain.'}</b>${qZone(0)!=null||sGoals().some(g=>g.zone!=null)?' Les chasses pour ta quête ne comptent pas.':''}</p>`")
# page des brèches : bannière
rep("<div class=\"bhead\">${PORTAL}","${goalBar('donjons')}<div class=\"bhead\">${PORTAL}")
# accueil : objectif concret + bouton
rep("<button style=\"width:100%;margin-top:12px\" data-a=\"nav\" data-v=\"aventure\">Voir les quêtes</button></section>",
    "${(()=>{const g=sGoals()[0];return g?`<div class=\"qgoal\" style=\"margin-top:10px\"><span class=\"qgi\" aria-hidden=\"true\">!</span><div><b>${esc(g.q.n)}</b><div>${esc(g.txt)}${g.prog?` · ${g.prog}`:''}</div></div></div><button class=\"main\" style=\"width:100%;margin-top:10px\" data-a=\"nav\" data-v=\"${g.to}\">${g.to==='donjons'?'Aller aux brèches':g.zone!=null?'Aller chasser':'Reprendre la quête'}</button>`:''})()}<button style=\"width:100%;margin-top:12px\" data-a=\"nav\" data-v=\"aventure\">Voir les quêtes</button></section>")
css="""
.nbadge{display:inline-grid;place-items:center;min-width:20px;height:20px;margin-left:auto;padding:0 5px;border-radius:10px;background:#f2c55a;color:#2a1d0c;font:800 14px/1 system-ui,sans-serif;box-shadow:0 0 0 2px #2a1d0c,0 0 10px #f2c55a99;animation:nbp 1.6s ease-in-out infinite}
nav button{position:relative}.mbar .nbadge{position:absolute;top:4px;right:calc(50% - 22px);margin:0}
@keyframes nbp{50%{transform:scale(1.15)}}
.qgoal{display:flex;align-items:center;gap:12px;margin:0 0 14px;padding:10px 12px;border:2px solid #c99a3a;border-radius:8px;background:#fff6dc;color:#2a1d0c}
.qgoal .qgi{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#f2c55a;font:800 18px/1 system-ui,sans-serif;box-shadow:0 0 0 2px #2a1d0c}
.qgoal>div{flex:1}.qgoal button{margin:0}
.qtarget{border:3px solid #c99a3a;box-shadow:0 0 0 2px #2a1d0c,0 0 16px #f2c55a88}
.qtag{display:inline-block;margin:-2px 0 6px;padding:2px 8px;border-radius:6px;background:#f2c55a;color:#2a1d0c;font-weight:800;font-size:14px}
"""
k=s.index('</style>');s=s[:k]+css+s[k:]
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 07h45'",s)
open(P,'w').write(s);print('ok')
