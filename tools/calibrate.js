// Calibre les nouveaux monstres : même menace (PV perdus par le héros) que les anciens monstres du même niveau
const {G,mkHero,fight,classes}=require('/home/claude/guildedragon/simulation/sim2.js');
const OLD=['Rat géant','Gobelin','Loup','Kobold sournois','Squelette','Orque','Gnoll','Goule','Ogre','Ombre','Troll','Wiverne','Golem de pierre','Manticore','Liche mineure','Jeune dragon'];
const NEW=Object.keys(G.MON).filter(n=>!OLD.includes(n)&&n!=='Mimique');
const REP=+process.argv[2]||5;
function threat(n,L){let lost=0,T=0;for(const c of classes)for(let i=0;i<REP;i++){G.S={hero:mkHero(c,L),npcs:[],news:[],act:[],forum:[],gates:{list:[]}};G.S.hero.gold=500;const mx=G.maxHP(G.S.hero);fight(G.pack(n,L,2));lost+=(mx-Math.max(0,G.C.a.hp))/mx;T++}return lost/T}
const saved={};for(const n of OLD){saved[n]=G.MTR[n];delete G.MTR[n]}
const refC={};const ref=L=>{if(refC[L]!=null)return refC[L];const near=OLD.filter(n=>G.MON[n][0]<=L).sort((a,b)=>G.MON[b][0]-G.MON[a][0]).slice(0,3);return refC[L]=near.reduce((t,n)=>t+threat(n,L),0)/near.length};
for(const n of NEW){const L=G.MON[n][0];if(L<2)continue;ref(L)}
for(const n of OLD)if(saved[n])G.MTR[n]=saved[n];
const out={};
for(const n of NEW){const L=Math.max(2,G.MON[n][0]),r=ref(L);let t0;const h0=G.MON[n][1],d0=G.MON[n][4][0]*(G.MON[n][4][1]+1)/2+G.MON[n][5];
 for(let it=0;it<3;it++){const t=threat(n,L);if(it===0)t0=t;const f=Math.max(.6,Math.min(1.5,Math.pow(r/Math.max(t,.02),.7))),m=G.MON[n];if(Math.abs(f-1)<.05)break;
  const sf=Math.sqrt(f),cl=(v,b)=>Math.max(b*.75,Math.min(b*1.3,v));m[1]=Math.max(4,Math.round(cl(m[1]*sf,h0)));const avgD=m[4][0]*(m[4][1]+1)/2+m[5];const tgt=cl(avgD*sf,d0);m[5]=Math.max(0,Math.round(tgt-m[4][0]*(m[4][1]+1)/2));}
 const t1=threat(n,L);out[n]=G.MON[n];console.error(n.padEnd(28),'réf',Math.round(r*100),'avant',Math.round(t0*100),'après',Math.round(t1*100),JSON.stringify(G.MON[n]))}
console.log(JSON.stringify(out));
