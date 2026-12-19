require('./game.js');const G=globalThis.G;if(process.env.BAL)Object.assign(G.BAL,JSON.parse(process.env.BAL));const {R,d,clamp,mod}=G;
function mkHero(cls,lvl){
 const h=G.newHero('Sim','humain',cls,{g:0,c:0},Array.from({length:6},()=>{const r=[d(1,6),d(1,6),d(1,6),d(1,6)].sort((a,b)=>a-b);return r[1]+r[2]+r[3]}));
 h.lvl=lvl;const main=G.CL[cls].main;h.stats[main]=Math.min(25,h.stats[main]+2*Math.floor(lvl/4));
 const rr=()=>lvl<5?1:lvl<10?1+R(2):1+R(3),n=Math.min(10,3+Math.floor(lvl/2));
 for(const sl of ['arme','armure','bouclier','tete','pieds','amulette','anneau','mains','cape','anneau2'].slice(0,n))h.eq[sl]=G.makeItem(sl,lvl,rr(),cls);
 h.pots={min:3,std:lvl>=5?2:0,sup:lvl>=12?1:0};allocTal(h,process.env.TAL);h.chg={};h.hp=G.maxHP(h);h.mp=G.maxMP(h);return h;
}
function allocTal(h,mode){h.tal={};if(G.SKT[h.cls]){G.skAuto(h);h.hp=G.maxHP(h);h.mp=G.maxMP(h);return}const T=G.TREES[h.cls];if(!T||mode==='none')return;let pts=h.lvl-1;const order=[0,1,2].sort(()=>Math.random()-.5);
 for(const b of order){for(let t=0;t<5&&pts>0;t++){const mx=t<4?3:1;while(pts>0&&(h.tal[b+''+t]||0)<mx){h.tal[b+''+t]=(h.tal[b+''+t]||0)+1;pts--}}}h.hp=G.maxHP(h);h.mp=G.maxMP(h)}
function useAb(a,ab,t){const C=G.C,h=G.S.hero;if(ab.sig){h.chg=h.chg||{};h.chg[ab.n]=(h.chg[ab.n]||0)+1}a.mp-=G.abCost(a,ab);const fresh=ab.once&&!a.bf[ab.once];a._hb=a.fx&&a.fx.tal?a.fx.tal.hb:0;if(ab.aoe)for(const f of G.alive())ab.f(a,f,C);else ab.f(a,t,C);a._hb=0;if(ab.once)a.bf[ab.once]=1;
 const bf=a.fx&&a.fx.tal&&a.fx.tal.abf[ab.n];if(bf&&(fresh||!ab.once)){if(bf.atk)a.bf.atk=(a.bf.atk||0)+bf.atk;if(bf.ca)a.bf.ca=(a.bf.ca||0)+bf.ca;if(bf.db)a.db+=bf.db}}
function heroTurn(){
 const C=G.C,a=C.a,h=G.S.hero;
 if(a.bf.sw&&a.bf.sw.hp>0){G.swAct(a,process.env.SW||(G.mod(a.st.for||10)>=3?'out':'atk'));return}
 if(a.bf.par>0&&!G.parAct(a))return;
 const ok=x=>x.l<=a.lvl&&G.abCost(a,x)<=a.mp&&!(x.once&&a.bf[x.once])&&!(x.sig&&!G.chgLeft(h,x));
 const abs=a.abs.filter(ok),boss=G.alive().some(f=>f.boss),n=G.alive().length;
 if(a.hp<a.maxhp*.35){const hs=abs.filter(x=>x.h);if(hs.length){useAb(a,hs[0],C.b);return}for(const k of ['sup','std','min'])if(h.pots[k]>0){h.pots[k]--;G.heal(a,G.potRoll(k));return}}
 const ch=G.alive().find(f=>f.charge);
 if(ch){const st=abs.find(x=>['Frappe étourdissante','Verbe de pouvoir','Arrêt du temps','Piège à mâchoires'].includes(x.n));if(st){useAb(a,st,ch);return}G.doDefend(a);return}
 const buff=abs.find(x=>x.once&&(n>1||boss));if(buff&&(boss||R(2))){useAb(a,buff,C.b);return}
 const of=abs.filter(x=>!x.h&&!x.once);
 const sig=of.filter(x=>x.sig),aoeS=sig.filter(x=>x.aoe);
 if(aoeS.length&&(n>=2||boss)){useAb(a,aoeS[0],C.b);return}
 if(sig.length&&boss){useAb(a,sig[R(sig.length)],C.b);return}
 const en=of.filter(x=>!x.sig&&x.c>0&&!(x.aoe&&n<2)&&!x.deb);if(en.length&&R(10)<6){useAb(a,en[R(en.length)],C.b);return}
 const can=of.find(x=>x.c===0&&!x.sig);if(can){useAb(a,can,C.b);return}
 G.swing(a,C.b,C);
}
function fight(foes,setup){let won=null;G.startFight(foes,{kind:'pve',noFlee:1,setup,win:()=>{won=true;return[]},lose:()=>{won=false;return[]}});
 let n=0;while(!G.C.over&&n++<300){heroTurn();if(G.check())break;G.enemyTurn()}return won===true}
function ooc(){const h=G.S.hero,mx=G.maxHP(h);while(h.hp<mx*.4){let k=['min','std','sup'].find(k=>h.pots[k]>0);if(!k)break;h.pots[k]--;h.hp=Math.min(mx,h.hp+G.potRoll(k))}}
function run(dj){
 const h=G.S.hero,L=clamp(h.lvl,dj.min,dj.max),r={id:dj.id,room:0,log:[]};G.S.run=r;
 const nR=G.djRooms(dj);
 for(let room=1;room<=nR;room++){
  if(room>1)G.roomRegen();ooc();
  if(!r.camp&&h.hp<G.maxHP(h)*.5)G.campDo(r,'rest');
  if(R(100)>=G.BAL.curio){const cd=dj.p.filter(n=>G.MON[n][0]<=L+1);if(!fight(G.enc(cd.length?cd:dj.p,L,G.packSize()),G.gateSetup(r,0)))return 0}
  else{const id=G.pickCurio(),c=G.CURIOS.find(x=>x.id===id);let k=-1;c.ch.forEach(([l,st,dc],i)=>{if(!st||mod(G.eff(h)[st])+10.5>=dc)k=i});const res=G.curioDo(r,id,k);if(res&&res.ambush&&!fight(res.ambush,G.gateSetup(r,0)))return 0}
 }
 G.roomRegen();ooc();
 if(!r.camp){G.campDo(r,h.hp<G.maxHP(h)*.6?'rest':'sharp')}
 return fight(G.bossFoes(dj,r,L),G.gateSetup(r,1))?1:0;
}
function gate(rank,lvl,cls,sealed){G.S={hero:mkHero(cls,lvl),npcs:[],news:[],act:[],forum:[]};G.genGates();const g=G.S.gates.list.find(x=>x.rank===rank);g.sealed=!!sealed;g.sb=R(3);G.S.hero=mkHero(cls,lvl);return g}
const classes=Object.keys(G.CL);
function rate(rank,lvl,N,sealed,detail){let w=0;const per={};for(const c of classes){let k=0;for(let i=0;i<N;i++){const g=gate(rank,lvl,c,sealed);k+=run(g)}per[c]=Math.round(k/N*100);w+=k}return detail?{avg:Math.round(w/(N*classes.length)*100),per}:Math.round(w/(N*classes.length)*100)}
function legRate(id,lvl,N){let w=0;for(const c of classes)for(let i=0;i<N;i++){G.S={hero:mkHero(c,lvl),npcs:[],news:[],act:[],forum:[],gates:{list:[]}};w+=run(G.DJ.find(x=>x.id===id))}return Math.round(w/(N*classes.length)*100)}
module.exports={G,rate,legRate,classes,mkHero,fight,run,gate,heroTurn};
if(require.main===module){
 const N=+process.argv[2]||40;
 const T=[['E',[1,3,4,5]],['D',[5,7,9]],['C',[10,12,14]],['B',[15,17,19]],['A',[20,22,24]],['S',[25,27,30]]];
 for(const [rk,lv] of T)console.log('Brèche',rk,lv.map(l=>`niv ${l}: ${rate(rk,l,N)}%`).join(' | '));
 console.log('Scellée E',[4,5].map(l=>`niv ${l}: ${rate('E',l,N,1)}%`).join(' | '),'· Scellée C',[13,14].map(l=>`niv ${l}: ${rate('C',l,N,1)}%`).join(' | '),'· Scellée A',[23,24].map(l=>`niv ${l}: ${rate('A',l,N,1)}%`).join(' | '));
 for(const [id,lv] of [['brume',[2,3,4]],['ysmael',[6,8,10]],['sombre',[12,15,18]]])console.log('Légendaire',id,lv.map(l=>`niv ${l}: ${legRate(id,l,N)}%`).join(' | '));
 const e=rate('E',4,N*2,0,1);console.log('Classes E niv4',e.avg,JSON.stringify(e.per));
 const c=rate('C',12,N*2,0,1);console.log('Classes C niv12',c.avg,JSON.stringify(c.per));
}
