# La Brèche du Monde : un titan commun à tous les joueurs, une semaine, tableau des dégâts, récompenses selon la participation
import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
js=r"""
/* ===== La Brèche du Monde (titan commun, table Supabase world_hits / vue world_board) ===== */
const WB={hp:60000,turns:8,perDay:3,cap:3000};
const TITANS=[
 {n:'Le Colosse de cendre',base:'Golem de fer',d:"Un géant de fer rougi, haut comme une tour, qui marche dans sa propre fumée."},
 {n:'La Mère des Brèches',base:'Œil des profondeurs',d:"Un œil immense, entouré de bouches, qui enfante de petites déchirures à chaque battement de paupière."},
 {n:'Vorgath le Dévoreur',base:'Ver pourpre',d:"Un ver plus long qu'une rivière, qui creuse sous Brumefosse et fait trembler les caves."},
 {n:"L'Aile de nuit",base:'Dragon rouge adulte',d:"Un dragon sans yeux, aux ailes d'ombre, qui ne chasse que les nuits sans lune."}];
const wbWeek=w=>'s'+(w==null?weekId():w);
const wbTitan=w=>TITANS[((w==null?weekId():w)%TITANS.length+TITANS.length)%TITANS.length];
let WBS={st:'idle',cur:null,prev:null,today:0,err:'',at:0};
const torDay=()=>new Date(new Date().toLocaleString('en-US',{timeZone:'America/Toronto'})).toDateString();
async function wbLoad(force){if(!AU||(!force&&WBS.st==='loading'))return;if(!force&&Date.now()-WBS.at<60000&&WBS.st==='ok')return;WBS.st='loading';
 try{const w=weekId(),get=wk=>sbFetch(`/rest/v1/world_board?select=user_id,pseudo,dmg,coups&week=eq.${wbWeek(wk)}&order=dmg.desc`);const [c,p]=await Promise.all([get(w),get(w-1)]);
  const tk=await auToken();const mine=await sbFetch(`/rest/v1/world_hits?select=at&user_id=eq.${AU.uid}&order=at.desc&limit=10`,{headers:{Authorization:'Bearer '+tk}});
  WBS={st:'ok',cur:c||[],prev:p||[],today:(mine||[]).filter(x=>new Date(new Date(x.at).toLocaleString('en-US',{timeZone:'America/Toronto'})).toDateString()===torDay()).length,err:'',at:Date.now()}}
 catch(e){WBS={st:'err',cur:null,prev:null,today:0,err:/relation|does not exist|42P01|404|schema cache/i.test(String(e.message)+e.code)?'nosrv':frErr(e),at:Date.now()}}
 if(view==='donjons')render()}
const wbTot=b=>(b||[]).reduce((t,x)=>t+(x.dmg||0),0);
function wbReward(share,beaten){const h=S.hero,k=beaten?1:.5,r={xp:Math.round(xpNext(h.lvl)*(.15+Math.min(.45,share*3))*k),gold:Math.round((300+h.lvl*30)*(1+Math.min(3,share*20))*k)};
 r.item=makeItem(pick(['arme','armure','amulette','anneau','cape','tete','pieds','mains']),h.lvl,beaten?(share>=.10?4:share>=.03?3:2):2,h.cls);return r}
function wbCard(){const h=S.hero;if(!GATE&&!AU)return `<div class="gcard wbc"><div class="gbody"><h3>La Brèche du Monde</h3><div class="gmeta">Une brèche géante, commune à tous les Éveillés du serveur. Elle se joue sur le site en ligne, avec ton compte.</div></div></div>`;
 if(!AU)return '';if(WBS.st==='idle'){setTimeout(()=>wbLoad(),0);return `<div class="gcard wbc"><div class="gbody"><h3>La Brèche du Monde</h3><div class="gmeta">Le Codex sonde la brèche…</div></div></div>`}
 if(WBS.st==='err')return `<div class="gcard wbc"><div class="gbody"><h3>La Brèche du Monde</h3><div class="gmeta">${WBS.err==='nosrv'?"La Brèche du Monde n'est pas encore ouverte sur ce serveur.":'Impossible de joindre la Brèche du Monde : '+esc(WBS.err)}</div></div><div class="gact"><button data-a="wbref">Réessayer</button></div></div>`;
 if(WBS.st==='loading'&&!WBS.cur)return `<div class="gcard wbc"><div class="gbody"><h3>La Brèche du Monde</h3><div class="gmeta">Le Codex sonde la brèche…</div></div></div>`;
 const T=wbTitan(),tot=wbTot(WBS.cur),left=Math.max(0,WB.hp-tot),beaten=left<=0,me=(WBS.cur||[]).find(x=>x.user_id===AU.uid),myd=me?me.dmg:0,tries=Math.max(0,WB.perDay-WBS.today),wk=weekId(),h2=h.wb=h.wb||{};
 const prevB=WBS.prev||[],pme=prevB.find(x=>x.user_id===AU.uid),pTot=wbTot(prevB),canPrev=pme&&!h2['c'+(wk-1)],canCur=beaten&&me&&!h2['c'+wk];
 const daysLeft=Math.max(1,Math.ceil((RED0+(wk+1)*WK-Date.now())/864e5));
 const top=(WBS.cur||[]).slice(0,10);
 return `<div class="gcard wbc"><div class="gbody"><h3>La Brèche du Monde : ${esc(T.n)}</h3><div class="gmeta">${esc(T.d)} Tous les Éveillés du serveur le combattent ensemble, cette semaine seulement.</div>
 <div class="wbbar" role="img" aria-label="Vie du titan : ${left} sur ${WB.hp}"><i style="width:${left/WB.hp*100}%"></i><span>${beaten?'Le titan est tombé !':`${left.toLocaleString('fr-CA')} / ${WB.hp.toLocaleString('fr-CA')} PV`}</span></div>
 <div class="small" style="margin-top:6px">${beaten?'La brèche se referme. Réclame ta part du butin.':`Se referme dans ${daysLeft} jour${daysLeft>1?'s':''}.`} Ta part : <b>${myd.toLocaleString('fr-CA')} dégâts${tot?` (${Math.round(myd/tot*1000)/10} %)`:''}</b> · Assauts aujourd'hui : ${WB.perDay-tries} / ${WB.perDay}</div>
 ${top.length?`<details class="wbtop"><summary>Tableau des dégâts (${(WBS.cur||[]).length} Éveillé${(WBS.cur||[]).length>1?'s':''})</summary><table><tbody>${top.map((x,i)=>`<tr${x.user_id===AU.uid?' class="me"':''}><td>${i+1}</td><td>${esc(x.pseudo)}</td><td style="text-align:right">${x.dmg.toLocaleString('fr-CA')}</td><td style="text-align:right">${tot?Math.round(x.dmg/tot*1000)/10:0} %</td></tr>`).join('')}</tbody></table></details>`:''}
 ${canPrev?`<p class="small" style="margin:8px 0 0"><b>Butin de la semaine dernière à réclamer</b> (${wbTitan(wk-1).n}${pTot>=WB.hp?', vaincu':', retiré avant sa chute'}).</p>`:''}</div>
 <div class="gact">${canPrev?`<button class="genter" data-a="wbclaim" data-v="${wk-1}">Réclamer l'ancien butin</button>`:''}${canCur?`<button class="genter" data-a="wbclaim" data-v="${wk}">Réclamer ma part</button>`:''}${!beaten?`<button class="genter" data-a="wbgo" ${tries<=0||h.hp<=0?'disabled':''}>${tries<=0?'Reviens demain':'Affronter le titan <span aria-hidden="true">›</span>'}</button>`:''}<button data-a="wbref" title="Actualiser">↻</button></div></div>`}
"""
rep("const tleft=t=>",js+"\nconst tleft=t=>")
# carte dans la page des brèches
rep("return o.slice(0,e)+`<div class=\"glist\">${redCard()}</div>`+o.slice(e)}}","return o.slice(0,e)+`<div class=\"glist\">${wbCard()}${redCard()}</div>`+o.slice(e)}}")
# combat limité en tours, sans pénalité de mort
rep("function check(){if(C.over)return true;","function check(){if(C.over)return true;if(C.o.maxTurns&&C.turn>C.o.maxTurns&&C.a.hp>0){clog(`<b>Le titan</b> te repousse hors de la brèche d'un revers d'aile. L'assaut est terminé.`,'sys');end(true);return true}")
rep("if(o.kind==='pvp'){[h.hp,h.mp]=C.prev}else{h.hp=a.hp;h.mp=a.mp}","if(o.kind==='pvp'||o.titan){[h.hp,h.mp]=C.prev}else{h.hp=a.hp;h.mp=a.mp}")
rep("if(!win&&o.kind!=='pvp'){const lost=","if(!win&&o.kind!=='pvp'&&!o.titan){const lost=")
rep("if(win&&o.kind!=='pvp'){const n=C.foes.length;","if(win&&o.kind!=='pvp'&&!o.titan){const n=C.foes.length;")
# actions
rep(" isel:v=>{",""" wbref:()=>{WBS.at=0;wbLoad(true);render()},
 wbgo:async()=>{const h=S.hero;if(!AU||WBS.st!=='ok')return;await wbLoad(true);if(WBS.today>=WB.perDay)return render();const T=wbTitan(),tot=wbTot(WBS.cur),left=Math.max(1,WB.hp-tot),b=mkMon(T.base,Math.min(32,h.lvl+3)),m=mkBoss({...b,boss:1,name:T.n,mk:T.base,hp:left,maxhp:WB.hp,atk:b.atk+3,db:b.db+3,ca:b.ca+2,sp:{n:'Onde de la brèche',every:3,dmg:[Math.max(3,Math.floor(h.lvl/3)),8],dc:12+Math.floor(h.lvl/2)}});m.unq=1;
  const send=async()=>{const dmg=clamp(left-Math.max(0,m.hp),0,WB.cap);if(!dmg)return '<p>Le titan n\\'a même pas remarqué ta présence.</p>';try{const tk=await auToken();await sbFetch('/rest/v1/world_hits',{method:'POST',headers:{Authorization:'Bearer '+tk,Prefer:'return=minimal'},body:JSON.stringify({week:wbWeek(),pseudo:AU.pseudo||h.name,dmg})});hist(`Brèche du Monde : ${dmg} dégâts à ${T.n}`);WBS.at=0;wbLoad(true);return `Tes ${dmg.toLocaleString('fr-CA')} dégâts sont inscrits au tableau du Codex.`}catch(e){return `Le Codex n'a pas pu inscrire tes dégâts (${esc(frErr(e))}).`}};
  let pend=null;startFight([m],{kind:'pve',titan:1,noFlee:1,maxTurns:WB.turns,back:'donjons',intro:`${esc(T.d)} Tu as ${WB.turns} tours pour frapper le plus fort possible.`,win:()=>{pend=send();return['Fin de l\\'assaut.']},lose:()=>{pend=send();return['Le titan t\\'a jeté hors de la brèche. Les guérisseurs de la Guilde te remettent sur pied.']}});
  const iv=setInterval(async()=>{if(pend){clearInterval(iv);const t=await pend;const box=$('#main');if(box)box.insertAdjacentHTML('afterbegin',`<div class="card" style="margin-bottom:12px"><b>Brèche du Monde</b><p style="margin:4px 0 0">${t}</p></div>`)}},400)},
 wbclaim:v=>{const h=S.hero,w=+v;h.wb=h.wb||{};if(h.wb['c'+w])return;const b=w===weekId()?WBS.cur:WBS.prev,me=(b||[]).find(x=>x.user_id===AU.uid);if(!me)return;const tot=wbTot(b),share=tot?me.dmg/tot:0,beaten=tot>=WB.hp;h.wb['c'+w]=1;
  const out=reward(wbReward(share,beaten),`Brèche du Monde : ${wbTitan(w).n}`);if(beaten&&b[0]&&b[0].user_id===AU.uid){h.titles=h.titles||[];if(!h.titles.includes('Fléau des titans')){h.titles.push('Fléau des titans');out.push('<b>Titre obtenu : Fléau des titans</b>')}}
  save();render();$('#main').insertAdjacentHTML('afterbegin',`<div class="card" style="margin-bottom:14px"><b>Butin de la Brèche du Monde</b> (${Math.round(share*1000)/10} % des dégâts${beaten?'':', titan retiré avant sa chute : demi-butin'})<ul>${out.map(x=>'<li>'+x+'</li>').join('')}</ul></div>`)},
 isel:v=>{""")
css="""
.gcard.wbc{border-color:#c99a3a;box-shadow:0 0 0 1px #000,0 0 22px #c99a3a55,inset 0 0 30px #3a2a1466}
.wbbar{position:relative;height:22px;margin-top:10px;border-radius:11px;background:#120a06;border:1px solid #6b4a22;overflow:hidden}
.wbbar i{position:absolute;inset:0 auto 0 0;background:linear-gradient(#ff6b5e,#8a1a12)}.wbbar span{position:relative;display:block;text-align:center;font-weight:800;font-size:13px;line-height:20px;color:#fff;text-shadow:0 0 3px #000,0 0 3px #000}
.wbtop{margin-top:8px}.wbtop summary{cursor:pointer;font-weight:700}.wbtop table{width:100%;margin-top:6px;font-size:14px}.wbtop tr.me{background:#3a2a1488;font-weight:700}
"""
k=s.index('</style>');s=s[:k]+css+s[k:]
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 10h00'",s)
open(P,'w').write(s);print('ok')
