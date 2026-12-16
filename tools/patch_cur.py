# Nouveaux curios de brèche (choix multiples, embuscades) et nouveaux curios de l'Abîme
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a);assert n==cnt,(n,a[:90]);s=s.replace(a,b)

# --- curios de brèche ---
rep(""" {id:'statue',n:'Statue de dragon',rare:1,""",""" {id:'cocon',n:'Cocon suspendu',t:"Un cocon de soie grise pend du plafond. Quelque chose bouge à l'intérieur… et gémit faiblement.",ch:[['Trancher la soie','dex',12,'captif','nid'],['Brûler le cocon',null,0,'brule']]},
 {id:'prisonnier',n:'Prisonnier enchaîné',t:"Un homme enchaîné au mur lève la tête. « Pitié… libère-moi. Je connais cet endroit, je peux t'aider. »",ch:[['Briser ses chaînes','for',13,'libere','piege'],["L'observer avant d'agir",'sag',13,'menteur','libere']]},
 {id:'champis',n:'Cercle de champignons',t:"Des champignons bleutés poussent en cercle parfait. Ils brillent au rythme de ta respiration.",ch:[['En goûter un','con',12,'vigueur','delire'],['Les cueillir avec soin','sag',12,'herbe','spores']]},
 {id:'coffre2',n:'Coffre luisant',t:"Un coffre de bois verni, sans une égratignure, posé au milieu de la poussière. Comme s'il venait d'arriver.",ch:[["L'ouvrir",null,0,'mimique'],["L'examiner de loin",'int',13,'mimvu','mimique'],['Lui donner un coup de pied',null,0,'mimfrap']]},
 {id:'nid',n:'Nid abandonné',t:"Un nid d'os et de branches tordues. Au centre, un gros œuf tiède, veiné de rouge.",ch:[["Voler l'œuf",'dex',14,'oeuf','parent'],["Guetter le retour du parent",'sag',13,'oeuf2','parent']]},
 {id:'faille',n:'Petite faille',t:"Une fissure bleue flotte dans l'air, pas plus large qu'une main. Elle respire, comme une plaie qui ne veut pas se fermer.",ch:[['Y plonger la main','int',13,'tresor','rejet'],['La refermer','sag',12,'ferme','rejet']]},
 {id:'feu',n:'Feu de camp abandonné',t:"Des braises encore chaudes, trois sacs de couchage, une marmite. Les propriétaires ne sont pas loin.",ch:[['Te réchauffer un moment',null,0,'chaleur'],['Fouiller les sacs','dex',12,'sacs','retour']]},
 {id:'stele',n:'Stèle aux runes',t:"Une stèle couverte de runes anciennes. Certaines s'allument quand tu approches.",ch:[['Déchiffrer les runes','int',13,'savoir','choc'],['Tracer les runes avec ton sang',null,0,'pacte']]},
 {id:'blesse',n:'Éveillée blessée',t:"Une Éveillée de rang inférieur est adossée au mur, une flèche dans la cuisse. « Le gardien… il est plus fort qu'on le croyait. »",ch:[['Lui donner une potion',null,0,'aide'],['La soigner de tes mains','sag',12,'soin','echec']]},
 {id:'statue',n:'Statue de dragon',rare:1,""")

rep("const pickCurio=()=>{const x=R(100),c=x<6?CURIOS[5]:CURIOS[R(5)];",
    "const pickCurio=()=>{const x=R(100),c=x<6?CURIOS.find(c=>c.rare):pick(CURIOS.filter(c=>!c.rare));")

rep(""" const [l,st,dc]=c.ch[k];let ok=true,roll='';""",""" const [l,st,dc,e1,e2]=c.ch[k];let ok=true,roll='';
 const amb=(names,n,Lx)=>{Lx=Lx||L;let p=names.filter(x=>MON[x]&&MON[x][0]<=Lx+1);if(!p.length){p=dj.p.filter(x=>MON[x][0]<=Lx+1);if(!p.length)p=dj.p.slice(0,2)}return enc(p,Lx,n)},top=()=>{const p=dj.p.filter(x=>MON[x][0]<=L+1);return p.length?[p.reduce((a,b)=>MON[b][0]>MON[a][0]?b:a)]:dj.p.slice(0,1)};""")
rep(" const e=ok?c.ok:c.ko;let t='';"," const e=ok?(e1||c.ok):(e2||c.ko);let t='',A=null,first=false;")
rep(""" else if(e==='aurv'){""",""" else if(e==='captif'){r.study=1;h.pots[L>=5?'std':'min']++;t="Un Éveillé à demi étouffé s'en extirpe. Avant de fuir, il te donne une potion et te décrit le gardien : il aura −1 CA et −1 à l'attaque contre toi."}
 else if(e==='nid'){A=amb(['Araignée géante'],2);t="La soie se déchire… sur un nid ! Des araignées jaillissent de partout."}
 else if(e==='brule'){const o=reward({xp:Math.round(xpNext(h.lvl)*.04)});t=`Le cocon se tord en sifflant, puis plus rien ne bouge. ${o.join(', ')}.`}
 else if(e==='libere'){r.study=1;h.pots.min++;t="Les chaînes cèdent. L'homme te serre la main, te donne une potion mineure et te dessine le chemin du gardien : il aura −1 CA et −1 à l'attaque contre toi."}
 else if(e==='piege'){A=amb(dj.p,2);t="Les chaînes tombent d'elles-mêmes : c'était un appât ! Ses complices sortent de l'ombre."}
 else if(e==='menteur'){A=amb(['Goule'],1);first=true;t="Tu remarques ses ongles noirs et ses dents trop longues. Ce n'est pas un prisonnier. Tu frappes le premier !"}
 else if(e==='vigueur'){const x=Math.round(mx*.2);h.hp=Math.min(mx,h.hp+x);h.mp=maxMP(h);t=`Une chaleur bleue te monte à la tête. +${x} PV et toute ton énergie.`}
 else if(e==='delire'){r.ab=r.ab||{};r.ab.atk=(r.ab.atk||0)-1;t="Les murs se mettent à respirer et tes mains ont six doigts. −1 à l'attaque jusqu'à la fin de la brèche."}
 else if(e==='herbe'){const k2=L>=5?'std':'min';h.pots[k2]++;t=`Tu en tires une décoction : une potion ${k2==='std'?'de soins':'mineure'}.`}
 else if(e==='spores'){const x=Math.round(mx*.1);h.hp=Math.max(1,h.hp-x);t=`Un nuage de spores t'explose au visage. Tu tousses longtemps (−${x} PV).`}
 else if(e==='mimique'){A=[mkMon('Mimique',L)];A[0].loot=1;t="Le couvercle s'ouvre sur une rangée de dents. C'est une mimique !"}
 else if(e==='mimvu'){A=[mkMon('Mimique',L)];A[0].loot=1;first=true;t="Une langue rose dépasse de la serrure. C'est une mimique ! Tu frappes avant qu'elle ne bouge."}
 else if(e==='mimfrap'){A=[mkMon('Mimique',L)];A[0].loot=1;first=true;t="Le coffre pousse un grognement de douleur. C'est une mimique… et tu l'as prise par surprise."}
 else if(e==='oeuf'||e==='oeuf2'){const g=L*20+d(L,10);h.gold+=g;t=`${e==='oeuf2'?'Le parent ne revient pas. ':''}Tu emportes l'œuf. Un alchimiste de la Guilde te le rachète ${g} pièces d'or.`}
 else if(e==='parent'){A=enc(top(),L,1);t="Un cri déchire l'air : le parent revient au nid !"}
 else if(e==='tresor'){const it=lootItem(20);h.inv.push(it);t=`Tes doigts se referment sur quelque chose de froid. Tu retires ta main : ${itemHtml(it)}.`}
 else if(e==='rejet'){A=amb(dj.p,1,Math.min(30,L+2));t="La faille se convulse et crache une créature !"}
 else if(e==='ferme'){const g=d(L,6);h.gold+=g;const o=reward({xp:Math.round(xpNext(h.lvl)*.06)});t=`La fissure se referme dans un soupir. Au sol, ${g} pièces d'or tombées d'un autre monde. ${o.join(', ')}.`}
 else if(e==='chaleur'){const x=Math.round(mx*.2);h.hp=Math.min(mx,h.hp+x);h.mp=Math.min(maxMP(h),h.mp+Math.round(maxMP(h)/2));t=`Tu te réchauffes quelques minutes. +${x} PV et la moitié de ton énergie.`}
 else if(e==='sacs'){const g=d(L,8)+L*3;h.gold+=g;h.pots.min++;t=`Dans les sacs : ${g} pièces d'or et une potion mineure.`}
 else if(e==='retour'){A=amb(dj.p,2);t="Une branche craque. Les propriétaires reviennent… et ce ne sont pas des aventuriers."}
 else if(e==='savoir'){const o=reward({xp:Math.round(xpNext(h.lvl)*.1)});t=`Les runes racontent la naissance de la brèche. ${o.join(', ')}.`}
 else if(e==='choc'){const x=d(L,4);h.hp=Math.max(1,h.hp-x);t=`Une rune explose sous tes doigts. Tu perds ${x} PV.`}
 else if(e==='pacte'){const x=Math.round(h.hp*.1);h.hp=Math.max(1,h.hp-x);r.bossDmg=(r.bossDmg||0)+3;t=`Ton sang (−${x} PV) fait briller la stèle en rouge. +3 dégâts contre le gardien.`}
 else if(e==='aide'||e==='soin'){const k2=['min','std','sup'].find(q=>h.pots[q]>0);if(e==='aide'&&!k2)t="Tu fouilles ton sac : pas une seule potion. Elle te fait signe de continuer sans elle.";else{if(e==='aide')h.pots[k2]--;r.study=1;const g=d(L,8)+L*2;h.gold+=g;const o=reward({xp:Math.round(xpNext(h.lvl)*.05)});news(`${h.name} a sauvé une Éveillée blessée dans une brèche.`);t=`Elle reprend des couleurs et te glisse une bourse de ${g} pièces. « Le gardien a une faiblesse… » Il aura −1 CA et −1 à l'attaque contre toi. ${o.join(', ')}.`}}
 else if(e==='echec'){const o=reward({xp:Math.round(xpNext(h.lvl)*.02)});t=`Tu fais de ton mieux. Elle te remercie quand même et repart en boitant. ${o.join(', ')}.`}
 else if(e==='aurv'){""")
rep(""" return `${l}${roll} — ${t}`;
}""",""" if(A)return{ambush:A,first,txt:`${l}${roll} — ${t}`};
 return `${l}${roll} — ${t}`;
}""")
rep("curio:v=>{const r=S.run;if(!r||!r.cur)return;const t=curioDo(r,r.cur,+v);r.cur=null;r.log.push(t);hist('Curio : '+t);save();render()},",
    "curio:v=>{const r=S.run;if(!r||!r.cur)return;const t=curioDo(r,r.cur,+v);r.cur=null;if(t&&t.ambush){const m=t.ambush,gt=gtxt(m);r.log.push(t.txt);hist('Curio : '+t.txt);startFight(m,{kind:'pve',back:'donjons',first:t.first,setup:gateSetup(r,0),intro:t.txt,win:()=>{r.log.push(`Tu as vaincu ${esc(gt)}.`);return monWin(m)()},lose:()=>{S.run=null;return[]},flee:()=>{}});return}r.log.push(t);hist('Curio : '+t);save();render()},")

# --- curios de l'Abîme ---
rep(""" puits:{n:'Le Puits des murmures',""",""" chaudron:{n:'Le Chaudron froid',steps:{
  s0:{t:"Un chaudron bouillonne sans feu. Sur une étagère, trois fioles : rouge, verte et noire. Une note griffonnée : « Deux. Jamais trois. »",ch:[{l:'Verser la fiole rouge',go:'r'},{l:'Verser la fiole verte',go:'v'},{l:'Verser la fiole noire',go:'n'},{l:'Ne toucher à rien',go:'part'}]},
  r:{t:"Le mélange vire à l'orange et sent le fer chaud. Une deuxième fiole ?",ch:[{l:'La verte',go:'vie'},{l:'La noire',go:'force'},{l:'Les deux autres',go:'boum'}]},
  v:{t:"Le mélange vire au jaune et sent l'herbe coupée. Une deuxième fiole ?",ch:[{l:'La rouge',go:'vie'},{l:'La noire',go:'poison'},{l:'Les deux autres',go:'boum'}]},
  n:{t:"Le mélange devient d'un noir d'encre. Rien ne s'en échappe, pas même la lumière. Une deuxième fiole ?",ch:[{l:'La rouge',go:'force'},{l:'La verte',go:'poison'},{l:'Les deux autres',go:'boum'}]}},
  end:{vie:(r,h)=>{h.hp=maxHP(h);h.pots.std+=2;return "Le breuvage a le goût de la soupe de ta mère. PV au maximum, et tu remplis deux fioles : +2 potions de soins."},
   force:(r)=>{r.ab.dmg=(r.ab.dmg||0)+2;return "Tu bois. Tes muscles brûlent, puis se tendent comme des cordes d'arc : +2 aux dégâts jusqu'à ta sortie de l'Abîme."},
   poison:(r,h)=>{const x=Math.round(maxHP(h)*.2);h.hp=Math.max(1,h.hp-x);return `Le mélange te retourne l'estomac (−${x} PV). La note avait raison sur un point, au moins.`},
   boum:(r,h)=>{const x=Math.round(maxHP(h)*.3);h.hp=Math.max(1,h.hp-x);return `« Jamais trois. » Le chaudron t'explose au visage (−${x} PV).`},
   part:()=>"Tu laisses le chaudron bouillonner pour personne."}},
 bibli:{n:'La Bibliothèque engloutie',steps:{
  s0:{t:"Des rayonnages à moitié sous l'eau noire. Trois livres flottent encore, secs, comme si l'eau n'osait pas les toucher.",ch:[{l:'Le grimoire relié de cuir rouge',test:['int',15],ok:'feu',ko:'brule'},{l:'Le livre aux pages noires',test:['sag',15],ok:'secret',ko:'folie'},{l:'Le petit carnet de voyage',go:'carnet'},{l:'Ne rien lire',go:'part'}]}},
  end:{feu:(r)=>{r.ab.atk=(r.ab.atk||0)+1;r.ab.dmg=(r.ab.dmg||0)+1;return "Les formules s'impriment dans ta mémoire. +1 à l'attaque et aux dégâts jusqu'à ta sortie de l'Abîme."},
   brule:(r,h)=>{const x=Math.round(maxHP(h)*.15);h.hp=Math.max(1,h.hp-x);return `Les lettres prennent feu sous tes yeux (−${x} PV). Le grimoire n'aimait pas être lu.`},
   secret:(r)=>{r.weak=(r.weak||0)+3;return "Les pages noires décrivent le prochain gardien, et la façon dont il mourra. Il aura −3 CA contre toi."},
   folie:(r)=>{r.ab.ca=(r.ab.ca||0)-1;return "Les pages noires te regardent lire. Tu n'arrives plus à fermer les yeux : −1 CA jusqu'à ta sortie de l'Abîme."},
   carnet:(r,h,L)=>{const g=L*15+d(L,10);h.gold+=g;const o=reward({xp:Math.round(xpNext(h.lvl)*.05)});return `Le carnet d'un Éveillé disparu. Entre deux pages, une carte et ${g} pièces d'or. ${o.join(', ')}.`},
   part:()=>"Tu laisses les livres à l'eau."}},
 pacte:{n:'Le Pacte de cendre',steps:{
  s0:{t:"Une silhouette cornue est assise sur un trône de cendre. « Je peux te rendre fort, Éveillé. Le prix ? Presque rien. Ton sang, et ce que tu portes dans ton sac. »",ch:[{l:'Accepter (−40 % de tes PV actuels et toutes tes potions)',go:'accepte'},{l:'Négocier',test:['cha',16],ok:'nego',ko:'colere'},{l:'Refuser',go:'part'}]}},
  end:{accepte:(r,h)=>{const x=Math.round(h.hp*.4);h.hp=Math.max(1,h.hp-x);h.pots={min:0,std:0,sup:0};r.ab.atk=(r.ab.atk||0)+2;r.ab.dmg=(r.ab.dmg||0)+3;return `La cendre te monte jusqu'aux coudes (−${x} PV, potions perdues). Quand elle retombe, tes bras sont plus lourds et plus sûrs : +2 à l'attaque et +3 aux dégâts jusqu'à ta sortie de l'Abîme.`},
   nego:(r,h)=>{const x=Math.round(h.hp*.15);h.hp=Math.max(1,h.hp-x);r.ab.atk=(r.ab.atk||0)+2;return `Il rit longtemps. « Tu me plais. » Une goutte de sang suffira (−${x} PV) : +2 à l'attaque jusqu'à ta sortie de l'Abîme.`},
   colere:(r)=>{r.ab.ca=(r.ab.ca||0)-1;r.ab.atk=(r.ab.atk||0)-1;return "« On ne marchande pas avec moi. » La cendre te colle à la peau : −1 CA et −1 à l'attaque jusqu'à ta sortie de l'Abîme."},
   part:()=>"Tu tournes le dos au trône. La silhouette ne te retient pas. Elle a tout son temps."}},
 puits:{n:'Le Puits des murmures',""")

open(P,'w').write(s)
print('ok')
