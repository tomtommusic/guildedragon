const {G,mkHero,classes}=require('./sim2.js');const {R}=G;
function heroTurnWrap(){return require('./sim2.js')}
function one(cls,lvl,turns,hpX){G.S={hero:mkHero(cls,lvl),npcs:[],news:[],act:[],forum:[],gates:{list:[]}};const h=G.S.hero;h.gold=2000;
 const m=G.elite(G.mkMon('Mimique',lvl+3));m.name=m.base='Grimbald';m.hp=m.maxhp=Math.round(m.maxhp*hpX);m.loot=1;m.tr=['charge','acide','vol'];
 let out=null;G.startFight([m],{kind:'pve',noFlee:1,maxTurns:turns,tmsg:'x',win:()=>{out='win';return[]},esc:()=>{out='esc';return[]},lose:()=>{out='mort';return[]}});
 const sim=require('./sim2.js');let n=0;while(!G.C.over&&n++<300){sim.heroTurn?sim.heroTurn():null;if(G.check())break;G.enemyTurn()}
 return [out,G.C.turn,2000-h.gold]}
module.exports={one};
