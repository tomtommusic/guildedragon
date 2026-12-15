/* ===== compétences façon Diablo 2 (mage pour l'instant) =====
   - 1 point par niveau (dès le niveau 1)
   - une compétence s'ouvre au niveau requis, si ses prérequis ont au moins 1 point
   - 10 rangs max ; rang max actuel = niveau du héros − niveau requis + 1
   - synergies : un point dans une compétence renforce une autre */
const SK_MAX=10,SK_ROWS=[1,6,12,18,24,30];
const skR=(h,id)=>(h.sk||{})[id]||0;
const SKT={
 mage:{tabs:[
  {n:'Feu',d:'Brûler tout ce qui bouge.',c:'#7a1f12',ic:'flame'},
  {n:'Arcanes',d:"L'énergie pure et le temps.",c:'#1f3466',ic:'arcane'},
  {n:'Abjuration',d:'Survivre au prochain coup.',c:'#1f4a2e',ic:'ward'}],
 sk:{
  trait:{n:'Trait de feu',tab:0,row:0,col:0,lvl:1,ic:'bolt',act:{c:0,dt:'feu'},d:'Sort mineur, gratuit : un trait de feu sur un ennemi, sauvegarde pour moitié.',v:r=>`${1+Math.floor(r/2)}d8 + INT`},
  rayon:{n:'Rayon ardent',tab:0,row:1,col:0,lvl:6,req:['trait'],ic:'ray',act:{c:3,dt:'feu'},d:'Un rayon de feu blanc sur un ennemi, sauvegarde pour moitié.',v:r=>`${2+r}d6 + INT`,syn:[['trait',5]]},
  boule:{n:'Boule de feu',tab:0,row:2,col:1,lvl:12,req:['rayon'],ic:'ball',act:{c:4,sig:1,aoe:1,dt:'feu'},d:'Explose sur tous les ennemis, sauvegarde pour moitié. Capacité signature.',v:r=>`${5+r}d6 · tous`,syn:[['rayon',6],['meteore',4]]},
  meteore:{n:'Météore',tab:0,row:4,col:1,lvl:24,req:['boule'],ic:'meteor',act:{c:5,sig:1,aoe:1,dt:'feu'},d:"Un météore s'écrase sur tous les ennemis, sauvegarde pour moitié. Capacité signature.",v:r=>`${6+2*r}d8 · tous`,syn:[['boule',5]]},
  mfeu:{n:'Maîtrise du feu',tab:0,row:5,col:2,lvl:30,ic:'crown',pas:1,d:'Tous tes sorts de feu font plus de dégâts.',v:r=>`+${10+5*r} % dégâts de feu`},
  proj:{n:'Projectiles magiques',tab:1,row:0,col:1,lvl:1,ic:'missile',act:{c:0},d:'Sort mineur, gratuit : des projectiles qui touchent toujours, 1d4+1 chacun.',v:r=>`${Math.min(7,2+Math.floor(r/2))} projectiles`},
  esprit:{n:'Esprit vif',tab:1,row:1,col:0,lvl:6,ic:'mind',pas:1,d:"Plus d'énergie, et de l'énergie qui revient en combat.",v:r=>`+${3*r} énergie max${r>=10?' · +2':r>=5?' · +1':''}${r>=5?' énergie par tour':''}`},
  rarc:{n:'Rayon arcanique',tab:1,row:2,col:1,lvl:12,req:['proj'],ic:'arcray',act:{c:3,dt:'arcane'},d:'Un rayon d\'énergie pure sur un ennemi. Aucune sauvegarde possible.',v:r=>`${2+r}d8`,syn:[['proj',5]]},
  temps:{n:'Arrêt du temps',tab:1,row:3,col:2,lvl:18,req:['rarc'],ic:'clock',act:{c:4,sig:1,aoe:1},d:'Chaque ennemi qui rate sa sauvegarde perd son prochain tour. Capacité signature.',v:r=>`DD des sorts +${Math.floor(r/2)}`},
  march:{n:'Maîtrise des arcanes',tab:1,row:5,col:1,lvl:30,ic:'eye',pas:1,d:'Tes sorts sont plus difficiles à esquiver.',v:r=>`DD des sorts +${Math.ceil(r/3)}`},
  armure:{n:'Armure du mage',tab:2,row:0,col:0,lvl:1,ic:'armor',act:{c:2,once:'arm'},d:'Un voile de force pour tout le combat.',v:r=>`+${2+Math.floor(r/3)} CA`},
  garde:{n:'Garde arcanique',tab:2,row:1,col:1,lvl:6,req:['armure'],ic:'bubble',pas:1,d:'Une barrière permanente amortit chaque coup.',v:r=>`dégâts reçus −${Math.floor((r+2)/3)}`},
  contre:{n:'Contresort',tab:2,row:2,col:2,lvl:12,ic:'counter',pas:1,d:'Tu résistes mieux aux attaques spéciales.',v:r=>`sauvegardes +${Math.ceil(r/2)}`},
  nova:{n:'Nova de givre',tab:2,row:3,col:0,lvl:18,req:['armure'],ic:'frost',act:{c:4,aoe:1,dt:'froid'},d:"Une onde de glace frappe tous les ennemis (sauvegarde pour moitié) et les ralentit : −1 à l'attaque.",v:r=>`${1+r}d6 · tous`,syn:[['armure',5]]},
  egide:{n:"Barrière d'Égide",tab:2,row:5,col:1,lvl:30,req:['garde'],ic:'sun',pas:1,d:"Pouvoir Égide (attaques spéciales −25 %) et régénération.",v:r=>`Égide · +${Math.floor((r+1)/2)} PV par tour`}}}};
const hasSK=h=>!!(h&&SKT[h.cls]&&!h.npc);
const skSpent=h=>Object.values(h.sk||{}).reduce((a,b)=>a+b,0);
const skPts=h=>Math.max(0,h.lvl-skSpent(h));
const skCap=(h,s)=>Math.min(SK_MAX,h.lvl-s.lvl+1);
const skCan=(h,id)=>{const s=SKT[h.cls].sk[id];return skPts(h)>0&&h.lvl>=s.lvl&&(s.req||[]).every(q=>skR(h,q)>0)&&skR(h,id)<skCap(h,s)};
const skSyn=(h,s)=>(s.syn||[]).reduce((t,[q,p])=>t+p*skR(h,q),0);
/* multiplicateur total d'un sort (synergies + maîtrise du feu) */
const skMul=(h,s)=>1+skSyn(h,s)/100+(s.act&&s.act.dt==='feu'&&skR(h,'mfeu')?(10+5*skR(h,'mfeu'))/100:0);
/* les passifs, au format de talFx */
function skFx(h){const o={st:{},abd:{},abx:{},chg:{},cost:{},abf:{},pow:{},ab:[],dc:0,hb:0,pvl:0};if(!hasSK(h))return o;const r=id=>skR(h,id);
 if(r('esprit')){o.mp=3*r('esprit');o.mpr=r('esprit')>=10?2:r('esprit')>=5?1:0}
 if(r('garde'))o.dr=Math.floor((r('garde')+2)/3);
 if(r('contre'))o.save=Math.ceil(r('contre')/2);
 if(r('march'))o.dc=Math.ceil(r('march')/3);
 if(r('egide')){o.pow.egide=1;o.regen=Math.floor((r('egide')+1)/2)}
 return o}
/* capacités actives apprises, prêtes pour le combat */
function skAbs(h){const T=SKT[h.cls],out=[];for(const[id,s]of Object.entries(T.sk)){const r=skR(h,id);if(!r||!s.act)continue;const m=skMul(h,s),a=s.act,pct=Math.round((m-1)*100);
 const ab={n:s.n,l:0,sk:id,rank:r,c:a.c,sig:a.sig,aoe:a.aoe,once:a.once,d:`${s.d} Rang ${r} : ${s.v(r)}${pct?` (+${pct} %)`:''}.`,sh:()=>`${s.v(r)}${pct?` · +${pct} %`:''}`};
 if(id==='trait')ab.f=(u,t,c)=>spell(u,t,c,'Trait de feu',[1+Math.floor(r/2),8],mod(u.st.int),1,m);
 if(id==='rayon')ab.f=(u,t,c)=>spell(u,t,c,'Rayon ardent',[2+r,6],mod(u.st.int),1,m);
 if(id==='boule')ab.f=(u,t,c)=>spell(u,t,c,'Boule de feu',[5+r,6],0,1,m);
 if(id==='meteore')ab.f=(u,t,c)=>spell(u,t,c,'Météore',[6+2*r,8],0,1,m);
 if(id==='rarc')ab.f=(u,t,c)=>spell(u,t,c,'Rayon arcanique',[2+r,8],0,0,m);
 if(id==='nova')ab.f=(u,t,c)=>{spell(u,t,c,'Nova de givre',[1+r,6],0,1,m);if(t.hp>0&&!t.bf.nova){t.bf.nova=1;t.bf.atk=(t.bf.atk||0)-1}};
 if(id==='proj')ab.f=(u,t,c)=>{const k=Math.min(7,2+Math.floor(r/2));let x=u.bf.aig?2:0;for(let i=0;i<k;i++)x+=d(1,4)+1;t.hp=Math.max(0,t.hp-x);c.log(`<b>Projectiles magiques</b> — ${N(u)} tend la main : ${k} traits de lumière bleue filent droit sur ${N(t)}, impossibles à esquiver. ${dg(x)}.`,'hit');killed(t,c)};
 if(id==='temps')ab.f=(u,t,c)=>{const dc=u.dc+Math.floor(r/2),sv=1+R(20)+Math.floor(t.lvl/2);if(sv<dc){t.bf.stun=1;if(t.charge)t.charge=0;c.log(`<b>Arrêt du temps</b> — Le temps se fige autour ${de(t)} <span class="dim small">(sauvegarde ${sv} contre DD ${dc})</span> : il perdra son prochain tour.`,'sys')}else c.log(`<b>Arrêt du temps</b> — ${N(t)} s'arrache à l'emprise du temps <span class="dim small">(sauvegarde ${sv} contre DD ${dc})</span>.`,'miss')};
 if(id==='armure'){const ca=2+Math.floor(r/3);ab.f=(u,t,c)=>{if(!u.bf.arm){u.bf.arm=1;u.bf.ca=(u.bf.ca||0)+ca}c.log(`<b>Armure du mage</b> — Un voile de force translucide se tisse autour de ${N(u)} : +${ca} CA pour le combat.`,'heal')}}
 out.push(ab)}
 return out}
/* répartition automatique (simulation) */
function skAuto(h,tabs){h.sk={};const T=SKT[h.cls];tabs=tabs||[0,1,2].sort(()=>Math.random()-.5).slice(0,2);let guard=200;
 while(skPts(h)>0&&guard--){const ids=Object.keys(T.sk).filter(id=>skCan(h,id)).sort((a,b)=>(tabs.indexOf(T.sk[a].tab)<0)-(tabs.indexOf(T.sk[b].tab)<0)||T.sk[b].lvl-T.sk[a].lvl);if(!ids.length)break;const id=ids[0];h.sk[id]=skR(h,id)+1}}
