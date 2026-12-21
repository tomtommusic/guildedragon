import re
P='/home/claude/guildedragon/index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)

# ---------- effets de la guilde dans heroFx ----------
rep(" f.crit=Math.min(2,f.crit);return f}",
 " if(h.pg&&!h.npc){const G=h.pg,T=G.tal||[];if(G.bonus==='ca')f.ca+=1;if(T.includes('g1'))f.dmg+=1;if(T.includes('g2'))f.ca+=1;if(T.includes('g3'))f.atk+=1;if(T.includes('f1'))f.gold+=5;if(T.includes('f3'))f.mf=(f.mf||0)+3;if(T.includes('v1'))f.pot+=10;if(T.includes('v3'))f.pvp5=1}\n f.crit=Math.min(2,f.crit);return f}")
rep("if(f.sets.echo)x=Math.round(x*1.1);return x}","if(f.sets.echo)x=Math.round(x*1.1);if(f.pvp5)x=Math.round(x*1.05);return x}")
rep("xp=Math.round(xp*(h.race==='humain'?1.1:1)*(h.guild==='veilleurs'?1.1:1));",
    "xp=Math.round(xp*(h.race==='humain'?1.1:1)*(h.guild==='veilleurs'?1.1:1)*(h.pg?(h.pg.bonus==='xp'?1.1:1)*((h.pg.tal||[]).includes('f2')?1.05:1):1));")
rep("gold=Math.round(gold*(h.guild==='main'?1.1:1)*","gold=Math.round(gold*(h.guild==='main'?1.1:1)*(h.pg&&h.pg.bonus==='or'?1.1:1)*")
# Brèche du Monde : +1 assaut avec Cri de ralliement
rep("tries=Math.max(0,WB.perDay-WBS.today)","tries=Math.max(0,wbDay()-WBS.today)")
rep("if(WBS.today>=WB.perDay)return render();","if(WBS.today>=wbDay())return render();")
s=s.replace("Assauts aujourd\\'hui : ${WB.perDay-tries} / ${WB.perDay}","Assauts aujourd\\'hui : ${wbDay()-tries} / ${wbDay()}")
rep("const wbWk=l=>","const wbDay=()=>WB.perDay+(S.hero&&S.hero.pg&&(S.hero.pg.tal||[]).includes('v2')?1:0);\nconst wbWk=l=>")

# ---------- données, réseau, rendu ----------
CODE=r'''
/* ===== Guildes de joueurs (Supabase) ===== */
const GFOUND=50000;
const GBON={ca:['+1 CA','Les membres se couvrent les uns les autres.'],or:["+10 % d'or",'La guilde négocie chaque butin.'],xp:["+10 % d'expérience",'Les anciens forment les nouveaux.']};
const GTAL={g:['Guerre',[['g1','Lames affûtées','+1 aux dégâts'],['g2','Formation serrée','+1 CA'],['g3','Fureur commune','+1 à l\'attaque']]],
 f:['Fortune',[['f1','Coffres communs','+5 % d\'or'],['f2','Savoir partagé','+5 % d\'expérience'],['f3','Flair du pilleur','Trouvaille +3 %']]],
 v:['Vie de guilde',[['v1','Infirmerie','Potions +10 %'],['v2','Cri de ralliement','+1 assaut par jour à la Brèche du Monde'],['v3','Bannière','+5 % de PV max']]]};
const GCOST=[400,900,1600],gTalN=id=>{const b=GTAL[id[0]];return b&&b[1][+id[1]-1]};
const GPTS={wb:'Brèche du Monde',quete:'Quête',breche:'Brèche fermée',abime:"Gardien de l'Abîme",arene:'Arène'};
const ECOL=[['#9b1c1c','Gueules (rouge)'],['#1f4e9c','Azur (bleu)'],['#1f6b3a','Sinople (vert)'],['#1b1b1b','Sable (noir)'],['#5b2a6e','Pourpre'],['#d4a52c','Or'],['#e8e8e8','Argent'],['#b5651d','Tanné (orange)'],['#6aa6d8','Bleu ciel'],['#6b4a2b','Brun']];
const EPART=[['plain','Plein'],['pale','Parti'],['fess','Coupé'],['bend','Tranché'],['quarter','Écartelé'],['chevron','Chevron']];
const ECH=['Dragon','Loup','Lion','Aigle','Cerf','Ours','Corbeau','Serpent','Griffon','Phénix','Sanglier','Hibou','Épée','Épées croisées','Hache','Marteau','Main','Œil','Soleil levant','Lune et étoile','Couronne','Crâne','Chêne','Tour'];
const ECR=['Couronne','Heaume','Soleil','Dragon'],ESU=['Lauriers','Ailes','Épées et ruban','Chêne'];
const EDEF={s:0,p:'pale',f:['#1f4e9c','#e8e8e8'],c:0,cc:'#d4a52c',t:-1,u:0};
function embFill(e){const[a,b]=e.f||EDEF.f;return {plain:a,pale:`linear-gradient(90deg,${a} 50%,${b} 50%)`,fess:`linear-gradient(180deg,${a} 50%,${b} 50%)`,bend:`linear-gradient(135deg,${a} 50%,${b} 50%)`,quarter:`conic-gradient(${a} 0 25%,${b} 0 50%,${a} 0 75%,${b} 0)`,chevron:`conic-gradient(from 135deg at 50% 38%,${b} 0 90deg,${a} 0)`}[e.p]||a}
const emask=u=>`-webkit-mask:url(${u}) center/contain no-repeat;mask:url(${u}) center/contain no-repeat`;
function embHtml(e,sz=96){e={...EDEF,...(e||{})};const s=+e.s||0,top=e.t>=0?'20%':'8%',hh=e.u>=0?'66%':'78%';
 return `<span class="pemb" style="width:${sz}px;height:${sz}px">${e.u>=0?`<img class="pe-u" src="ge/s${e.u}.png" alt="">`:''}<span class="pe-sh" style="top:${top};height:${hh}"><span class="pe-f" style="background:${embFill(e)};${emask(`ge/m${s}.png`)}"></span><span class="pe-c" style="background:${e.cc};${emask(`ge/c${e.c}.png`)}"></span><img class="pe-e" src="ge/e${s}.png" alt=""></span>${e.t>=0?`<img class="pe-t" src="ge/t${e.t}.png" alt="">`:''}</span>`}
let GS={st:'idle',mine:null,list:[],mem:[],log:[],at:0,err:''},GED=null,GNEW=null;
const gH=async()=>({Authorization:'Bearer '+await auToken()});
async function gLoad(force){const h=S.hero;if(!AU||!h||(!force&&(GS.st==='loading'||(GS.st==='ok'&&Date.now()-GS.at<60000))))return;GS.st='loading';
 try{const H=await gH();const me=await sbFetch(`/rest/v1/guild_members?select=guild_id,name,lvl,cls&user_id=eq.${AU.uid}`,{headers:H});const gid=me&&me[0]&&me[0].guild_id;
  const list=await sbFetch('/rest/v1/guilds?select=*&order=total.desc&limit=50',{headers:H});let mem=[],log=[];
  if(gid){[mem,log]=await Promise.all([sbFetch(`/rest/v1/guild_members?select=user_id,name,lvl,cls,pts&guild_id=eq.${gid}&order=pts.desc`,{headers:H}),sbFetch(`/rest/v1/guild_log?select=name,src,pts,at&guild_id=eq.${gid}&order=at.desc&limit=10`,{headers:H})]);
   if(me[0].name!==h.name||me[0].lvl!==h.lvl||me[0].cls!==h.cls)sbFetch(`/rest/v1/guild_members?user_id=eq.${AU.uid}`,{method:'PATCH',headers:{...H,Prefer:'return=minimal'},body:JSON.stringify({name:h.name.slice(0,40),lvl:h.lvl,cls:h.cls})}).catch(()=>{})}
  const mine=gid?(list||[]).find(g=>g.id===gid)||((await sbFetch(`/rest/v1/guilds?select=*&id=eq.${gid}`,{headers:H}))||[])[0]:null;
  const cnt={};(await sbFetch('/rest/v1/guild_members?select=guild_id',{headers:H})||[]).forEach(m=>cnt[m.guild_id]=(cnt[m.guild_id]||0)+1);
  GS={st:'ok',mine,list:list||[],mem:mem||[],log:log||[],cnt,at:Date.now(),err:''};
  const old=JSON.stringify(h.pg||null);h.pg=mine?{id:mine.id,name:mine.name,bonus:mine.bonus,emb:mine.emblem,tal:mine.talents||[],chief:mine.chief===AU.uid}:null;if(JSON.stringify(h.pg)!==old)save()}
 catch(e){GS={...GS,st:'err',at:Date.now(),err:/relation|does not exist|42P01|PGRST20|404|schema cache/i.test(String(e.message)+e.code)?'nosrv':frErr(e)}}
 if(view==='guilde')render()}
async function gPts(src,p){const h=S.hero;if(!AU||!h||!h.pg||!(p>0))return;try{const H=await gH();const r=await sbFetch('/rest/v1/rpc/guild_add_points',{method:'POST',headers:H,body:JSON.stringify({p_src:src,p_pts:Math.round(p)})});if(r>0)hist(`Guilde ${h.pg.name} : +${r} points (${GPTS[src]||src})`)}catch(e){}}
async function gDo(fn){try{await fn();await gLoad(true)}catch(e){toast('La guilde : '+frErr(e))}}
const gBar=(v,m)=>`<div class="bar" style="height:10px"><i style="width:${clamp(v/m*100,0,100)}%;background:#c9a24f"></i></div>`;
function gTree(g,chief){const T=g.talents||[];return `<div class="gtree">${Object.entries(GTAL).map(([b,[bn,L]])=>`<div class="gbr"><h4>${bn}</h4>${L.map(([id,n,d],i)=>{const own=T.includes(id),open=!own&&(i===0||T.includes(L[i-1][0])),goal=g.goal===id;return `<div class="gtal${own?' own':''}${goal?' goal':''}${!own&&!open?' lock':''}"><b>${own?'✦ ':''}${n}</b><span class="small">${d}</span><span class="small dim">${own?'Débloqué':GCOST[i]+' points'}</span>${chief&&open?`<div class="row" style="gap:6px;margin-top:4px">${goal?'':`<button class="sm" data-a="ggoal" data-v="${id}">Objectif</button>`}${g.points>=GCOST[i]?`<button class="sm main" data-a="gunl" data-v="${id}">Débloquer</button>`:''}</div>`:''}</div>`}).join('')}</div>`).join('')}</div>`}
function gEditor(){const e=GED;const sw=(k,v,cur)=>ECOL.map(([c,n])=>`<button class="gsw${cur===c?' on':''}" title="${n}" data-a="ged" data-v="${k}:${c}"><i style="background:${c}"></i><span>${n.split(' ')[0]}</span></button>`).join('');
 return `<div class="gedit"><div class="gprev">${embHtml(e,170)}</div><div class="gctl">
 <h4>Forme de l'écu</h4><div class="gopts">${[0,1,2,3,4,5].map(i=>`<button class="gopt${e.s===i?' on':''}" data-a="ged" data-v="s:${i}"><img src="ge/e${i}.png" alt="Écu ${i+1}"></button>`).join('')}</div>
 <h4>Partition du fond</h4><div class="gopts">${EPART.map(([k,n])=>`<button class="gopt txt${e.p===k?' on':''}" data-a="ged" data-v="p:${k}"><i style="background:${embFill({...e,p:k})}"></i>${n}</button>`).join('')}</div>
 <h4>Première couleur</h4><div class="gopts">${sw('f0',0,e.f[0])}</div>${e.p!=='plain'?`<h4>Seconde couleur</h4><div class="gopts">${sw('f1',1,e.f[1])}</div>`:''}
 <h4>Symbole</h4><div class="gopts">${ECH.map((n,i)=>`<button class="gopt ch${e.c===i?' on':''}" title="${n}" data-a="ged" data-v="c:${i}"><i style="background:#3a2a14;${emask(`ge/c${i}.png`)}"></i></button>`).join('')}</div>
 <h4>Couleur du symbole</h4><div class="gopts">${sw('cc',0,e.cc)}</div>
 <h4>Cimier</h4><div class="gopts"><button class="gopt txt${e.t<0?' on':''}" data-a="ged" data-v="t:-1">Aucun</button>${ECR.map((n,i)=>`<button class="gopt${e.t===i?' on':''}" title="${n}" data-a="ged" data-v="t:${i}"><img src="ge/t${i}.png" alt="${n}"></button>`).join('')}</div>
 <h4>Supports</h4><div class="gopts"><button class="gopt txt${e.u<0?' on':''}" data-a="ged" data-v="u:-1">Aucun</button>${ESU.map((n,i)=>`<button class="gopt${e.u===i?' on':''}" title="${n}" data-a="ged" data-v="u:${i}"><img src="ge/s${i}.png" alt="${n}"></button>`).join('')}</div></div></div>`}
function pgHtml(){const h=S.hero;
 if(!AU)return `<p class="dim">Connecte-toi à ton compte pour fonder ou rejoindre une guilde de joueurs.</p>`;
 gLoad();if(GS.st==='err')return `<p class="dim">${GS.err==='nosrv'?'Le registre des guildes n\'est pas encore ouvert.':'Le registre des guildes est inaccessible : '+esc(GS.err)} <button data-a="gref">Réessayer</button></p>`;
 if(GS.st!=='ok')return `<p class="dim">Le greffier consulte le registre des guildes…</p>`;
 const g=GS.mine;
 if(g){const ch=g.chief===AU.uid,goal=g.goal&&gTalN(g.goal),gc=goal?GCOST[+g.goal[1]-1]:0;
  return `<div class="gcard"><div class="row" style="gap:16px;align-items:center">${embHtml(g.emblem,120)}<div><h2 style="margin:0">${esc(g.name)}</h2>${g.motto?`<p class="dim" style="margin:2px 0"><i>« ${esc(g.motto)} »</i></p>`:''}<p class="small" style="margin:4px 0">Bonus de guilde : <b>${GBON[g.bonus][0]}</b> · Chef : <b>${esc(g.chief_name||'?')}</b> · ${GS.mem.length} membre${GS.mem.length>1?'s':''}</p></div></div>
  <h3>Objectif de la guilde</h3>${goal?`<p style="margin:0 0 4px"><b>${goal[1]}</b> (${goal[2]}) : ${Math.min(g.points,gc)} / ${gc} points</p>${gBar(g.points,gc)}`:`<p class="dim">${ch?'Choisis le prochain talent à viser dans l\'arbre ci-dessous.':'Le chef n\'a pas encore choisi de talent à viser.'}</p>`}
  <p class="small dim">Réserve : <b>${g.points}</b> points · ${g.total} gagnés depuis la fondation. Tes actions rapportent des points à la guilde : Brèche du Monde, quêtes, brèches fermées, gardiens de l'Abîme, victoires à l'arène (300 au plus par jour et par membre).</p>
  <h3>Talents de la guilde</h3>${gTree(g,ch)}
  <h3>Membres</h3><table class="stack"><thead><tr><th>Nom</th><th>Classe</th><th>Niveau</th><th>Points apportés</th><th></th></tr></thead><tbody>${GS.mem.map(m=>`<tr><td><b>${esc(m.name)}</b>${m.user_id===g.chief?' <span class="tag">Chef</span>':''}${m.user_id===AU.uid?' (toi)':''}</td><td>${CL[m.cls]?CL[m.cls].n:'—'}</td><td>${m.lvl||'—'}</td><td>${m.pts}</td><td>${ch&&m.user_id!==AU.uid?`<button class="sm" data-a="gkick" data-v="${m.user_id}">Renvoyer</button>`:''}</td></tr>`).join('')}</tbody></table>
  ${GS.log.length?`<h3>Derniers exploits</h3><ul class="small">${GS.log.map(l=>`<li><b>${esc(l.name||'?')}</b> : +${l.pts} (${GPTS[l.src]||esc(l.src)})</li>`).join('')}</ul>`:''}
  ${GED?`<h3>Emblème</h3>${gEditor()}<label class="small">Devise <input id="gmotto" maxlength="80" value="${esc(g.motto||'')}"></label><div class="row" style="gap:8px;margin-top:8px"><button class="main" data-a="gsave">Enregistrer l'emblème</button><button data-a="gedx">Annuler</button></div>`:''}
  <div class="row" style="gap:8px;margin-top:14px">${ch&&!GED?`<button data-a="gedo">Modifier l'emblème et la devise</button>`:''}${ch?`<button data-a="gdel">Dissoudre la guilde</button>`:`<button data-a="gquit">Quitter la guilde</button>`}</div></div>`}
 if(GNEW)return `<div class="gcard"><h2 style="margin-top:0">Fonder une guilde</h2><p class="small dim">Coût : <b>${GFOUND.toLocaleString('fr-CA')} or</b> (tu en as ${h.gold.toLocaleString('fr-CA')}). Tu en deviens le chef.</p>
  <label>Nom de la guilde <input id="gname" maxlength="32" value="${esc(GNEW.name||'')}"></label><label>Devise (facultative) <input id="gmotto" maxlength="80" value="${esc(GNEW.motto||'')}"></label>
  <h4>Bonus de guilde</h4><div class="gopts">${Object.entries(GBON).map(([k,[n,d]])=>`<button class="gopt txt${GNEW.bonus===k?' on':''}" data-a="gbon" data-v="${k}" title="${d}">${n}</button>`).join('')}</div>
  <h3>Emblème</h3>${gEditor()}<div class="row" style="gap:8px;margin-top:10px"><button class="main" data-a="gfound" ${h.gold<GFOUND?'disabled':''}>Fonder la guilde</button><button data-a="gnewx">Annuler</button></div></div>`;
 return `<p>Les guildes sont fondées par les joueurs. Une guilde partage un bonus, un objectif et un arbre de talents que ses membres débloquent ensemble.</p>
 ${GS.list.length?`<div class="glist">${GS.list.map(g=>`<div class="gitem">${embHtml(g.emblem,72)}<div style="flex:1"><b>${esc(g.name)}</b>${g.motto?`<div class="small dim"><i>« ${esc(g.motto)} »</i></div>`:''}<div class="small">${GBON[g.bonus][0]} · ${GS.cnt[g.id]||0} membre${(GS.cnt[g.id]||0)>1?'s':''} · Chef : ${esc(g.chief_name||'?')} · ${g.total} points</div></div><button data-a="gjoin2" data-v="${g.id}">Rejoindre</button></div>`).join('')}</div>`:'<p class="dim">Aucune guilde n\'a encore été fondée.</p>'}
 <button class="main" data-a="gnew" style="margin-top:10px" ${h.gold<GFOUND?'disabled':''}>Fonder une guilde (${GFOUND.toLocaleString('fr-CA')} or)</button>${h.gold<GFOUND?` <span class="small dim">Il te manque ${(GFOUND-h.gold).toLocaleString('fr-CA')} or.</span>`:''}`}
'''
rep("function gladiators(){",CODE+"\nfunction gladiators(){")

# page des guildes : guildes de joueurs en haut, factions en dessous
i=s.find('V.guilde=()=>{');j=s.find('\nV.',i+5)
old=s[i:j]
oldf=old.replace('V.guilde=()=>{','const factionsHtml=()=>{',1)
s=s[:i]+oldf+"\nV.guilde=()=>`<h2>Les guildes</h2>${pgHtml()}<h2 style=\"margin-top:26px\">Les factions de Brumefosse</h2>${factionsHtml().replace(/<h2[^>]*>Les guildes<\\/h2>/,'')}`;"+s[j:]

# actions
ACT=r''' gref:()=>{GS.at=0;gLoad(true);render()},
 gnew:()=>{GNEW={name:'',motto:'',bonus:'ca'};GED={...EDEF,f:[...EDEF.f]};render()},gnewx:()=>{GNEW=null;GED=null;render()},
 gbon:v=>{GNEW.name=($('#gname')||{}).value||GNEW.name;GNEW.motto=($('#gmotto')||{}).value||GNEW.motto;GNEW.bonus=v;render()},
 ged:v=>{if(!GED)return;if(GNEW){GNEW.name=($('#gname')||{}).value||GNEW.name;GNEW.motto=($('#gmotto')||{}).value||GNEW.motto}const[k,x]=v.split(':');if(k==='f0')GED.f[0]=x;else if(k==='f1')GED.f[1]=x;else if(k==='cc')GED.cc=x;else if(k==='p')GED.p=x;else GED[k]=+x;render()},
 gedo:()=>{GED={...EDEF,...(GS.mine.emblem||{})};GED.f=[...(GED.f||EDEF.f)];render()},gedx:()=>{GED=null;render()},
 gfound:()=>{const h=S.hero,name=(($('#gname')||{}).value||'').trim(),motto=(($('#gmotto')||{}).value||'').trim();if(h.gold<GFOUND)return;if(name.length<3){toast('Le nom doit avoir au moins 3 lettres.');return}
  gDo(async()=>{const H=await gH();const r=await sbFetch('/rest/v1/guilds',{method:'POST',headers:{...H,Prefer:'return=representation'},body:JSON.stringify({name,motto:motto||null,bonus:GNEW.bonus,emblem:GED,chief_name:h.name.slice(0,40)})});const g=r[0];
   await sbFetch('/rest/v1/guild_members',{method:'POST',headers:{...H,Prefer:'return=minimal'},body:JSON.stringify({guild_id:g.id,name:h.name.slice(0,40),lvl:h.lvl,cls:h.cls})});h.gold-=GFOUND;hist(`Fonde la guilde ${name} (−${GFOUND} or)`);news(`${h.name} fonde la guilde ${name}.`);GNEW=null;GED=null;save()})},
 gjoin2:v=>{const h=S.hero;gDo(async()=>{const H=await gH();await sbFetch('/rest/v1/guild_members',{method:'POST',headers:{...H,Prefer:'return=minimal'},body:JSON.stringify({guild_id:v,name:h.name.slice(0,40),lvl:h.lvl,cls:h.cls})});const g=GS.list.find(x=>x.id===v);hist(`Rejoint la guilde ${g?g.name:''}`)})},
 gquit:()=>{if(!confirm2('Quitter la guilde ? Tu perds son bonus et ses talents.'))return;gDo(async()=>{const H=await gH();await sbFetch(`/rest/v1/guild_members?user_id=eq.${AU.uid}`,{method:'DELETE',headers:H})})},
 gdel:()=>{if(!confirm2('Dissoudre la guilde ? Tous les membres la perdent, ainsi que ses points et ses talents. Les 50 000 or ne sont pas rendus.'))return;gDo(async()=>{const H=await gH();await sbFetch(`/rest/v1/guilds?id=eq.${GS.mine.id}`,{method:'DELETE',headers:H})})},
 gkick:v=>{const m=GS.mem.find(x=>x.user_id===v);if(!m||!confirm2(`Renvoyer ${m.name} de la guilde ?`))return;gDo(async()=>{const H=await gH();await sbFetch(`/rest/v1/guild_members?user_id=eq.${v}`,{method:'DELETE',headers:H})})},
 ggoal:v=>gDo(async()=>{const H=await gH();await sbFetch(`/rest/v1/guilds?id=eq.${GS.mine.id}`,{method:'PATCH',headers:{...H,Prefer:'return=minimal'},body:JSON.stringify({goal:v})})}),
 gunl:v=>gDo(async()=>{const H=await gH();const ok=await sbFetch('/rest/v1/rpc/guild_unlock',{method:'POST',headers:H,body:JSON.stringify({p_tal:v})});if(ok){const t=gTalN(v);hist(`Talent de guilde débloqué : ${t[1]}`);news(`La guilde ${GS.mine.name} débloque « ${t[1]} ».`)}else toast('Impossible de débloquer ce talent.')}),
 gsave:()=>{const motto=(($('#gmotto')||{}).value||'').trim();gDo(async()=>{const H=await gH();await sbFetch(`/rest/v1/guilds?id=eq.${GS.mine.id}`,{method:'PATCH',headers:{...H,Prefer:'return=minimal'},body:JSON.stringify({emblem:GED,motto:motto||null})});GED=null})},
 arref:()=>{'''
rep(" arref:()=>{",ACT)

# points de guilde aux bons endroits
rep("win:()=>{pend=send();const d=clamp(left-Math.max(0,m.hp),0,WB.cap);","win:()=>{pend=send();const d=clamp(left-Math.max(0,m.hp),0,WB.cap);gPts('wb',d/10);")
rep("lose:()=>{pend=send();const d=clamp(left-Math.max(0,m.hp),0,WB.cap);","lose:()=>{pend=send();const d=clamp(left-Math.max(0,m.hp),0,WB.cap);gPts('wb',d/10);")
rep("win:()=>{r.bossDone=1;r.log.push(`Étage ${f} : ${esc(b.name)} est vaincu.`);","win:()=>{r.bossDone=1;gPts('abime',f%10===0?25:10);r.log.push(`Étage ${f} : ${esc(b.name)} est vaincu.`);")
rep("h.w=(h.w||0)+1;arSend(v,n.name,true);","h.w=(h.w||0)+1;arSend(v,n.name,true);gPts('arene',3);")
rep("h.gclosed=(h.gclosed||0)+1;","h.gclosed=(h.gclosed||0)+1;gPts('breche',10);")
rep("const x=h.sq[q.id];x.st='done';x.t=Date.now();","const x=h.sq[q.id];x.st='done';x.t=Date.now();gPts('quete',20);")
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-21 10h30'",s)
open(P,'w').write(s);print('ok')
