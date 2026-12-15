const {G,classes,mkHero,fight}=require('./sim2.js');const {R}=G;
const set=JSON.parse(process.argv[2]||'{}');Object.assign(G.BAL,set);
const lv=[[3,['Orque','Squelette']],[7,['Ombre','Ogre']],[12,['Golem de pierre','Manticore','Troll']],[17,['Jeune dragon','Liche mineure','Manticore']],[24,['Jeune dragon','Liche mineure']],[30,['Jeune dragon']]];
for(const [lvl,mons] of lv){let w=0,lost=0,n=0;const per={};
 for(const c of classes){let cw=0;for(let i=0;i<30;i++){G.S={hero:mkHero(c,lvl),npcs:[],news:[],act:[],forum:[]};const h=G.S.hero,mx=G.maxHP(h);const ok=fight([G.mkMon(mons[R(mons.length)],lvl)]);cw+=ok;if(ok){lost+=(mx-h.hp)/mx;n++}}per[c.slice(0,4)]=Math.round(cw/.3);w+=cw}
 console.log('niv',lvl,'gagne',Math.round(w/(30*12)*100)+'%','PV perdus',Math.round(lost/n*100)+'%',Object.entries(per).map(([k,v])=>k+':'+v).join(' '))}
