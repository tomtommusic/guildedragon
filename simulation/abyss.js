const {G,classes,mkHero,fight}=require('./sim2.js');const {R,mod}=G;
Object.assign(G.BAL,JSON.parse(process.argv[2]||'{}'));
function ooc(){const h=G.S.hero,mx=G.maxHP(h);while(h.hp<mx*.4){let k=['min','std','sup'].find(k=>h.pots[k]>0);if(!k)break;h.pots[k]--;h.hp=Math.min(mx,h.hp+G.potRoll(k))}}
function dive(cls,lvl,start=1){
 G.S={hero:mkHero(cls,lvl),npcs:[],news:[],act:[],forum:[]};const h=G.S.hero;h.abyss={best:0,cp:0};
 const r={id:'abyss',f:start,room:0,log:[]};G.S.run=r;
 for(;r.f<200;){
  const dj=G.abyssDJ(r.f),L=dj.min;
  for(let room=1;room<=2;room++){r.room=room;if(room>1)G.roomRegen();ooc();if(!r.camp&&h.hp<G.maxHP(h)*.5)G.campDo(r,'rest');
   if(R(100)<G.BAL.abFight){const cd=dj.p.filter(n=>G.MON[n][0]<=L+1);if(!fight(G.abMod(G.pack(cd.length?cd[R(cd.length)]:dj.p[R(dj.p.length)],L,G.abPackSize())),G.gateSetup(r,0)))return r.f}
   else{const id=G.pickCurio(),c=G.CURIOS.find(x=>x.id===id);let k=-1;c.ch.forEach(([l,st,dc],i)=>{if(!st||mod(G.eff(h)[st])+10.5>=dc)k=i});G.curioDo(r,id,k)}}
  if(r.f%5===0){G.roomRegen();ooc();if(!r.camp)G.campDo(r,h.hp<G.maxHP(h)*.6?'rest':'sharp');if(!fight(G.abMod(G.bossFoes(dj,r,L)),G.gateSetup(r,1)))return r.f}
  r.f++;G.roomRegen();if(r.f%5===1){r.camp=0;r.sharp=0;r.study=0}
 }return r.f}
const N=+process.argv[3]||8;
for(const lvl of [1,3,5,10,15,20,25,30]){const res=[];const per={};for(const c of classes){let t=0;for(let i=0;i<N;i++){const f=dive(c,lvl);res.push(f);t+=f}per[c.slice(0,4)]=Math.round(t/N)}res.sort((a,b)=>a-b);
 console.log('niv',lvl,'étage atteint — médiane',res[res.length>>1],'| 10 % meilleurs ≥',res[Math.floor(res.length*.9)],'|',Object.entries(per).map(([k,v])=>k+':'+v).join(' '))}
if(process.argv[4]==='dist'){for(const lvl of [6,8]){const c={};for(const cl of classes)for(let i=0;i<20;i++){const f=dive(cl,lvl);c[f]=(c[f]||0)+1}console.log('niv',lvl,'étage de mort :',JSON.stringify(c))}}
