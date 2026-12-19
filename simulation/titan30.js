const {G,mkHero,classes,heroTurn}=require('./sim2.js');
const src=require('fs').readFileSync(__dirname+'/titan.js','utf8');const one=eval('('+src.match(/function one[\s\S]*?\n return[^\n]*\}/)[0]+')');
const N=+process.argv[2]||8,gear=+process.argv[3]||2,out=[];
for(const l of (process.env.LV||"1,2,3,4,5,6,8").split(",").map(Number)){let t=0,k=0,z=0;for(const c of classes)for(let ti=0;ti<4;ti++)for(let i=0;i<N;i++){const d=one(c,l,gear,ti);t+=d;k++;if(!d)z++}out.push([l,Math.round(t/k),Math.round(z/k*100)])}
console.log(JSON.stringify(out))
