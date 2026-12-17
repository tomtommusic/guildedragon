# Retire les faux joueurs ; l'arène utilise des gladiateurs présentés comme des PNJ
import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a);assert n==cnt,(n,a[:90]);s=s.replace(a,b)

# noms des anciens faux joueurs, gardés seulement pour nettoyer les vieilles sauvegardes
i=s.index("const SEED=[");j=s.index("];",i)+2
seed=s[i:j]
names=re.findall(r"\[(?:'([^']+)'|\"([^\"]+)\"),",seed)
names=[a or b for a,b in names]
first=sorted(set(n.split(' ')[0] for n in names))
s=s[:i]+"const OLDNPC="+repr(names).replace("'",'"')+";\nconst OLDNPC1=new Set("+repr(first).replace("'",'"')+");"+s[j:]

# chargement : plus de faux joueurs, nettoyage des anciennes sauvegardes
rep("function load(){try{S=JSON.parse(localStorage.getItem(KEY))}catch(e){S=null}if(!S||!S.npcs){S={hero:null,npcs:SEED.map(genNPC),news:[],tid:10,drift:Date.now()};seedForum()}S.act=S.act||[];for(const sd of SEED)if(!S.npcs.some(n=>n.name===sd[0]))S.npcs.push(genNPC(sd))}",
    """function load(){try{S=JSON.parse(localStorage.getItem(KEY))}catch(e){S=null}if(!S){S={hero:null,npcs:[],news:[],forum:[],tid:10,drift:Date.now()}}S.act=S.act||[];noFake()}
function noFake(){S.npcs=[];S.forum=(S.forum||[]).map(t=>({...t,posts:t.posts.filter(p=>p.who==='@h')})).filter(t=>t.posts.length);S.news=(S.news||[]).filter(n=>!OLDNPC.some(x=>n.t.includes(x)));if(S.hero&&S.hero.honor==null)S.hero.honor=0}""")
rep("function drift(){if(Date.now()-S.drift<90000)return;S.drift=Date.now();for(let i=0;i<3;i++){const n=pick(S.npcs);if(n.lvl<30&&R(3)===0){n.lvl++;if(n.lvl%4===0)asi(n);news(`${n.name} atteint le niveau ${n.lvl}.`)}n.honor+=R(3)}}",
    "function drift(){}")
# plus de réponses automatiques sur le forum
rep("draft='';save();render();setTimeout(()=>npcReply(th),1500+R(3000))","draft='';save();render()")
s=re.sub(r"setTimeout\(\(\)=>npcReply\(th\),[^)]*\)\)?;?","",s)
# message d'Aldric après une brèche légendaire
rep("const ch=S.forum.find(t=>t.id===1);ch.posts.push({who:'Aldric',t:`*Aldric grimpe sur une table.* Silence, tout le monde ! ${h.name} revient de ${dj.sealed?'une brèche scellée':dj.n}, et ${b.name} n'est plus ! À sa santé !`,ts:Date.now()})}","}")
# accueil
a=s.index("Héros inscrits : ${360+S.npcs.length} / 400.<br>")
rep("Héros inscrits : ${360+S.npcs.length} / 400.<br>","")
# classement : seulement les vrais joueurs (ici : toi)
rep("""V.classement=()=>{drift();const h=S.hero,all=[...S.npcs,h].sort((x,y)=>y.lvl-x.lvl||y.honor-x.honor);return `<h2>Classement des héros</h2><p class="dim">Héros inscrits : ${361+S.npcs.length} / 400 — voici les ${all.length} plus actifs cette semaine.</p>""",
    """V.classement=()=>{const h=S.hero,all=[h];return `<h2>Classement des héros</h2><p class="dim">Le classement réunira les vrais joueurs quand les comptes en ligne le permettront. Pour l'instant, il ne compte que ton héros.</p>""")
rep("<td>${n.honor}</td></tr>`).join('')}</tbody></table>`};","<td>${n.honor||0}</td></tr>`).join('')}</tbody></table>`};")
# classement de l'Abîme
rep("lb=[...S.npcs.map(n=>({name:n.name,b:n.ab||(n.ab=Math.max(1,Math.round(n.lvl*BAL.abPer*.9+R(5)-2)))})),{name:h.name,b:a.best,me:1}]","lb=[{name:h.name,b:a.best,me:1}]")
# guildes
rep("const g=GU[h.guild],mem=S.npcs.filter(n=>n.guild===h.guild);","const g=GU[h.guild],mem=[];")
rep("<br>Chef : ${esc(g.chef)} · ${S.npcs.filter(n=>n.guild===k).length} membres</div>","<br>Chef : ${esc(g.chef)}</div>")
# arène : gladiateurs
rep("""V.arene=()=>{
 drift();const h=S.hero,opp=S.npcs.filter(n=>Math.abs(n.lvl-h.lvl)<=3).sort((x,y)=>x.lvl-y.lvl);
 return `<h2>L'arène de Brumefosse</h2><p class="dim">Duels au tour par tour contre les autres aventuriers. Les guérisseurs de l'arène te remettent sur pied après chaque duel : on n'y perd que son honneur.</p><table class="stack"><thead><tr><th>Adversaire</th><th>Race et classe</th><th>Niveau</th><th>Honneur</th><th></th></tr></thead><tbody>${opp.length?opp.map(n=>`<tr><td><b>${esc(n.name)}</b></td><td>${RACES[n.race].n} ${CL[n.cls].n.toLowerCase()}</td><td>${rk(n.lvl)} ${n.lvl}</td><td>${n.honor}</td><td><button data-a="duel" data-v="${esc(n.name)}">Défier</button></td></tr>`).join(''):'<tr><td colspan="5" class="dim">Personne à ta portée pour le moment.</td></tr>'}</tbody></table>`;
};""",r"""const GLADN=['le Taureau','la Vipère','le Mur','l\'Éclair','la Lame grise','le Boucher','la Chouette','le Roc','la Mante','le Loup blanc','l\'Ombre rouge','le Colosse'];
function gladiators(){const h=S.hero;if(S.glad&&S.glad.lvl===h.lvl&&S.glad.list.length)return S.glad.list;const used=new Set(),races=Object.keys(RACES),cls=Object.keys(CL);
 const list=[-2,-1,0,1,2].map(dl=>{let t;do t=pick(GLADN);while(used.has(t));used.add(t);const lv=Math.max(1,Math.min(30,h.lvl+dl)),g=genNPC(['Gladiateur '+t,pick(races),pick(cls),lv,null]);g.glad=1;g.honor=0;return g});
 S.glad={lvl:h.lvl,list};return list}
V.arene=()=>{
 const h=S.hero,opp=gladiators();
 return `<h2>L'arène de Brumefosse</h2><p class="dim">Duels au tour par tour contre les gladiateurs de l'arène, des combattants de métier payés par la ville. Ils changent quand tu gagnes un niveau. Les guérisseurs de l'arène te remettent sur pied après chaque duel : on n'y perd que son honneur. Quand les comptes en ligne le permettront, tu pourras aussi y défier de vrais joueurs.</p><p class="small">Ton honneur : <b>${h.honor||0}</b> · ${h.w||0} victoire${(h.w||0)>1?'s':''}, ${h.l||0} défaite${(h.l||0)>1?'s':''}</p><table class="stack"><thead><tr><th>Gladiateur</th><th>Race et classe</th><th>Niveau</th><th></th></tr></thead><tbody>${opp.map(n=>`<tr><td><b>${esc(n.name)}</b> <span class="tag">PNJ</span></td><td>${RACES[n.race].n} ${CL[n.cls].n.toLowerCase()}</td><td>${rk(n.lvl)} ${n.lvl}</td><td><button data-a="duel" data-v="${esc(n.name)}">Défier</button></td></tr>`).join('')}</tbody></table>`;
};""")
rep("duel:v=>{const n=S.npcs.find(x=>x.name===v),o=combatant(n),h=S.hero;","duel:v=>{const n=gladiators().find(x=>x.name===v);if(!n)return;const o=combatant(n),h=S.hero;")
# fin de duel : la manche suivante garde le même gladiateur, pas de news sur un faux joueur
s=s.replace("news(`${h.name} a battu ${n.name} dans l'arène.`);","")
open(P,'w').write(s);print('ok',len(names))
