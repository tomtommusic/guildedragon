const {G,mkHero,classes,heroTurn}=require(process.env.SIMDIR?process.env.SIMDIR+'/sim2.js':'./sim2.js');
const groups={ver2:['Ver pourpre','Ver pourpre'],vvv:['Vrock','Vrock','Ver pourpre'],devor:["Dévoreur d'esprit","Dévoreur d'esprit"]};
function one(cls,lvl,g){G.S={hero:mkHero(cls,lvl),npcs:[],news:[],act:[],forum:[],gates:{list:[]}};const h=G.S.hero;
 for(const sl of ['arme','armure','tete','amulette','anneau','anneau2','cape','pieds','mains','bouclier'])h.eq[sl]=G.makeItem(sl,lvl,3,cls);
 h.hp=G.maxHP(h);h.mp=G.maxMP(h);G.view='x';let won=null;
 G.startFight(groups[g].map(n=>G.mkMon(n,lvl+3)),{kind:'pve',noFlee:1,win:()=>{won=1;return[]},lose:()=>{won=0;return[]}});
 let n=0,sw=0,par=0;while(!G.C.over&&n++<300){if(G.C.a.bf.sw)sw++;if(G.C.a.bf.par>0)par++;heroTurn();if(G.check())break;G.enemyTurn()}return [won?1:0,G.C.turn,sw,par]}
const N=+process.argv[2]||20;
for(const g in groups){let w=0,t=0,k=0,sw=0,par=0;for(const c of classes)for(let i=0;i<N;i++){const r=one(c,23,g);w+=r[0];t+=r[1];sw+=r[2];par+=r[3];k++}
 console.log(g.padEnd(6),'victoires',Math.round(w/k*100)+'%','tours',(t/k).toFixed(1),'tours englouti',(sw/k).toFixed(1),'tours paralysé',(par/k).toFixed(1))}
