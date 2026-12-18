const {G,mkHero,classes,heroTurn}=require('./sim2.js');
function one(cls,lvl,good){G.S={hero:mkHero(cls,lvl),npcs:[],news:[],act:[],forum:[],gates:{list:[]}};const h=G.S.hero;
 if(good)for(const sl of ['arme','armure','tete','amulette','anneau','anneau2','cape','pieds','mains','bouclier'])h.eq[sl]=G.makeItem(sl,lvl,3+(Math.random()<.3?1:0),cls);
 h.hp=G.maxHP(h);h.mp=G.maxMP(h);h.gold=3000;h.grim={dead:1,st:'contrat',amb:4,clones:0};G.view='x';G.grimAmbush('hunt');
 let n=0;while(!G.C.over&&n++<300){heroTurn();if(G.check())break;G.enemyTurn()}return G.C.a.hp>0?1:0}
const N=+process.argv[2]||30;const cfg=process.env.SERR?JSON.parse(process.env.SERR):null;if(cfg)Object.assign(G.SERR,cfg);
for(const good of [0,1])console.log(good?'équipement épique/légendaire':'équipement ordinaire',[12,16,20,25].map(l=>{let w=0,k=0;for(const c of classes)for(let i=0;i<N;i++){w+=one(c,l,good);k++}return `niv ${l}: ${Math.round(w/k*100)}%`}).join(' | '))
