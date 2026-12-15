const {G,classes,mkHero,fight,gate}=require('./sim2.js');const {R,clamp,mod}=G;
const set=JSON.parse(process.argv[2]||'{}');Object.assign(G.BAL,set);
for(const [rk,lvl] of [['E',4],['D',8],['C',13],['B',18],['A',23],['S',28]]){
 let rooms=0,boss=0,win=0,bo=0,hpAtBoss=0,nb=0;const N=240;
 for(let i=0;i<N;i++){const c=classes[i%12];const g=gate(rk,lvl,c,0);const h=G.S.hero,L=clamp(h.lvl,g.min,g.max),r={id:g.id,room:0,log:[]};G.S.run=r;let dead=false;
  const nR=G.djRooms(g);
  for(let room=1;room<=nR&&!dead;room++){if(room>1)G.roomRegen();
   const mx=G.maxHP(h);while(h.hp<mx*.4){let k=['min','std','sup'].find(k=>h.pots[k]>0);if(!k)break;h.pots[k]--;h.hp=Math.min(mx,h.hp+G.potRoll(k))}
   if(!r.camp&&h.hp<mx*.5)G.campDo(r,'rest');
   if(R(100)<55){const cd=g.p.filter(n=>G.MON[n][0]<=L+1);if(!fight(G.pack(cd.length?cd[R(cd.length)]:g.p[R(g.p.length)],L,G.packSize()),G.gateSetup(r,0))){dead=true;rooms++}}
   else{const id=G.pickCurio(),cc=G.CURIOS.find(x=>x.id===id);let k=-1;cc.ch.forEach(([l,st,dc],j)=>{if(!st||mod(G.eff(h)[st])+10.5>=dc)k=j});G.curioDo(r,id,k)}}
  if(dead)continue;G.roomRegen();if(!r.camp)G.campDo(r,h.hp<G.maxHP(h)*.6?'rest':'sharp');hpAtBoss+=h.hp/G.maxHP(h);nb++;
  if(fight(G.bossFoes(g,r,L),G.gateSetup(r,1)))win++;else boss++;
  G.S.hero=mkHero(c,lvl);const r2={id:g.id,room:0,log:[]};bo+=fight(G.bossFoes(g,r2,L),G.gateSetup(r2,1))?1:0;}
 const g=gate(rk,lvl,'guerrier',0),b=G.djBoss(g);
 console.log(rk,lvl,'salles',djr(g),'mort salles',Math.round(rooms/N*100)+'%','mort gardien',Math.round(boss/N*100)+'%','victoire',Math.round(win/N*100)+'%','| PV à l\'arrivée',Math.round(hpAtBoss/nb*100)+'%','| gardien seul à PV pleins',Math.round(bo/N*100)+'%','| gardien',b.name.split(',')[0],b.hp,'ca',b.ca,'atk',b.atk,b.dmg.join('d')+'+'+b.db,'sp',b.sp.dmg.join('d'))}
function djr(g){return G.djRooms(g)}
