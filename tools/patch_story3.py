# Actes II et III dans le jeu + moteur : trouver une brèche légendaire, Abîme, boss de quête, objets d'histoire, forge
import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
a2=open('/home/claude/guildedragon/tools/story_act2.js').read()
a3=open('/home/claude/guildedragon/tools/story_act3.js').read()
# remplace l'ancienne wiverne provisoire par les actes II et III
i=s.index("/* ---------- Ouverture de l'acte II (en attendant l'acte II complet) ---------- */")
j=s.index("\n];\nconst sFind=",i)
s=s[:i]+a2+"\n"+a3.rstrip().rstrip(',')+s[j:]

eng=r"""
/* objets d'histoire (uniques donnés par le récit) */
const SUQ={
 serment:{id:'s_serment',slot:'amulette',n:"Serment d'Ysmaël",af:{save:2,mp:2,main:1},pow:'egide',lore:"Le médaillon d'un chevalier qui a tenu parole pendant trois siècles."},
 aldren:{id:'s_aldren',slot:'anneau',n:"Chevalière d'Aldren",af:{ca:1,pv:2,save:1},pow:'riposte',lore:"Gravée du septième siège de la table ronde."},
 chaine:{id:'s_chaine',slot:'anneau',n:'Chaîne brisée',af:{main:2,crit:1,init:2},pow:'fureur',lore:"Un maillon de la chaîne d'Aurvandel, tordu par le ciel retrouvé."},
 sceau:{id:'s_sceau',slot:'amulette',n:'Sceau reforgé',af:{pv:3,ca:1,save:2},pow:'egide',lore:"Le jade des trois Sceaux, fondu en un seul. Il ne se brisera plus."},
 voix:{id:'s_voix',slot:'amulette',n:'Voix du Dragon',af:{main:2,mp:2,regen:2},pow:'phenix',lore:"Quand tu parles, quelqu'un d'immense parle avec toi."}};
const sSpared=f=>(f.ysmael==='apaise'?1:0)+(f.sombre==='allie'?1:0)+(f.oeuf==='rendu'||f.oeuf==='nyssa'?1:0)+(f.prophetie?1:0);
function sEpi(h){const f=SFL(),L=[];
 L.push(f.borin==='sauve'?"Borin rouvre le Dragon Ivre et sert la première chope à ta santé. Il ne la fait plus jamais payer.":"Borin rouvre le Dragon Ivre, les poignets bandés. Il sert de la main gauche, et il en rit.");
 if(f.rikkit==='compagnon')L.push("Rikkit devient chef d'une tribu kobold qui garde les tunnels de Brumefosse. Il porte toujours sa lanterne volée.");else if(f.rikkit==='mort')L.push("Personne ne se souvient de Rikkit. Sauf toi, parfois.");
 if(f.darius==='compagnon'||f.darius==='sauve')L.push("Darius Valcourt devient instructeur au Bureau des Éveillés. Il refuse qu'on y classe encore qui que ce soit.");else L.push("On grave le nom de Darius Valcourt sur le mur du Bureau. Elara vient le fleurir chaque printemps.");
 if(f.lysa==='sauvee')L.push("Lysa publie un traité sur les brèches. Elle te le dédie.");
 if(f.orph)L.push("Mila, l'orpheline de Haute-Lande, s'entraîne chaque jour dans la cour de l'orphelinat. Elle dit qu'elle sera la prochaine.");
 if(f.oswin2==='paye'||f.oswin2==='cache')L.push("Oswin ouvre une boutique de soieries sur la place du marché. Honnête, cette fois. Presque.");
 if(f.sombre==='allie')L.push(f.oeuf==='rendu'?"Sur les pics, un jeune dragon apprend à voler sous l'œil de Sombrécaille.":"Sombrécaille veille sur les pics, seul.");
 if(f.ysmael==='apaise')L.push("Dans la crypte de Haute-Lande, Frère Anselme allume chaque soir une bougie pour Ysmaël.");
 return L.join(' ')}
const AMEM={5:"Étage 5 : Aurvandel a vu naître les premières montagnes. Il les a réchauffées de son souffle.",10:"Étage 10 : les premiers hommes l'appelaient le Gardien. Ils lui apportaient du pain, et il leur apprenait les étoiles.",15:"Étage 15 : un roi lui a demandé son feu pour gagner une guerre. Aurvandel a refusé. Le roi a forgé les chaînes.",20:"Étage 20 : la Guilde du Dragon est née ce jour-là, de douze chevaliers qui ont refusé de forger avec lui."};
function sAbyss(){const h=S.hero;if(!h||!h.sq)return;for(const [id,x] of Object.entries(h.sq)){if(x.st!=='task'||x.task.k!=='abyss')continue;const b=(h.abyss||{}).best||0;
 for(const fl of [5,10,15,20])if(b>=fl&&!h.mem.includes(AMEM[fl]))h.mem.push(AMEM[fl]);if(b>=x.task.f)x.st='ready'}}
/* forge de Hilda */
const forgeCost=it=>Math.round((it.lvl*30+60)*(it.r+1)*((it.up||0)+1));
function forgeUp(it,h){const c=CL[h.cls];it.up=(it.up||0)+1;it.af=it.af||{};const ks=Object.keys(it.af).filter(k=>k!=='crit');if(!ks.length){it.af[c.main]=0;ks.push(c.main)}
 for(const k of ks){const [lo,hi]=AFX[k][2](itT(it.lvl));it.af[k]+=Math.max(1,Math.round(hi*.15))}it.n=it.n.replace(/ \+\d$/,'')+' +'+it.up}
V.forge=()=>{const h=S.hero;return `<h2>La forge de Hilda</h2><p class="story">Sous les Collines grises, la flamme bleue de la forge de la Guilde ronfle de nouveau. Hilda Martelpierre fait sauter son marteau dans sa main. « Trois fois, pas une de plus. Après, le métal ne tient plus. »</p>
 <table class="stack"><thead><tr><th>Objet équipé</th><th>Renforcement</th><th></th></tr></thead><tbody>${SLOTS.filter(([k])=>h.eq[k]).map(([k,l])=>{const it=h.eq[k],u=it.up||0,cst=forgeCost(it);return `<tr><td><b>${esc(it.n)}</b><div class="small dim">${l} · niveau ${it.lvl}</div></td><td>${u} / 3</td><td>${u>=3?'<span class="dim">Au maximum</span>':`<button data-a="forgeup" data-v="${k}" ${h.gold<cst?'disabled':''}>Renforcer (${cst} or)</button>`}</td></tr>`}).join('')}</tbody></table><p id="fmsg" class="small"></p>`};
"""
rep("const sFind=id=>STORY.find(q=>q.id===id);","const sFind=id=>STORY.find(q=>q.id===id);"+eng)
# tâches : trouver une brèche légendaire, Abîme
rep("function sTick(){const h=S.hero;if(!h||!h.sq)return;","function sTick(){const h=S.hero;if(!h||!h.sq)return;sAbyss();")
rep("function sGoals(){const h=S.hero;if(!h||!h.sq)return [];","function sGoals(){const h=S.hero;if(!h||!h.sq)return [];sTick();")
rep(" dungeon:v=>{const g=findDJ(v),sdj=secretDJ(g);",
    " dungeon:v=>{const g=findDJ(v),sdj=secretDJ(g);if(sdj){const h=S.hero;for(const [qid,x] of Object.entries(h.sq||{}))if(x.st==='task'&&x.task.k==='find'&&x.task.dj===sdj.id){x.st='ready';if(h.fl.lead===sdj.id)h.fl.lead=null;S.gates.list=S.gates.list.filter(z=>z!==g);hist(`Le Codex vibre : ${sdj.n}.`);save();return H.quest(qid)}}")
# piste pour les tâches « find »
rep("if(t.k==='dj')h.fl.lead=t.dj;","if(t.k==='dj'||t.k==='find')h.fl.lead=t.dj;")
# boss de quête et groupes calculés
rep("function mkFoes(spec){const A=[].concat(spec).map(x=>{if(typeof x==='string')return mkMon(x);",
    "function mkFoes(spec){const A=[].concat(spec).map(x=>{if(typeof x==='string')return mkMon(x);if(x.qb){const q=x.qb,b=mkMon(q.base,q.L);return mkBoss({...b,boss:1,name:q.name,mk:q.base,hp:Math.round(b.hp*q.hp),maxhp:Math.round(b.hp*q.hp),atk:b.atk+2,db:b.db+2,ca:b.ca+1,sp:q.sp,lead:1})}")
rep("if(c.fight){const m=mkFoes(c.fight.m);","if(c.fight){const m=mkFoes(typeof c.fight.m==='function'?c.fight.m(h,SFL()):c.fight.m);")
# DD calculé
rep("if(c.chk){const r=d(1,20),m=mod(eff(h)[c.chk.s]),ok=r+m>=c.chk.dc;return goNode(ok?c.chk.ok:c.chk.ko,`Jet de ${STN[c.chk.s]} : ${r} ${sg(m)} = ${r+m} contre DD ${c.chk.dc} — ${ok?'réussite !':'échec.'}`)}",
    "if(c.chk){const dc=typeof c.chk.dc==='function'?c.chk.dc(h,SFL()):c.chk.dc,r=d(1,20),m=mod(eff(h)[c.chk.s]),ok=r+m>=dc;return goNode(ok?c.chk.ok:c.chk.ko,`Jet de ${STN[c.chk.s]} : ${r} ${sg(m)} = ${r+m} contre DD ${dc} — ${ok?'réussite !':'échec.'}`)}")
rep("${c.chk?` <span class=\"tag\">${STN[c.chk.s]}, DD ${c.chk.dc}</span>`:''}","${c.chk?` <span class=\"tag\">${STN[c.chk.s]}, DD ${typeof c.chk.dc==='function'?c.chk.dc(S.hero,SFL()):c.chk.dc}</span>`:''}")
# récompenses : objet d'histoire, titre calculé, forge
rep("  if(rw.title){h.titles=h.titles||[];if(!h.titles.includes(rw.title)){h.titles.push(rw.title);out.push(`<b>Titre obtenu : ${rw.title}</b>`)}}",
    "  if(rw.suq&&SUQ[rw.suq]){const it=mkUnq(SUQ[rw.suq],Math.max(h.lvl,q.lvl),h.cls);it.uq=SUQ[rw.suq].id;h.inv.push(it);out.push(`<b>Objet unique : ${esc(it.n)}</b>`)}\n  {const tt=typeof rw.title==='function'?rw.title(h):rw.title;if(tt){h.titles=h.titles||[];if(!h.titles.includes(tt)){h.titles.push(tt);out.push(`<b>Titre obtenu : ${tt}</b>`)}}}")
rep("  if(rw.unlock==='salle')out.push('<b>La salle de la Guilde est maintenant dans ton menu.</b>');","  if(rw.unlock==='salle')out.push('<b>La salle de la Guilde est maintenant dans ton menu.</b>');if(rw.unlock==='forge')out.push('<b>La forge de Hilda est maintenant dans ton menu.</b>');")
rep("if(q.endAct){h.act=q.endAct+1;news(`${h.name} a achevé l'acte ${q.endAct===1?'I':'II'} de son histoire.`)}","if(q.endAct){h.act=q.endAct+1;news(q.endAct===3?`${h.name} a achevé son histoire.`:`${h.name} a achevé l'acte ${q.endAct===1?'I':'II'} de son histoire.`)}")
# menu : forge
rep("['salle','Salle de la Guilde'],","['salle','Salle de la Guilde'],['forge','Forge de Hilda'],")
rep("const navL=()=>NAV.filter(([k])=>k!=='salle'||(S&&S.hero&&S.hero.fl&&S.hero.fl.salle));","const navL=()=>NAV.filter(([k])=>(k!=='salle'||(S&&S.hero&&S.hero.fl&&S.hero.fl.salle))&&(k!=='forge'||(S&&S.hero&&S.hero.fl&&S.hero.fl.forge)));")
rep("const IC={salle:","const IC={forge:'M4 15h11l3-4H8M7 15v3h9v-3M12 18v3M8 21h8',salle:")
rep(" isel:v=>{"," forgeup:v=>{const h=S.hero,it=h.eq[v];if(!it||(it.up||0)>=3)return;const c=forgeCost(it);if(h.gold<c)return;h.gold-=c;forgeUp(it,h);save();render();const m=$('#fmsg');if(m)m.textContent=`Hilda frappe, trempe, frappe encore. ${it.n} sort de la forge, plus solide qu'avant.`},\n isel:v=>{")
# fin de récit
rep("'<div class=\"card qc qmain\"><div class=\"small\">La suite du récit s\\'écrit encore…</div></div>'","(sDone('choix')?'<div class=\"card qc qmain\"><div class=\"small\">Ton histoire est accomplie. Le monde, lui, continue : les brèches, l\\'Abîme et les chasses t\\'attendent.</div></div>':'<div class=\"card qc qmain\"><div class=\"small\">La suite du récit s\\'écrit encore…</div></div>')")
rep("Acte ${act === 1 ? 'I' : act === 2 ? 'II' : 'III'} — ${ACTN[act]}","${sDone('choix')?'Épilogue':`Acte ${act === 1 ? 'I' : act === 2 ? 'II' : 'III'} — ${ACTN[act]}`}")
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 09h00'",s)
open(P,'w').write(s);print('ok')
