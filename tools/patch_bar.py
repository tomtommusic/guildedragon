P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
BAR=r'''/* --- barrières de l'Abîme : épreuves fixes aux étages 13, 23, 33… ; 2 réussites sur 3, sinon retour à la surface --- */
const BARS=[
 {n:'Le Pont des Murmures',t:"Un pont d'os et de cordes enjambe un gouffre sans fond. Au milieu, des voix chuchotent ton nom. Il n'y a pas d'autre chemin.",tr:[
  ["Le pont oscille au-dessus du vide à chaque pas.",[["Garder l'équilibre",'dex'],["Avancer en serrant les cordes",'for'],['Repérer les planches les plus solides','int']]],
  ["Les murmures te supplient de sauter. Ils connaissent tes peurs.",[['Les ignorer','sag'],['Leur répondre avec aplomb','cha'],['Serrer les dents et endurer','con']]],
  ["Une planche cède sous tes pieds.",[['Bondir vers la suivante','dex'],['Te rattraper à la force des bras','for'],['Garder ton calme et chercher une prise','sag']]]]},
 {n:'La Salle du Jugement',t:"Trois juges de pierre, hauts comme des tours, siègent devant une herse. Leurs yeux s'allument quand tu entres. « Prouve que tu mérites de descendre. »",tr:[
  ["Le premier juge désigne la herse : « Lève-la. »",[['La soulever','for'],["Faire levier avec ton arme",'int'],["Tenir jusqu'à ce que le mécanisme cède",'con']]],
  ["Le deuxième juge t'interroge sur les rois oubliés de Brumefosse.",[['Réciter ce que tu sais','int'],['Le convaincre que tu es digne','cha'],['Lire la vérité dans ses yeux de pierre','sag']]],
  ["Le troisième juge lève la main. Une flèche de lumière file vers ton cœur.",[['Esquiver','dex'],['Encaisser','con'],["La dévier d'un mot de pouvoir",'cha']]]]},
 {n:'Le Labyrinthe de Brume',t:"Une brume épaisse remplit l'étage. Les murs bougent quand tu ne les regardes pas. Quelque part, une sortie.",tr:[
  ["Les couloirs se réarrangent derrière toi.",[['Mémoriser le chemin','int'],['Suivre ton instinct','sag'],['Marquer les murs et courir','dex']]],
  ["La brume brûle les poumons.",[['Retenir ton souffle','con'],['Couvrir ton visage et presser le pas','dex'],['Ralentir ton souffle par la méditation','sag']]],
  ["Un mur de pierre se dresse devant la sortie.",[["L'enfoncer",'for'],['Trouver le mécanisme caché','int'],["Le sommer de s'ouvrir au nom d'Aurvandel",'cha']]]]},
 {n:'La Forge des Damnés',t:"Une forge immense brûle au cœur de l'étage. Des chaînes pendent du plafond. Un forgeron spectral lève les yeux de son enclume.",tr:[
  ["La chaleur est insoutenable.",[['Endurer','con'],['Courir entre les jets de flammes','dex'],['Calmer le feu par la volonté','sag']]],
  ["« Frappe l'enclume, Éveillé. Juste une fois. Mais frappe juste. »",[['Frapper de toutes tes forces','for'],['Comprendre le rythme de la forge','int'],['Lui chanter le chant des forgerons','cha']]],
  ["Les chaînes s'animent et cherchent tes membres.",[['Les briser','for'],['Les esquiver','dex'],['Deviner le sceau qui les commande','int']]]]},
 {n:"Le Miroir d'Aurvandel",t:"Un miroir d'écailles bleues occupe tout un mur. Ton reflet ne fait pas les mêmes gestes que toi. Il sourit.",tr:[
  ["Ton reflet te fixe et te défie.",[['Le regarder sans ciller','sag'],['Le provoquer','cha'],['Le frapper avant lui','dex']]],
  ["Le reflet rejoue tes pires souvenirs, en les changeant un peu.",[['Distinguer le vrai du faux','int'],['Ne pas céder à la peur','sag'],['Endurer la douleur','con']]],
  ["Le reflet tend la main pour prendre ta place.",[['Le repousser de force','for'],["Lui ordonner de s'effacer",'cha'],['Retenir ton nom de toutes tes forces','con']]]]}];
const isBar=f=>f>=13&&f%10===3;
const barOf=f=>BARS[((f-13)/10)%BARS.length];
const barDC=f=>12+Math.round(f*.27);
const barBonus=(h,k)=>mod(eff(h)[k])+prof(h.lvl);
function barDo(v){const r=S.run,h=S.hero;if(!r||!r.bar||r.bar.done)return;const b=barOf(r.f),T=b.tr[r.bar.i],o=T[1][+v];if(!o)return;
 const dc=barDC(r.f),x=d(1,20),bon=barBonus(h,o[1]),tot=x+bon,ok=x!==1&&(x===20||tot>=dc);
 r.bar.res.push({l:o[0],k:o[1],x,bon,tot,ok});if(ok)r.bar.ok++;else r.bar.ko++;r.bar.i++;
 hist(`Barrière « ${b.n} », épreuve ${r.bar.i} : ${o[0]} (${STN[o[1]]} ${x} ${sg(bon)} = ${tot} contre DD ${dc}) → ${ok?'réussite':'échec'}`);
 if(r.bar.ok>=2){r.bar.done='win';h.abyss.bars=h.abyss.bars||{};h.abyss.bars[r.f]=1;const L=abL(r.f),o2=reward({xp:Math.round(xpNext(h.lvl)*.12),gold:r.f*15,item:lootItem(25,L+1)},'Barrière franchie : '+b.n);r.bar.out=o2;r.log.push(`<b>${b.n}</b> — franchie. ${o2.join(', ')}.`);news(`${h.name} a franchi ${b.n} à l'étage ${r.f} de l'Abîme.`)}
 else if(r.bar.ko>=2){r.bar.done='fail';r.log.push(`<b>${b.n}</b> — échec.`)}
 save();render()}
'''
rep("function abcPick(r){",BAR+"function abcPick(r){")
# trigger on descent
rep("if(r.f%10===0)news(`${h.name} atteint l'étage ${r.f} de l'Abîme d'Aurvandel.`)}}",
    "if(r.f%10===0)news(`${h.name} atteint l'étage ${r.f} de l'Abîme d'Aurvandel.`)}\n if(isBar(r.f)){if(h.abyss.bars&&h.abyss.bars[r.f])r.log.push(`${barOf(r.f).n} te reconnaît et te laisse passer.`);else{r.bar={i:0,ok:0,ko:0,res:[]};r.log.push(`<span class=\"cx\">[ CODEX ]</span> Une barrière bloque l'étage ${r.f} : ${barOf(r.f).n}.`);hist(`Abîme étage ${r.f} : barrière « ${barOf(r.f).n} »`)}}}")
# view
rep(" if(r.acur){const c=ABC[r.acur.id]",""" if(r.bar){const b=barOf(r.f),dc=barDC(r.f),B=r.bar,T=b.tr[B.i],res=B.res.map((q,i)=>`<li>${esc(b.tr[i][0])} <b>${esc(q.l)}</b> — ${STN[q.k]} ${q.x} ${sg(q.bon)} = ${q.tot} contre DD ${dc} : <b style="color:${q.ok?'#7fe08a':'#ff8f80'}">${q.ok?'réussite':'échec'}</b></li>`).join('');
  body=`<div class="card barc"><div class="small" style="color:#e9b54e;letter-spacing:.08em">BARRIÈRE DE L'ABÎME · ÉTAGE ${r.f}</div><h3 style="margin:2px 0 6px;color:#f3e3bf">${b.n}</h3><p style="margin:0 0 8px">${b.t}</p><p class="small" style="margin:0 0 10px;color:#d8c9a6">Trois épreuves, DD ${dc}. Il te faut <b>2 réussites</b>. Deux échecs, et l'Abîme te rejette à la surface. Chaque essai : d20 + caractéristique + maîtrise (${sg(prof(h.lvl))}).</p>${res?`<ul class="small" style="margin:0 0 10px;padding-left:18px">${res}</ul>`:''}
  ${B.done==='win'?`<p><b style="color:#7fe08a">La barrière cède.</b> Elle te reconnaîtra désormais. ${B.out.join(', ')}.</p><div class="acts"><button class="main" data-a="barx">Continuer</button></div>`:B.done==='fail'?`<p><b style="color:#ff8f80">La barrière te rejette.</b> Une force invisible te soulève et te recrache vers la surface. Reviens plus fort, ou avec plus de chance. Ton record est conservé.</p><div class="acts"><button class="main" data-a="dleave">Remonter à la surface</button></div>`:`<p style="margin:0 0 8px"><b>Épreuve ${B.i+1} sur 3.</b> ${T[0]}</p><div class="acts">${T[1].map((o,k)=>{const bn=barBonus(h,o[1]),p=Math.max(5,Math.min(95,(21-(dc-bn))*5));return `<button class="main" data-a="bar" data-v="${k}">${esc(o[0])} <span class="tag" style="color:#2a1a08;border-color:#8c5d17">${STN[o[1]]} ${sg(bn)} · ${p} %</span></button>`}).join('')}<button data-a="dleave">Renoncer et remonter</button></div>`}</div>`}
 else if(r.acur){const c=ABC[r.acur.id]""")
rep(" acur:v=>abcDo(v),"," acur:v=>abcDo(v),bar:v=>barDo(v),barx:()=>{const r=S.run;if(r&&r.bar&&r.bar.done==='win'){r.bar=null;save();render()}},")
css=".barc{background:linear-gradient(160deg,#2a1a10,#120a06);color:#f0e4c8;border-color:#c38a24;box-shadow:0 0 0 1px #e9b54e55 inset,0 0 24px #e9b54e33}\n"
i=s.find('</style>');s=s[:i]+css+s[i:]
open(P,'w').write(s);print('ok')
