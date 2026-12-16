// Génère les entrées MON des nouveaux monstres à partir de la courbe des monstres existants
require('/home/claude/guildedragon/simulation/game.js');const G=globalThis.G;G.S={hero:null};
const names=Object.keys(G.MON);
function ref(L){const near=names.filter(n=>G.MON[n][0]<=L).sort((a,b)=>G.MON[b][0]-G.MON[a][0]).slice(0,3);const ms=near.map(n=>G.mkMon(n,L));const av=k=>ms.reduce((t,m)=>t+m[k],0)/ms.length;
 return{hp:av('hp'),ca:av('ca'),atk:av('atk'),dmg:ms.reduce((t,m)=>t+m.dmg[0]*(m.dmg[1]+1)/2+m.db,0)/ms.length}}
// [nom, niveau, hp×, ΔCA, Δatt, dés, dégâts×]
const N=[
['Chauve-souris géante',1,.8,1,0,[1,4],.8],['Mimique',2,1.2,0,1,[1,8],1.1],['Gobelin chaman',3,.7,-1,0,[1,6],.7],['Araignée géante',3,.9,0,0,[1,8],.9],
['Vase grise',4,1.2,-3,0,[1,6],.9],['Harpie',5,.85,0,0,[2,4],.9],['Cultiste du Dragon',5,.9,0,0,[1,8],1],['Hibours',6,1.15,0,0,[1,8],.6],
["Panthère d'éclipse",9,.85,1,0,[2,6],1],['Basilic',10,1,0,0,[2,6],.9],['Pouding noir',10,.95,-4,0,[2,6],.85],['Spectre',11,.8,0,0,[3,6],.95],
['Minotaure',13,1.1,-1,0,[2,12],1],['Salamandre',13,.95,0,0,[2,8],1],
['Ettin',16,1.15,-1,0,[2,8],.6],['Élémentaire de feu',16,.9,0,0,[2,6],1],['Méduse',17,.9,0,0,[2,6],.9],['Hydre',17,1.2,-1,0,[1,10],.55],
["Dévoreur d'esprit",18,.85,0,0,[2,8],.9],['Géant du givre',19,1.25,-1,0,[3,12],1],['Fourmi-soldat des brèches',19,.8,1,0,[2,8],.9],['Vampire',20,.95,0,0,[2,8],1],
['Golem de fer',21,1.15,1,-1,[3,8],1],['Banshie',22,.75,0,0,[3,6],.9],['Chimère',23,1,0,0,[2,6],.55],['Rakshasa',24,1,0,0,[2,6],1],
['Vrock',25,1.05,0,0,[2,10],.95],['Œil des profondeurs',26,.9,0,0,[3,8],.9],['Dragon rouge adulte',27,1.2,1,0,[2,10],1],['Ver pourpre',28,1.4,-2,0,[3,8],1],
['Liche ancienne',29,.9,1,0,[3,6],.95],["Horreur de l'Abîme",30,.85,0,0,[3,10],.9]];
const out=N.map(([n,L,hf,cd,ad,dice,df])=>{const r=ref(L),hp=Math.round(r.hp*hf),ca=Math.round(r.ca+cd),atk=Math.round(r.atk+ad),db=Math.max(0,Math.round(r.dmg*df-dice[0]*(dice[1]+1)/2)),xp=Math.min(9,1+Math.round(L/4));
 return `${JSON.stringify(n).replace(/^"|"$/g,"'").replace(/^'(.*')(.*)'$/,'"$1$2"')}:[${L},${hp},${ca},${atk},[${dice}],${db}]`});
console.log(out.join(','));
