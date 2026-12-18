const {one}=require('./grim.js');const {classes}=require('./sim2.js');
const N=+process.argv[2]||60;
for(const [turns,hpX] of (process.env.CF?JSON.parse(process.env.CF):[[13,2.5],[12,2.3],[14,2.5]])){
 const rows=[];
 for(const lvl of [6,10,14,20]){let w=0,e=0,dd=0,tt=0,g=0,k=0;for(const c of classes)for(let i=0;i<N;i++){const [o,t,gl]=one(c,lvl,turns,hpX);k++;if(o==='win'){w++;tt+=t}else if(o==='esc')e++;else dd++;g+=gl}
  rows.push(`niv ${lvl}: gagne ${Math.round(w/k*100)}% (en ${w?(tt/w).toFixed(1):'-'} t) · fuit ${Math.round(e/k*100)}% · mort ${Math.round(dd/k*100)}% · or volé ${Math.round(g/k)}`)}
 console.log(`${turns} tours, PV ×${hpX}\n  `+rows.join('\n  '))}
