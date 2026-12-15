/* ===== arbres de talents : 3 branches × 5 paliers par classe ===== */
/* valeur d'un effet au rang r : nombre = par rang, tableau = total au rang r */
const tv=(v,r)=>Array.isArray(v)?(r?v[r-1]:0):v*r;
const TAL_RK=[3,3,3,3,1],TAL_GATE=3;
const cdie=l=>1+(l>=5)+(l>=11)+(l>=17)+(l>=24);
const CASTERS=['mage','sage','pretre','druide','barde','necromancien'];
const tdb=(u,n)=>u.fx&&u.fx.tal?(u.fx.tal.abd[n]||0):0;
const tdx=(u,n)=>u.fx&&u.fx.tal?(u.fx.tal.abx[n]||0):0;
/* capacités ultimes (palier 5) */
const TAB={
 execution:{n:"Coup d'exécution",c:3,sig:1,d:"Attaque à +2 qui double les dés de l'arme.",sh:u=>'+2 att. · dés ×2',f:(u,t,c)=>swing(u,t,c,{atk:2,mult:2,ab:"Coup d'exécution",verb:"prend son élan et abat son arme sur {t} pour en finir"})},
 mur:{n:"Mur d'acier",c:3,once:'mur',d:'+3 CA pour le combat.',sh:u=>'+3 CA',f:(u,t,c)=>{if(!u.bf.mur){u.bf.ca=(u.bf.ca||0)+3}c.log(`<b>Mur d'acier</b> — ${N(u)} plante ses pieds et lève sa garde : plus rien ne passe. +3 CA pour le combat.`,'heal')}},
 fougue:{n:'Fougue',c:0,sig:1,d:'Deux attaques immédiates.',sh:u=>'2 attaques',f:(u,t,c)=>{swing(u,t,c,{ab:'Fougue',verb:'puise dans une réserve insoupçonnée et frappe {t}'});const t2=nextT(t);if(t2)swing(u,t2,c,{abk:'Fougue',verb:'enchaîne aussitôt sur {t}'})}},
 jugement:{n:'Jugement divin',c:3,sig:1,d:'Attaque + (3 + niveau/5)d8 dégâts sacrés.',sh:u=>`+${3+ff(u.lvl/5)}d8 sacrés`,f:(u,t,c)=>swing(u,t,c,{extra:[3+Math.floor(u.lvl/5),8],dtype:'sacré',ab:'Jugement divin',verb:"invoque le jugement des cieux et frappe {t} d'une lumière aveuglante"})},
 aube:{n:"Lumière de l'aube",c:4,sig:1,aoe:1,d:'(2 + niveau/5)d8 + CHA sacrés à tous les ennemis, sauvegarde pour moitié.',sh:u=>`${2+ff(u.lvl/5)}d8${pl(mm(u,'cha'))} · tous`,f:(u,t,c)=>spell(u,t,c,"Lumière de l'aube",[2+Math.floor(u.lvl/5),8],mod(u.st.cha),1)},
 assassinat:{n:'Assassinat',c:3,sig:1,d:'Attaque à +2 avec (2 + niveau/3)d6 dégâts en plus.',sh:u=>`+${2+ff(u.lvl/3)}d6 · +2 att.`,f:(u,t,c)=>swing(u,t,c,{atk:2,extra:[2+Math.floor(u.lvl/3),6],ab:'Assassinat',verb:"disparaît dans l'ombre et réapparaît dans le dos de {t}"})},
 poudre:{n:'Poudre aveuglante',c:3,once:'pdr',aoe:1,d:"Tous les ennemis : −2 à l'attaque et −1 CA pour le combat.",sh:u=>'ennemis −2 att. · −1 CA',f:(u,t,c)=>{if(!t.bf.pdr){t.bf.pdr=1;t.bf.atk=(t.bf.atk||0)-2;t.bf.ca=(t.bf.ca||0)-1}c.log(`<b>Poudre aveuglante</b> — ${N(u)} lance une poignée de poudre au visage ${de(t)} : −2 à l'attaque et −1 CA.`,'sys')}},
 pluie:{n:'Pluie de flèches',c:4,sig:1,aoe:1,d:'Un tir contre chaque ennemi.',sh:u=>'1 tir par ennemi',f:(u,t,c)=>swing(u,t,c,{ab:'Pluie de flèches',verb:'fait pleuvoir une volée de flèches sur {t}'})},
 harde:{n:'Assaut de la meute',c:4,sig:1,d:'Ton loup attaque deux fois, puis tu tires.',sh:u=>`loup 2d6${pl(ff(u.lvl/2)+tdb(u,'Compagnon loup'))} ×2 · 1 tir`,f:(u,t,c)=>{const w={name:'Loup de '+u.name.split(' ')[0],atk:u.atk,dmg:[2,6],db:Math.floor(u.lvl/2)+tdb(u,'Compagnon loup'),bf:{}};swing(w,t,c,{ab:'Assaut de la meute',verb:'hurle et se jette sur {t}'});let t2=nextT(t);if(t2)swing(w,t2,c,{verb:'revient à la charge sur {t}'});t2=nextT(t2||t);if(t2)swing(u,t2,c,{verb:'profite de la diversion et tire sur {t}'})}},
 piege:{n:'Piège à mâchoires',c:3,d:"2d6 + niveau/2 ; l'ennemi peut rester pris un tour.",sh:u=>`2d6${pl(ff(u.lvl/2))} · peut immobiliser`,f:(u,t,c)=>{const x=d(2,6)+Math.floor(u.lvl/2);t.hp=Math.max(0,t.hp-x);c.log(`<b>Piège à mâchoires</b> — ${N(t)} pose le pied sur le piège de ${N(u)}. Les mâchoires d'acier se referment : <span class="c-hp">${dg(x)}</span>.`,'hit');killed(t,c);if(t.hp>0&&1+R(20)+Math.floor(t.lvl/2)<u.dc){t.bf.stun=1;c.log(`${N(t)} reste coincé : il perdra son prochain tour.`,'sys')}}},
 colonne:{n:'Colonne de lumière',c:4,sig:1,aoe:1,d:'(2 + niveau/4)d8 + SAG sacrés à tous les ennemis, sauvegarde pour moitié.',sh:u=>`${2+ff(u.lvl/4)}d8${pl(mm(u,'sag'))} · tous`,f:(u,t,c)=>spell(u,t,c,'Colonne de lumière',[2+Math.floor(u.lvl/4),8],mod(u.st.sag),1)},
 supreme:{n:'Guérison suprême',c:3,sig:1,h:1,d:'Soigne 5 × niveau PV et chasse le poison.',sh:u=>`+${u.lvl*5} PV`,f:(u,t,c)=>{u.bf.poison=0;c.log(`<b>Guérison suprême</b> — Une colonne de lumière descend sur ${N(u)} : +<b>${heal(u,u.lvl*5)}</b> PV.`,'heal')}},
 marteau:{n:'Marteau spirituel',c:3,sig:1,d:'Un marteau de lumière frappe : 2d8 + SAG + niveau/3, sacré.',sh:u=>`2d8${pl(mm(u,'sag')+ff(u.lvl/3))} sacré`,f:(u,t,c)=>swing({name:'Marteau spirituel',atk:u.atk+2,dmg:[2,8],db:mod(u.st.sag)+Math.floor(u.lvl/3),bf:{}},t,c,{dtype:'sacré',ab:'Marteau spirituel',verb:'tournoie dans les airs et s\'abat sur {t}'})},
 meteore:{n:'Météore',c:5,sig:1,aoe:1,d:'(2 + niveau/3)d10 de feu à tous les ennemis, sauvegarde pour moitié.',sh:u=>`${2+ff(u.lvl/3)}d10 · tous`,f:(u,t,c)=>spell(u,t,c,'Météore',[2+Math.floor(u.lvl/3),10],0,1)},
 arret:{n:'Arrêt du temps',c:4,sig:1,aoe:1,d:'Chaque ennemi qui rate sa sauvegarde perd son prochain tour.',sh:u=>'étourdit · tous',f:(u,t,c)=>{const s=1+R(20)+Math.floor(t.lvl/2);if(s<u.dc){t.bf.stun=1;if(t.charge)t.charge=0;c.log(`<b>Arrêt du temps</b> — Le temps se fige autour ${de(t)} <span class="dim small">(sauvegarde ${s} contre DD ${u.dc})</span> : il perdra son prochain tour.`,'sys')}else c.log(`<b>Arrêt du temps</b> — ${N(t)} s'arrache à l'emprise du temps <span class="dim small">(sauvegarde ${s} contre DD ${u.dc})</span>.`,'miss')}},
 motfin:{n:'Mot de fin',c:4,sig:1,d:"Tue net un ennemi sous 25 % de ses PV (10 % pour un gardien) ; sinon (4 + niveau/4)d8 + INT.",sh:u=>`achève · sinon ${4+ff(u.lvl/4)}d8`,f:(u,t,c)=>{if(t.hp<=t.maxhp*(t.boss?.1:.25)){t.hp=0;c.log(`<b>Mot de fin</b> — ${N(u)} prononce un mot que personne n'avait dit depuis mille ans. ${N(t)} se tait pour toujours.`,'hit');killed(t,c)}else spell(u,t,c,'Mot de fin',[4+Math.floor(u.lvl/4),8],mod(u.st.int),0)}},
 renouveau:{n:'Renouveau',c:0,sig:1,h:1,d:'Soigne 4 × niveau PV et rend 10 énergie.',sh:u=>`+${u.lvl*4} PV · +10 én.`,f:(u,t,c)=>{u.mp=Math.min(u.maxmp,u.mp+10);c.log(`<b>Renouveau</b> — ${N(u)} récite un vieux texte de guérison : +<b>${heal(u,u.lvl*4)}</b> PV et +10 énergie.`,'heal')}},
 revel:{n:'Révélation totale',c:3,once:'revt',aoe:1,d:"Tous les ennemis : −2 CA et −1 à l'attaque pour le combat.",sh:u=>'ennemis −2 CA · −1 att.',f:(u,t,c)=>{if(!t.bf.revt){t.bf.revt=1;t.bf.ca=(t.bf.ca||0)-2;t.bf.atk=(t.bf.atk||0)-1}c.log(`<b>Révélation totale</b> — ${N(u)} énumère chaque faiblesse ${de(t)} : −2 CA et −1 à l'attaque.`,'sys')}},
 paume:{n:'Paume tremblante',c:3,sig:1,d:'Attaque + (2 + niveau/3)d8 dégâts.',sh:u=>`+${2+ff(u.lvl/3)}d8 dmg`,f:(u,t,c)=>swing(u,t,c,{extra:[2+Math.floor(u.lvl/3),8],ab:'Paume tremblante',verb:'pose la paume sur la poitrine de {t} et libère une onde de ki'})},
 rafale:{n:'Rafale de vent',c:4,sig:1,aoe:1,d:'Une attaque contre chaque ennemi.',sh:u=>'1 attaque par ennemi',f:(u,t,c)=>swing(u,t,c,{ab:'Rafale de vent',verb:'traverse la salle comme une bourrasque et frappe {t}'})},
 cacophonie:{n:'Cacophonie',c:4,sig:1,aoe:1,d:"(2 + niveau/4)d8 + CHA psychiques à tous les ennemis, sauvegarde pour moitié.",sh:u=>`${2+ff(u.lvl/4)}d8${pl(mm(u,'cha'))} · tous`,f:(u,t,c)=>spell(u,t,c,'Cacophonie',[2+Math.floor(u.lvl/4),8],mod(u.st.cha),1)},
 chantaube:{n:"Chant de l'aube",c:3,sig:1,h:1,d:"Soigne 4 × niveau PV et donne +1 à l'attaque pour le combat.",sh:u=>`+${u.lvl*4} PV · +1 att.`,f:(u,t,c)=>{if(!u.bf.chaube){u.bf.chaube=1;u.bf.atk=(u.bf.atk||0)+1}c.log(`<b>Chant de l'aube</b> — ${N(u)} chante comme on chante au lever du jour : +<b>${heal(u,u.lvl*4)}</b> PV et +1 à l'attaque.`,'heal')}},
 botte:{n:'Botte secrète',c:3,sig:1,d:"Attaque à +2 qui double les dés de l'arme.",sh:u=>'+2 att. · dés ×2',f:(u,t,c)=>swing(u,t,c,{atk:2,mult:2,ab:'Botte secrète',verb:'exécute une feinte apprise d\'un maître d\'armes et touche {t}'})},
 tempete:{n:'Tempête de la nature',c:4,sig:1,aoe:1,d:'(2 + niveau/4)d8 + SAG à tous les ennemis, sauvegarde pour moitié.',sh:u=>`${2+ff(u.lvl/4)}d8${pl(mm(u,'sag'))} · tous`,f:(u,t,c)=>spell(u,t,c,'Tempête de la nature',[2+Math.floor(u.lvl/4),8],mod(u.st.sag),1)},
 floraison:{n:'Floraison',c:2,sig:1,h:1,d:'Soigne 5 × niveau PV.',sh:u=>`+${u.lvl*5} PV`,f:(u,t,c)=>c.log(`<b>Floraison</b> — Des fleurs éclosent sur les plaies de ${N(u)} : +<b>${heal(u,u.lvl*5)}</b> PV.`,'heal')},
 colere:{n:'Coup de colère',c:2,sig:1,d:"Attaque à +1 qui double les dés de l'arme.",sh:u=>'+1 att. · dés ×2',f:(u,t,c)=>swing(u,t,c,{atk:1,mult:2,ab:'Coup de colère',verb:'pousse un rugissement et fracasse {t}'})},
 doigt:{n:'Doigt de mort',c:4,sig:1,d:'(3 + niveau/3)d8 + INT d\'ombre.',sh:u=>`${3+ff(u.lvl/3)}d8${pl(mm(u,'int'))}`,f:(u,t,c)=>spell(u,t,c,'Doigt de mort',[3+Math.floor(u.lvl/3),8],mod(u.st.int),0)},
 armee:{n:'Armée des morts',c:5,sig:1,d:'Trois squelettes se relèvent et frappent.',sh:u=>`3 × 2d8${pl(ff(u.lvl/2)+tdb(u,'Squelette serviteur'))}`,f:(u,t,c)=>{const w={name:'Squelette de '+u.name.split(' ')[0],atk:u.atk,dmg:[2,8],db:Math.floor(u.lvl/2)+tdb(u,'Squelette serviteur'),bf:{}};let x=t;for(let i=0;i<3;i++){if(!x)break;swing(w,x,c,{ab:i?'':'Armée des morts',verb:i?'se joint à l\'assaut contre {t}':'se hisse hors du sol et frappe {t}'});x=nextT(x)}}}
};
const TB=(n,d,t)=>({n,d,t});
const TREES={
 guerrier:[TB("Maître d'armes",'Frappes lourdes et précises.',[
   {n:'Prise ferme',e:{abd:{'Coup puissant':2}}},{n:'Arme de prédilection',e:{dmg:1}},
   {n:'Tourbillon affûté',e:{abd:{"Tourbillon d'acier":[1,2,3]},chg:{"Tourbillon d'acier":[0,0,1]}}},{n:'Instinct du tueur',e:{atk:[1,1,2],crit:[0,0,1]}},{n:"Coup d'exécution",ab:'execution'}]),
  TB('Rempart',"Tenir la ligne, quoi qu'il arrive.",[
   {n:'Peau dure',e:{pvl:1}},{n:'Garde haute',e:{ca:[0,1,1],save:1}},
   {n:'Souffle du vétéran',e:{hb:[10,20,30],cost:{'Second souffle':[0,0,1]}}},{n:'Inébranlable',e:{dr:[1,1,2]}},{n:"Mur d'acier",ab:'mur'}]),
  TB('Champion','Endurance et élan au combat.',[
   {n:'Endurance',e:{mp:2}},{n:'Vivacité',e:{init:2,mpr:[0,0,1]}},
   {n:'Vétéran',e:{regen:1}},{n:'Soif de bataille',e:{ls:[2,4,6]}},{n:'Fougue',ab:'fougue'}])],
 paladin:[TB('Vengeance','La lumière qui frappe.',[
   {n:'Lame consacrée',e:{abd:{'Châtiment divin':2}}},{n:'Ferveur',e:{dmg:1}},
   {n:'Juste colère',e:{atk:[1,1,2],crit:[0,0,1]}},{n:'Lumière éclatante',e:{abd:{'Châtiment divin':[1,2,4]},cost:{'Châtiment divin':[0,0,1]}}},{n:'Jugement divin',ab:'jugement'}]),
  TB('Protection','Le bouclier des faibles.',[
   {n:'Foi inébranlable',e:{save:1}},{n:'Armure bénie',e:{ca:[0,1,1],dr:[0,0,1]}},
   {n:'Mains guérisseuses',e:{hb:[10,20,30],chg:{'Imposition des mains':[0,0,1]}}},{n:'Aura renforcée',e:{abf:{'Aura de protection':{ca:[0,1,1],atk:[1,1,2]}}}},{n:'Serment de protection',pow:'egide',e:{dr:1}}]),
  TB('Dévotion','La foi qui endure.',[
   {n:'Endurance sacrée',e:{pvl:1}},{n:'Grâce',e:{regen:1}},
   {n:'Prière du matin',e:{mp:3}},{n:'Aura de courage',e:{init:2,save:[0,1,1]}},{n:"Lumière de l'aube",ab:'aube'}])],
 voleur:[TB('Assassin','Un seul coup, au bon endroit.',[
   {n:'Lame vicieuse',e:{abd:{'Attaque sournoise':2}}},{n:'Points vitaux',e:{dmg:1}},
   {n:'Toxines',e:{abd:{'Lame empoisonnée':[1,2,3]},cost:{'Lame empoisonnée':[0,0,1]}}},{n:'Œil du tueur',e:{atk:[1,1,2],crit:[0,0,1]}},{n:'Assassinat',ab:'assassinat'}]),
  TB('Ombre',"Être là où l'ennemi ne frappe pas.",[
   {n:'Pieds légers',e:{init:2}},{n:'Esquive instinctive',e:{save:1,dr:[0,0,1]}},
   {n:'Insaisissable',e:{abf:{'Pas de côté':{ca:[0,1,1]}},ca:[0,0,1]}},{n:'Réflexes',e:{ca:[0,1,1],init:1}},{n:'Contre-attaque',pow:'riposte'}]),
  TB('Filou','Or, potions et coups bas.',[
   {n:'Doigts agiles',e:{gold:10}},{n:'Herboriste des rues',e:{pot:15}},
   {n:'Opportuniste',e:{mp:2,mpr:[0,0,1]}},{n:'Coup bas',e:{atk:[0,1,1],abd:{'Attaque sournoise':[1,1,2]}}},{n:'Poudre aveuglante',ab:'poudre'}])],
 rodeur:[TB('Archer','La flèche qui ne manque pas.',[
   {n:'Tir assuré',e:{atk:[0,1,1],init:1}},{n:'Flèches barbelées',e:{abd:{'Tir double':1}}},
   {n:'Œil de faucon',e:{dmg:1}},{n:'Tir mortel',e:{crit:[0,0,1],abd:{'Tir double':[0,1,1]}}},{n:'Pluie de flèches',ab:'pluie'}]),
  TB('Maître des bêtes','Le loup et toi, une seule meute.',[
   {n:'Lien sauvage',e:{abd:{'Compagnon loup':2}}},{n:'Meute',e:{chg:{'Compagnon loup':[0,0,1]},cost:{'Compagnon loup':[0,1,1]}}},
   {n:'Crocs acérés',e:{abd:{'Compagnon loup':[1,2,4]}}},{n:'Instinct de la meute',e:{regen:1}},{n:'Assaut de la meute',ab:'harde'}]),
  TB('Pisteur','Connaître sa proie et survivre.',[
   {n:'Pisteur',e:{init:2}},{n:'Cuir de traque',e:{ca:[0,1,1],pvl:[0,0,1]}},
   {n:'Marque mortelle',e:{abf:{'Marque du chasseur':{atk:[0,1,1],db:[1,1,2]}}}},{n:'Survie',e:{dr:[0,1,1],save:1}},{n:'Piège à mâchoires',ab:'piege'}])],
 pretre:[TB('Lumière','Le feu des dieux.',[
   {n:'Flamme ardente',e:{abd:{'Flamme sacrée':1}}},{n:'Feu divin',e:{dc:[0,1,1],mp:1}},
   {n:'Flamme jumelle',e:{abx:{'Flamme sacrée':[0,0,1]},abd:{'Flamme sacrée':[0,1,1]}}},{n:'Courroux',e:{abd:{'Flamme sacrée':[1,2,3]}}},{n:'Colonne de lumière',ab:'colonne'}]),
  TB('Vie','Soigner, encore et toujours.',[
   {n:'Mains bénies',e:{hb:[10,20,30]}},{n:'Grâce',e:{regen:1}},
   {n:'Prière ardente',e:{cost:{'Soins':[0,0,1]},mp:2}},{n:'Sanctuaire',e:{dr:[0,1,1],save:1}},{n:'Guérison suprême',ab:'supreme'}]),
  TB('Guerre','La masse au service de la foi.',[
   {n:'Bras de la foi',e:{atk:[0,1,1],pvl:[0,0,1]}},{n:'Arme bénie',e:{dmg:1}},
   {n:'Bénédiction de guerre',e:{abf:{'Bénédiction':{db:[1,2,3]}}}},{n:'Armure de foi',e:{ca:[0,1,1],dr:[0,0,1]}},{n:'Marteau spirituel',ab:'marteau'}])],
 mage:[TB('Évocation','Feu et destruction.',[
   {n:'Feu intense',e:{abd:{'Boule de feu':2}}},{n:'Projectiles supplémentaires',e:{abx:{'Projectiles magiques':[0,1,1]},abd:{'Projectiles magiques':[1,1,2]}}},
   {n:'Pyromancie',e:{chg:{'Boule de feu':[0,0,1]},abd:{'Rayon ardent':[1,2,3]}}},{n:'Maîtrise élémentaire',e:{dc:[0,1,1],abd:{'Boule de feu':[1,1,2]}}},{n:'Météore',ab:'meteore'}]),
  TB('Abjuration','Survivre assez longtemps pour lancer le sort suivant.',[
   {n:'Armure renforcée',e:{abf:{'Armure du mage':{ca:[0,1,1]}},save:1}},{n:'Garde arcanique',e:{dr:[0,1,1],pvl:[0,0,1]}},
   {n:'Constitution',e:{pvl:1}},{n:'Contresort',e:{save:1,ca:[0,0,1]}},{n:"Barrière d'Égide",pow:'egide',e:{dr:1}}]),
  TB('Arcanes',"L'énergie et le temps.",[
   {n:'Esprit vif',e:{mp:3}},{n:'Concentration',e:{mpr:[0,0,1],init:2}},
   {n:'Économie des arcanes',e:{cost:{'Rayon ardent':[0,0,1]},mp:2}},{n:'Savoir interdit',e:{dc:[0,1,1],st:{int:[0,0,1]}}},{n:'Arrêt du temps',ab:'arret'}])],
 sage:[TB('Érudition','Les mots qui frappent.',[
   {n:'Verbe tonnant',e:{abd:{'Verbe de pouvoir':2}}},{n:'Mots anciens',e:{dc:[0,1,1],mp:1}},
   {n:'Mot acéré',e:{abx:{'Mot blessant':[0,0,1]},abd:{'Mot blessant':[0,1,1]}}},{n:'Litanie',e:{chg:{'Verbe de pouvoir':[0,0,1]},abd:{'Verbe de pouvoir':[1,1,2]}}},{n:'Mot de fin',ab:'motfin'}]),
  TB('Guérison','Les mots qui réparent.',[
   {n:'Lumière douce',e:{hb:[10,20,30]}},{n:'Patience',e:{regen:1}},
   {n:'Méditation',e:{mp:3,cost:{'Lumière apaisante':[0,0,1]}}},{n:'Sérénité',e:{save:1,dr:[0,1,1]}},{n:'Renouveau',ab:'renouveau'}]),
  TB('Révélation','Voir avant les autres.',[
   {n:'Regard perçant',e:{atk:[0,1,1],init:1}},{n:'Faiblesses connues',e:{dmg:1}},
   {n:'Prescience',e:{ca:[0,1,1],save:1}},{n:'Esprit stratège',e:{mp:2,mpr:[0,0,1]}},{n:'Révélation totale',ab:'revel'}])],
 moine:[TB('Main ouverte','Le poing comme une arme.',[
   {n:'Poings rapides',e:{abd:{'Déluge de coups':2}}},{n:'Points de pression',e:{dc:[0,1,1],atk:[0,0,1]}},
   {n:'Coups enchaînés',e:{dmg:1}},{n:'Main du maître',e:{crit:[0,0,1],atk:1}},{n:'Paume tremblante',ab:'paume'}]),
  TB('Corps de diamant','Un corps qui ne cède pas.',[
   {n:'Peau de fer',e:{ca:[0,1,1],pvl:[0,0,1]}},{n:'Souffle maîtrisé',e:{regen:1}},
   {n:'Plénitude',e:{hb:[10,20,30],chg:{'Plénitude du corps':[0,0,1]}}},{n:'Corps de diamant',e:{save:1,dr:[0,1,1]}},{n:'Déviation',pow:'riposte',e:{ca:1}}]),
  TB('Vent','Vitesse et souffle.',[
   {n:'Pas du vent',e:{init:3}},{n:'Ki profond',e:{mp:3}},
   {n:'Flux du ki',e:{mpr:[0,0,1],cost:{'Frappe étourdissante':[0,0,1]}}},{n:'Danse du vent',e:{atk:[0,1,1],ls:[2,4,6]}},{n:'Rafale de vent',ab:'rafale'}])],
 barde:[TB('Satire','Les mots qui blessent.',[
   {n:'Langue acérée',e:{abd:{'Moquerie cruelle':1}}},{n:'Rimes cruelles',e:{dc:[0,1,1],mp:1}},
   {n:'Double sens',e:{abx:{'Moquerie cruelle':[0,0,1]},abd:{'Moquerie cruelle':[0,1,1]}}},{n:'Public conquis',e:{mp:2,init:2}},{n:'Cacophonie',ab:'cacophonie'}]),
  TB('Mélodie','La musique qui soigne.',[
   {n:'Voix apaisante',e:{hb:[10,20,30]}},{n:'Refrain',e:{regen:1}},
   {n:'Ballade',e:{cost:{'Chanson de repos':[0,0,1]},mp:2}},{n:'Sérénade',e:{save:1,dr:[0,1,1]}},{n:"Chant de l'aube",ab:'chantaube'}]),
  TB('Lames','Le duelliste derrière le musicien.',[
   {n:'Danse des lames',e:{atk:[0,1,1],init:1}},{n:'Escrime',e:{dmg:1}},
   {n:'Inspiration ardente',e:{abf:{'Inspiration héroïque':{atk:[0,1,1],db:[1,1,2]}}}},{n:'Panache',e:{ca:[0,1,1],crit:[0,0,1]}},{n:'Botte secrète',ab:'botte'}])],
 druide:[TB('Cercle de la lune',"L'ours avant le sage.",[
   {n:'Griffes',e:{abf:{"Forme d'ours":{db:[1,2,3]}}}},{n:'Fourrure épaisse',e:{abf:{"Forme d'ours":{ca:[0,1,1]}},pvl:[0,0,1]}},
   {n:'Bête primitive',e:{chg:{"Forme d'ours":[0,0,1]},regen:[0,1,1]}},{n:'Rage sauvage',e:{abf:{"Forme d'ours":{atk:[1,1,2]}}}},{n:'Prédateur',pow:'soif',e:{regen:1}}]),
  TB('Épines','La forêt qui mord.',[
   {n:'Ronces acérées',e:{abd:{'Ronces':1}}},{n:'Sol hostile',e:{dc:[0,1,1],mp:1}},
   {n:'Fouet acéré',e:{abx:{'Fouet de lianes':[0,0,1]},abd:{'Fouet de lianes':[0,1,1]}}},{n:'Forêt vengeresse',e:{cost:{'Ronces':[0,0,1]},abd:{'Ronces':[0,1,1]}}},{n:'Tempête de la nature',ab:'tempete'}]),
  TB('Croissance','La vie qui repousse.',[
   {n:'Sève',e:{hb:[10,20,30]}},{n:'Racines',e:{regen:1}},
   {n:'Communion',e:{mp:3}},{n:'Écorce',e:{ca:[0,1,1],save:1}},{n:'Floraison',ab:'floraison'}])],
 barbare:[TB('Furie','La rage, encore plus de rage.',[
   {n:'Rage profonde',e:{abf:{'Rage':{db:[1,2,3]}}}},{n:'Témérité',e:{abd:{'Frappe téméraire':2}}},
   {n:'Brutalité',e:{dmg:1}},{n:'Frénésie',e:{abf:{'Rage':{atk:[0,1,1]}},crit:[0,0,1]}},{n:'Coup de colère',ab:'colere'}]),
  TB('Endurance','Encaisser et rester debout.',[
   {n:'Cuir épais',e:{pvl:1}},{n:'Insensible',e:{dr:[0,1,1],save:[0,0,1]}},
   {n:'Récupération',e:{regen:1}},{n:'Indomptable',e:{save:1,ca:[0,0,1]}},{n:'Rage indomptable',pow:'phenix'}]),
  TB('Chef de guerre','Le cri qui fait reculer.',[
   {n:'Voix tonnante',e:{chg:{'Cri de guerre':[0,0,1]},init:1}},{n:'Présence',e:{atk:[0,1,1],mp:1}},
   {n:'Ardeur',e:{mp:2,mpr:[0,0,1]}},{n:'Massacreur',e:{dmg:1}},{n:'Seigneur de guerre',pow:'fureur',e:{ls:3}}])],
 necromancien:[TB('Mort',"L'ombre qui tue.",[
   {n:'Ombre glaciale',e:{abd:{'Trait nécrotique':1}}},{n:'Terreur',e:{dc:[0,1,1],mp:1}},
   {n:'Mort lente',e:{abx:{'Trait nécrotique':[0,0,1]},abd:{'Trait nécrotique':[0,1,1]}}},{n:'Faucheur',e:{abd:{'Drain de vie':[1,2,4]}}},{n:'Doigt de mort',ab:'doigt'}]),
  TB('Armée des morts','Les os obéissent.',[
   {n:'Os solides',e:{abd:{'Squelette serviteur':2}}},{n:'Ossuaire',e:{chg:{'Squelette serviteur':[0,0,1]},cost:{'Squelette serviteur':[0,1,1]}}},
   {n:'Lame rouillée',e:{abd:{'Squelette serviteur':[1,2,3]}}},{n:'Serviteurs fidèles',e:{dr:[0,1,1],pvl:[0,0,1]}},{n:'Armée des morts',ab:'armee'}]),
  TB('Sang','La vie des autres.',[
   {n:'Soif de vie',e:{hb:[10,20,30]}},{n:'Chair morte',e:{pvl:1}},
   {n:'Pacte',e:{mp:3,cost:{'Drain de vie':[0,0,1]}}},{n:'Vampirisme',e:{abd:{'Drain de vie':1},regen:1}},{n:'Seigneur du sang',pow:'soif',e:{regen:1}}])]
};
const talOf=h=>h.tal||{};
const talBr=(h,b)=>[0,1,2,3,4].reduce((s,t)=>s+(talOf(h)[b+''+t]||0),0);
const talSpent=h=>Object.values(talOf(h)).reduce((s,v)=>s+v,0);
const talPts=h=>Math.max(0,(h.lvl-1)-talSpent(h));
const talReq=t=>t*TAL_GATE;
/* tout ce que les talents ajoutent */
function talFx(h){const o={st:{},abd:{},abx:{},chg:{},cost:{},abf:{},pow:{},ab:[],dc:0,hb:0,pvl:0},T=TREES[h.cls];if(!T||!h.tal)return o;
 const add=(dst,k,v)=>{dst[k]=(dst[k]||0)+v};
 for(const[id,r]of Object.entries(h.tal)){if(!r)continue;const nd=T[+id[0]]&&T[+id[0]].t[+id[1]];if(!nd)continue;
  if(nd.pow)o.pow[nd.pow]=1;if(nd.ab)o.ab.push(nd.ab);
  for(const[k,v]of Object.entries(nd.e||{})){
   if(k==='st')for(const[s,x]of Object.entries(v))add(o.st,s,tv(x,r));
   else if(k==='abf')for(const[n,m]of Object.entries(v)){o.abf[n]=o.abf[n]||{};for(const[s,x]of Object.entries(m))add(o.abf[n],s,tv(x,r))}
   else if(['abd','abx','chg','cost'].includes(k))for(const[n,x]of Object.entries(v))add(o[k],n,tv(x,r));
   else add(o,k,tv(v,r))}}
 return o}
const abList=h=>CL[h.cls].ab.concat(h.isH||!h.npc?talFx(h).ab.map(k=>({...TAB[k],l:0,tal:1})):[]);
/* charges des capacités signature (par repos) */
const chgMax=(h,ab)=>2+(h.lvl>=15?1:0)+(talFx(h).chg[ab.n]||0);
const chgLeft=(h,ab)=>Math.max(0,chgMax(h,ab)-((h.chg||{})[ab.n]||0));
const restChg=h=>{h.chg={}};
const respecCost=h=>25*h.lvl*h.lvl;
/* texte d'un talent au rang r */
const TALK={atk:'attaque',dmg:'dégâts',ca:'CA',pv:'PV max',mp:'énergie max',mpr:'énergie par tour',init:'initiative',save:'sauvegardes'};
function talTxt(nd,r){if(nd.ab){const a=TAB[nd.ab];return `Nouvelle capacité : <b>${a.n}</b> — ${a.d}${a.sig?' <i>Capacité signature : charges par repos.</i>':''}${a.c?` ${a.c} én.`:''}`}
 const p=[];if(nd.pow)p.push(`<b>${POW[nd.pow][0]}</b> : ${POW[nd.pow][1]}`);
 for(const[k,v]of Object.entries(nd.e||{})){
  if(k==='st'){for(const[s,x]of Object.entries(v))if(tv(x,r))p.push(`${sg(tv(x,r))} ${STN[s]}`)}
  else if(k==='abd'){for(const[n,x]of Object.entries(v))if(tv(x,r))p.push(`${n} : +${tv(x,r)} dégât${tv(x,r)>1?'s':''}`)}
  else if(k==='abx'){for(const[n,x]of Object.entries(v))if(tv(x,r))p.push(n==='Projectiles magiques'?`+${tv(x,r)} projectile`:`${n} : +${tv(x,r)} dé`)}
  else if(k==='chg'){for(const[n,x]of Object.entries(v))if(tv(x,r))p.push(`${n} : +${tv(x,r)} charge`)}
  else if(k==='cost'){for(const[n,x]of Object.entries(v))if(tv(x,r))p.push(`${n} : −${tv(x,r)} énergie`)}
  else if(k==='abf'){for(const[n,m]of Object.entries(v)){const q=Object.entries(m).filter(([,x])=>tv(x,r)).map(([s,x])=>s==='db'?`+${tv(x,r)} dégâts`:`${sg(tv(x,r))} ${s==='ca'?'CA':'attaque'}`);if(q.length)p.push(`${n} donne aussi ${q.join(' et ')}`)}}
  else{const x=tv(v,r);if(!x)continue;p.push(k==='crit'?'critique élargi d\'un cran':k==='ls'?`vol de vie ${x} %`:k==='regen'?`+${x} PV régénéré${x>1?'s':''} par tour`:k==='dr'?`dégâts reçus −${x}`:k==='dc'?`DD des sorts ${sg(x)}`:k==='hb'?`soins +${x} %`:k==='pvl'?`+${x} PV par niveau`:k==='gold'?`or trouvé +${x} %`:k==='pot'?`potions +${x} %`:`${sg(x)} ${TALK[k]||k}`)}}
 return p.join(' · ')||'—'}
