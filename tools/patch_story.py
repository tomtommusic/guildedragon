# Branche le moteur de récit (acte I) dans le jeu
import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
story=open('/home/claude/guildedragon/tools/story_act1.js').read()
rep("V.aventure=()=>{\n const h=S.hero;\n return `<h2>Quêtes</h2><div class=\"grid\">${Q.map(q=>{const done=h.quests[q.id];return `<div class=\"card\"><b>${q.n}</b><div class=\"small dim\">Niveau conseillé ${q.lvl}${done?' · accomplie':''}</div><button data-a=\"quest\" data-v=\"${q.id}\" ${done||h.lvl<q.lvl?'disabled':''}>${done?'Accomplie':h.lvl<q.lvl?'Niveau '+q.lvl+' requis':'Accepter'}</button></div>`}).join('')}</div>",
story+r"""
const tleft=t=>{const m=Math.max(0,Math.round((t-Date.now())/60000));return m>=60?`encore ${Math.floor(m/60)} h ${m%60} min`:`encore ${m} min`};
function sCard(q,main){const h=S.hero,x=h.sq[q.id],st=x&&x.st,cls=`card qc${main?' qmain':''}`;
 if(st==='task'){const t=x.task;return `<div class="${cls}"><b>${esc(q.n)}</b><div class="small" style="margin-top:4px">${esc(t.txt)}${t.k==='drop'?` (${Math.min(t.c||0,t.n)} / ${t.n})`:''}${t.dlt?` · ${tleft(t.dlt)}`:''}</div><div class="small dim" style="margin-top:4px">En cours</div></div>`}
 if(st==='ready'||st==='act')return `<div class="${cls}"><b>${esc(q.n)}</b><div class="small" style="margin-top:4px">${st==='ready'?'Tu peux reprendre là où tu en étais.':'Quête commencée.'}</div><button class="main" data-a="quest" data-v="${q.id}">${st==='ready'?'Reprendre':'Continuer'}</button></div>`;
 return `<div class="${cls}"><b>${esc(q.n)}</b><div class="small" style="margin-top:4px">${esc(q.hook)}</div><button ${main?'class="main" ':''}data-a="quest" data-v="${q.id}">Accepter</button></div>`}
V.aventure=()=>{
 const h=S.hero;SFL();sTick();const m=sMain(),act=sAct(),started=x=>h.sq[x.id]&&h.sq[x.id].st!=='done';
 const sides=STORY.filter(q=>!q.main&&!sDone(q.id)&&sAvail(q)&&(h.lvl>=q.lvl||started(q)));
 const done=STORY.filter(q=>sDone(q.id)).sort((a,b)=>(h.sq[a.id].t||0)-(h.sq[b.id].t||0));
 return `<h2>Le récit</h2><p class="qacth">Acte ${act === 1 ? 'I' : act === 2 ? 'II' : 'III'} — ${ACTN[act]}</p>
 ${m?(h.lvl>=m.lvl||started(m)?sCard(m,1):'<div class="card qc qmain"><div class="small">Le récit reprendra quand tu seras plus fort.</div></div>'):'<div class="card qc qmain"><div class="small">La suite du récit s\'écrit encore…</div></div>'}
 ${sides.length?`<h3 style="margin-top:18px">Rumeurs et requêtes</h3><div class="grid">${sides.map(q=>sCard(q,0)).join('')}</div>`:''}
 ${done.length?`<details class="qjour"><summary>Journal du récit (${done.length})</summary>${done.map(q=>`<p><b>${esc(q.n)}</b>${h.sq[q.id].note?' — '+esc(h.sq[q.id].note):''}</p>`).join('')}</details>`:''}""")
# vue d'une quête
rep("""V.quete=()=>{
 const q=Q.find(x=>x.id===S.q.id),n=q.nodes[S.q.node];
 return `<h2>${q.n}</h2>${S.q.msg?`<p class="small" style="color:var(--gold)">${S.q.msg}</p>`:''}<p class="story">${esc(n.t)}</p>${n.rw?`<button class="main" data-a="qdone">Recevoir la récompense</button>`:`<div class="acts">${n.ch.map((c,i)=>`<button data-a="choice" data-v="${i}">${esc(c.l)}${c.chk?` <span class="tag">${STN[c.chk.s]}, DD ${c.chk.dc}</span>`:''}${c.fight?' <span class="tag">combat</span>':''}</button>`).join('')}</div>`}`;
};""","""const sCh=n=>(n.ch||[]).filter(c=>!c.if||c.if(S.hero,SFL()));
const fmtStory=t=>t.split(/\\n\\n+/).map(p=>/^\\[ CODEX \\]/.test(p)?`<p class="codex qcx">${esc(p)}</p>`:`<p class="story">${esc(p)}</p>`).join('');
V.quete=()=>{
 const q=sFind(S.q.id),n=q.nodes[S.q.node],ch=sCh(n);
 return `<p class="qacth">${q.main?`Acte ${q.act===1?'I':q.act===2?'II':'III'} — ${ACTN[q.act]}`:'Quête secondaire'}</p><h2>${esc(q.n)}</h2>${S.q.msg?`<p class="small qmsg">${S.q.msg}</p>`:''}${fmtStory(sTxt(n.t))}${n.rw?`<button class="main" data-a="qdone">Recevoir la récompense</button>`:`${n.riddle?`<div class="qriddle"><label for="qriddle" class="small">Ta réponse</label><div class="row"><input id="qriddle" maxlength="60" autocomplete="off" autocapitalize="off"><button class="main" data-a="qriddle">Répondre</button></div></div>`:''}<div class="acts">${ch.map((c,i)=>`<button data-a="choice" data-v="${i}">${esc(c.l)}${c.chk?` <span class="tag">${STN[c.chk.s]}, DD ${c.chk.dc}</span>`:''}${c.fight?' <span class="tag">combat</span>':''}${c.duel?' <span class="tag">duel</span>':''}${c.cost?` <span class="tag">${c.cost} or</span>`:''}${c.task?' <span class="tag">en route</span>':''}</button>`).join('')}</div>`}`;
};""")
rep("""function goNode(id,msg){
 const q=Q.find(x=>x.id===S.q.id),n=q.nodes[id],h=S.hero;S.q.node=id;S.q.msg=msg||'';""","""function goNode(id,msg){
 const q=sFind(S.q.id),n=q.nodes[id],h=S.hero;SFL();S.q.node=id;S.q.msg=msg||'';S.q.rt=null;const x=h.sq[q.id]||(h.sq[q.id]={st:'act'});x.node=id;if(x.st!=='done')x.st='act';
 if(n.set)Object.assign(h.fl,n.set);if(n.note)x.note=sTxt(n.note);if(n.mem&&!h.mem.includes(n.mem))h.mem.push(n.mem);""")
rep(" quest:v=>{S.q={id:v,node:'start'};go('quete')},",
""" quest:v=>{const q=sFind(v),h=S.hero;if(!q)return;SFL();let x=h.sq[v];if(x&&(x.st==='done'||x.st==='task'))return;if(!x){h.sq[v]={st:'act',node:'start'};S.q={id:v,node:'start'};return goNode('start')}S.q={id:v,node:x.node};if(x.st==='ready'){x.st='act';return goNode(x.node)}save();go('quete')},
 qriddle:()=>{if(!S.q)return;const q=sFind(S.q.id),n=q.nodes[S.q.node],el=$('#qriddle'),raw=(el?el.value:'').trim().slice(0,60),v=norm(raw);if(!v||!n.riddle)return;
  if(n.riddle.ans.some(a=>norm(a)===v))return goNode(n.riddle.ok,`« ${esc(raw)} » : la pierre frémit. C'est la bonne réponse.`);
  S.q.rt=(S.q.rt==null?n.riddle.tries:S.q.rt)-1;if(S.q.rt<=0)return goNode(n.riddle.ko,`« ${esc(raw)} » : rien ne se passe.`);S.q.msg=`« ${esc(raw)} » : rien ne se passe. Encore ${S.q.rt} essai${S.q.rt>1?'s':''}.`;save();render()},""")
rep(" choice:v=>{const q=Q.find(x=>x.id===S.q.id),c=q.nodes[S.q.node].ch[+v],h=S.hero;\n  if(c.go)return goNode(c.go);",
""" choice:v=>{const q=sFind(S.q.id),c=sCh(q.nodes[S.q.node])[+v],h=S.hero;if(!c)return;SFL();
  if(c.cost){if(h.gold<c.cost){S.q.msg=`Il te faut ${c.cost} pièces d'or.`;return render()}h.gold-=c.cost}
  if(c.set)Object.assign(h.fl,c.set);if(c.note)h.sq[q.id].note=sTxt(c.note);
  if(c.go)return goNode(c.go);
  if(c.task){const t={...c.task,c:0};if(t.dl==='gates'){if(!S.gates||S.gates.until<Date.now())genGates();t.dlt=S.gates.until}if(t.k==='dj')h.fl.lead=t.dj;Object.assign(h.sq[q.id],{st:'task',node:t.next,task:t});S.q=null;save();view='aventure';render();return}
  if(c.duel){const D=c.duel,nn=genNPC([D.name,D.race,D.cls,clamp(h.lvl+D.dl,1,30),null]);nn.glad=1;const o=combatant(nn);return startFight(o,{kind:'pvp',noFlee:1,intro:`Le héraut annonce : ${esc(h.name)} contre ${esc(D.name)} !`,win:()=>{S.q.after=D.win;return['La foule scande ton nom.']},lose:()=>{S.q.after=D.lose;return["Les guérisseurs de l'arène te remettent sur pied."]},back:'aventure'})}""")
rep("win:()=>{const r=monWin(m)();S.q.after=c.fight.win;return r},lose:()=>{S.q.after='fail';","win:()=>{const r=monWin(m)();S.q.after=c.fight.win;return r},lose:()=>{S.q.after=c.fight.lose||'fail';")
rep(" qdone:()=>{const q=Q.find(x=>x.id===S.q.id),n=q.nodes[S.q.node],h=S.hero;h.quests[q.id]=1;const rw={...n.rw};if(rw.item)rw.item=makeItem(pick(['arme','armure','amulette','anneau','cape']),h.lvl,rw.item,h.cls);const out=reward(rw,'Quête accomplie : '+q.n);news(`${h.name} a accompli « ${q.n} ».`);",
""" qdone:()=>{const q=sFind(S.q.id),n=q.nodes[S.q.node],h=S.hero;SFL();const x=h.sq[q.id];x.st='done';x.t=Date.now();const rw=n.rw||{},RW={xp:Math.round(xpNext(q.lvl)*(rw.xpf||0)),gold:rw.gold||0};if(rw.item)RW.item=makeItem(pick(['arme','armure','amulette','anneau','cape']),h.lvl,rw.item,h.cls);const out=reward(RW,'Quête accomplie : '+q.n);
  if(rw.title){h.titles=h.titles||[];if(!h.titles.includes(rw.title)){h.titles.push(rw.title);out.push(`<b>Titre obtenu : ${rw.title}</b>`)}}
  if(rw.unlock==='salle')out.push('<b>La salle de la Guilde est maintenant dans ton menu.</b>');
  if(q.endAct){h.act=q.endAct+1;news(`${h.name} a achevé l'acte ${q.endAct===1?'I':'II'} de son histoire.`)}else news(`${h.name} a accompli « ${q.n} ».`);""")
# Entrée pour les énigmes
rep("document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target&&e.target.id==='riddle'){e.preventDefault();H.acurtxt()}});",
    "document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target&&e.target.id==='riddle'){e.preventDefault();H.acurtxt()}if(e.key==='Enter'&&e.target&&e.target.id==='qriddle'){e.preventDefault();H.qriddle()}});")
# chasses et brèches font avancer les quêtes
rep("win:monWin(m),back:'aventure'})},","win:()=>monWin(m)().concat(sEvent('hunt',+v)),back:'aventure'})},")
rep("win:()=>{const first=!dj.gate","win:sWrap(()=>{const first=!dj.gate")
rep("return monWin(A)()},lose:()=>{S.run=null;return['La brèche te recrache, brisé.']}","return monWin(A)()}),lose:()=>{S.run=null;return['La brèche te recrache, brisé.']}")
rep("else h.clears[dj.id]=1;dly().g++;S.run=null;","else h.clears[dj.id]=1;dly().g++;S.run=null;if(dj.gate&&!dj.red&&dj.id!=='abyss')sEvent('gate');if(dj.hid){h.clears[dj.hid]=1;sEvent('dj',dj.hid)}")
# brèches légendaires cachées dans les brèches ordinaires
rep(" dungeon:v=>{const g=findDJ(v);hist(`Entre dans ${g.n}${g.sealed?' (SCELLÉE)':''} — niveaux ${g.min}-${g.max}`);S.run={id:v,room:0,log:[`Tu franchis ${g.n.replace(/^Brèche/,'la brèche')}. La lumière du jour disparaît derrière toi.`].concat(g.sealed?",
    " dungeon:v=>{const g=findDJ(v),sdj=secretDJ(g);hist(`Entre dans ${g.n} — niveaux ${g.min}-${g.max}`);S.run={id:v,room:0,log:[sdj?`Tu franchis la déchirure… et ce n'est pas une brèche ordinaire. L'air sent la pierre ancienne et la fumée. Tu reconnais l'endroit : ${sdj.n}.`:`Tu franchis ${g.n.replace(/^Brèche/,'la brèche')}. La lumière du jour disparaît derrière toi.`].concat(g.sealed?")
# la liste ne trahit plus rien
rep("${S.gates.list.map(g=>`${g.rank}${g.sealed?' (scellée)':''}`).join(', ')}","${S.gates.list.map(g=>g.rank).join(', ')}")
rep("cls:(g.sealed?'sealed ':'')+(i===0?'hot':'')","cls:(i===0?'hot':'')")
rep("extra:`${g.sealed?'<div class=\"gnote\"><i>Un halo anormalement sombre entoure cette brèche.</i></div>':''}","extra:`")
i=s.index("\n <h2 style=\"margin-top:22px\">Brèches légendaires</h2>");j=s.index("`};",i)
s=s[:i]+s[j:]
# menu : salle de la Guilde
rep("['guilde','Guilde'],","['guilde','Guilde'],['salle','Salle de la Guilde'],")
rep("const IC={","const IC={salle:'M3 21h18M5 21V10l7-6 7 6v11M9 21v-6h6v6',")
s=s.replace("NAV.map(","navL().map(")
rep("const NAV=[","const navL=()=>NAV.filter(([k])=>k!=='salle'||(S&&S.hero&&S.hero.fl&&S.hero.fl.salle));\nconst NAV=[")
# accueil : la quête en cours, sans révéler de niveau
rep("const nq=Q.find(q=>!h.quests[q.id]),","const nq=sMain(),")
rep("<div class=\"small\">${h.lvl>=nq.lvl?'Une nouvelle aventure t\\'attend.':'Disponible au niveau '+nq.lvl+'.'}</div><div class=\"small dim\" style=\"margin-top:4px\">Niveau conseillé ${nq.lvl}</div>",
    "<div class=\"small\">${h.lvl>=nq.lvl||(h.sq&&h.sq[nq.id])?esc(nq.hook):'Le récit reprendra quand tu seras plus fort.'}</div>")
rep("'<p>Toutes les quêtes sont accomplies. Les donjons t\\'attendent.</p>'","'<p>La suite du récit s\\'écrit encore…</p>'")
rep("quêtes ${Object.keys(h.quests).join(', ')||'aucune'}","quêtes ${Object.keys(h.sq||{}).filter(sDone).join(', ')||'aucune'}")
rep("if(S.q&&!S.q.after)view='quete';else if(S.q)S.q=null;","if(S.q&&!sFind(S.q.id))S.q=null;if(S.q&&!S.q.after)view='quete';else if(S.q)S.q=null;")
css="""
.qacth{margin:0 0 2px;font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:var(--dim);font-weight:700}
.qc{display:flex;flex-direction:column}.qc button{margin-top:10px;align-self:flex-start}
.qmain{border-left:5px solid #c99a3a;padding-left:14px}
.qmsg{color:#6a4a10;font-weight:700}
.qcx{margin:12px 0;white-space:pre-line}
.qriddle{margin:12px 0}.qriddle input{flex:1;min-width:160px}
.qjour{margin-top:20px}.qjour summary{cursor:pointer;font-weight:700;font-size:17px}.qjour p{margin:8px 0}
"""
k=s.index('</style>');s=s[:k]+css+s[k:]
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 06h30'",s)
open(P,'w').write(s);print('ok')
