const {G,mkHero,classes,heroTurn}=require('./sim2.js');
function one(cls,lvl,gear,ti){G.S={hero:mkHero(cls,lvl),npcs:[],news:[],act:[],forum:[],gates:{list:[]}};const h=G.S.hero;
 if(gear)for(const sl of ['arme','armure','tete','amulette','anneau','anneau2','cape','pieds','mains','bouclier'])h.eq[sl]=G.makeItem(sl,lvl,gear,cls);
 h.hp=G.maxHP(h);h.mp=G.maxMP(h);G.view='x';
 const T=G.TITANS[ti],HPW=99999,b=G.wbMon(T,Math.min(31,h.lvl+1)),m=G.mkBoss({...b,boss:1,name:T.n,mk:T.base,hp:HPW,maxhp:HPW,atk:b.atk+Math.min(3,h.lvl>>1),db:b.db+Math.min(3,h.lvl>>1),ca:b.ca,sp:{n:'Onde',every:3,dmg:[Math.max(3,Math.floor(h.lvl/3)),8],dc:12+Math.floor(h.lvl/2)}});m.unq=1;
 G.startFight([m],{kind:'pve',titan:1,noFlee:1,maxTurns:G.WB.turns,back:'x',intro:'',win:()=>[],lose:()=>[]});
 let n=0;while(!G.C.over&&n++<300){heroTurn();if(G.check())break;G.enemyTurn();if(G.check())break}
 return Math.min(G.WB.cap,HPW-Math.max(0,m.hp))}
const N=+process.argv[2]||40;
for(const [lab,gear] of [['équipement moyen (magique)',1],['bon équipement (rare)',2],['très bon (épique)',3]]){
 console.log(lab);
 for(const l of [3,5,10,14,20,25,30]){let t=0,k=0,mn=1e9,mx=0;for(const c of classes)for(let ti=0;ti<4;ti++)for(let i=0;i<N;i++){const d=one(c,l,gear,ti);t+=d;k++;mn=Math.min(mn,d);mx=Math.max(mx,d)}
  console.log(`  niv ${l}: moy ${Math.round(t/k)} / assaut (min ${mn}, max ${mx}) → ${Math.round(t/k*21)} / semaine`)}}
