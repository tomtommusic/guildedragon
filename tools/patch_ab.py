P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
# cantrips
rep("{n:'Projectiles magiques',l:1,c:1,d:'1 à 5 projectiles de 1d4+1, toujours au but.',f:(u,t,c)=>{const k=Math.min(5,1+Math.floor(u.lvl/3));let s=u.bf.aig?2:0;",
    "{n:'Projectiles magiques',l:1,c:0,d:'Sort mineur, gratuit : 2 projectiles de 1d4+1 (un de plus aux niveaux 5, 11, 17 et 24), toujours au but.',f:(u,t,c)=>{const k=cdie(u.lvl)+1+tdx(u,'Projectiles magiques');let s=(u.bf.aig?2:0)+tdb(u,'Projectiles magiques');")
rep("{n:'Armure du mage',once:'arm',l:3,c:2,","{n:'Armure du mage',once:'arm',l:2,c:2,")
rep("{n:'Boule de feu',l:5,c:4,aoe:1,","{n:'Rayon ardent',l:3,c:3,d:'(2 + niveau/4)d6 + INT de feu sur un ennemi, sauvegarde pour moitié.',f:(u,t,c)=>spell(u,t,c,'Rayon ardent',[2+Math.floor(u.lvl/4),6],mod(u.st.int),1)},\n  {n:'Boule de feu',l:5,c:4,sig:1,aoe:1,")
rep("{n:'Flamme sacrée',l:1,c:1,d:'Feu divin : 1d6 + SAG (+1d6 tous les 4 niveaux), sauvegarde pour moitié.',f:(u,t,c)=>spell(u,t,c,'Flamme sacrée',[1+Math.floor(u.lvl/4),6],mod(u.st.sag),1)}",
    "{n:'Flamme sacrée',l:1,c:0,d:'Sort mineur, gratuit : 1d8 + SAG de feu divin (un dé de plus aux niveaux 5, 11, 17 et 24), sauvegarde pour moitié.',f:(u,t,c)=>spell(u,t,c,'Flamme sacrée',[cdie(u.lvl),8],mod(u.st.sag),1)}")
rep("{n:'Moquerie cruelle',l:1,c:1,d:\"Dégâts psychiques 1d4 + CHA (+1d4 tous les 4 niveaux) ; l'ennemi a −1 à l'attaque.\",f:(u,t,c)=>{spell(u,t,c,'Moquerie cruelle',[1+Math.floor(u.lvl/4),4],mod(u.st.cha),1);",
    "{n:'Moquerie cruelle',l:1,c:0,d:\"Sort mineur, gratuit : 1d6 + CHA psychiques (un dé de plus aux niveaux 5, 11, 17 et 24), sauvegarde pour moitié ; l'ennemi a −1 à l'attaque.\",f:(u,t,c)=>{spell(u,t,c,'Moquerie cruelle',[cdie(u.lvl),6],mod(u.st.cha),1);")
rep("{n:'Trait nécrotique',l:1,c:1,d:'Énergie de mort : 1d6 + INT (+1d6 tous les 4 niveaux), sauvegarde pour moitié.',f:(u,t,c)=>spell(u,t,c,'Trait nécrotique',[1+Math.floor(u.lvl/4),6],mod(u.st.int),1)}",
    "{n:'Trait nécrotique',l:1,c:0,d:'Sort mineur, gratuit : 1d8 + INT d\\'énergie de mort (un dé de plus aux niveaux 5, 11, 17 et 24), sauvegarde pour moitié.',f:(u,t,c)=>spell(u,t,c,'Trait nécrotique',[cdie(u.lvl),8],mod(u.st.int),1)}")
# sage
rep("  {n:'Parole de savoir',l:1,c:2,","  {n:'Mot blessant',l:1,c:0,d:'Sort mineur, gratuit : 1d8 + INT (un dé de plus aux niveaux 5, 11, 17 et 24), sauvegarde pour moitié.',f:(u,t,c)=>spell(u,t,c,'Mot blessant',[cdie(u.lvl),8],mod(u.st.int),1)},\n  {n:'Parole de savoir',l:2,c:2,")
rep("{n:'Verbe de pouvoir',l:5,c:4,d:","{n:'Verbe de pouvoir',l:5,c:4,sig:1,d:")
# druide
rep("  {n:'Ronces',l:1,c:2,aoe:1,","  {n:'Fouet de lianes',l:1,c:0,d:'Sort mineur, gratuit : 1d8 + SAG (un dé de plus aux niveaux 5, 11, 17 et 24), sauvegarde pour moitié.',f:(u,t,c)=>spell(u,t,c,'Fouet de lianes',[cdie(u.lvl),8],mod(u.st.sag),1)},\n  {n:'Ronces',l:2,c:3,aoe:1,")
rep("{n:\"Forme d'ours\",once:'ours',l:5,c:4,","{n:\"Forme d'ours\",once:'ours',l:5,c:4,sig:1,")
# signatures
rep("{n:\"Tourbillon d'acier\",l:7,c:4,aoe:1,","{n:\"Tourbillon d'acier\",l:7,c:4,sig:1,aoe:1,")
rep("{n:'Imposition des mains',l:2,c:3,h:1,","{n:'Imposition des mains',l:2,c:3,sig:1,h:1,")
rep("{n:'Compagnon loup',l:6,c:4,","{n:'Compagnon loup',l:6,c:4,sig:1,")
rep("dmg:[2,6],db:Math.floor(u.lvl/2),bf:{}};swing(w,t,c,{ab:\"Compagnon loup\"","dmg:[2,6],db:Math.floor(u.lvl/2)+tdb(u,'Compagnon loup'),bf:{}};swing(w,t,c,{ab:\"Compagnon loup\"")
rep("{n:'Plénitude du corps',l:6,c:3,h:1,","{n:'Plénitude du corps',l:6,c:3,sig:1,h:1,")
rep("{n:'Cri de guerre',l:6,c:3,aoe:1,","{n:'Cri de guerre',l:6,c:3,sig:1,aoe:1,")
rep("{n:'Squelette serviteur',l:6,c:4,","{n:'Squelette serviteur',l:6,c:4,sig:1,")
rep("dmg:[2,8],db:Math.floor(u.lvl/2),bf:{}};swing(w,t,c,{ab:\"Squelette serviteur\"","dmg:[2,8],db:Math.floor(u.lvl/2)+tdb(u,'Squelette serviteur'),bf:{}};swing(w,t,c,{ab:\"Squelette serviteur\"")
# drain
rep("x=Math.max(1,Math.round((d(1+Math.floor(u.lvl/4),6)+(u.bf.aig?2:0))*mu))","x=Math.max(1,Math.round((d(1+Math.floor(u.lvl/4),6)+tdb(u,'Drain de vie')+(u.bf.aig?2:0))*mu))")
# rodeur second arrow counts talents
rep("swing(u,t2,c,{atk:-2,verb:t2===t?","swing(u,t2,c,{atk:-2,abk:'Tir double',verb:t2===t?")
# texts
rep("'Verbe de pouvoir':\"prononce un mot ancien qui frappe {t} comme un coup de tonnerre\",","'Verbe de pouvoir':\"prononce un mot ancien qui frappe {t} comme un coup de tonnerre\",'Rayon ardent':\"projette un rayon de feu blanc sur {t}\",'Mot blessant':\"prononce un mot qui entaille l'esprit de {t}\",'Fouet de lianes':\"fait claquer un fouet de lianes épineuses sur {t}\",\"Lumière de l'aube\":\"fait se lever une aube aveuglante sur {t}\",'Colonne de lumière':\"fait tomber une colonne de lumière sur {t}\",'Météore':\"fait s'écraser un météore enflammé sur {t}\",'Mot de fin':\"prononce un mot terrible devant {t}\",'Cacophonie':\"joue un accord si faux qu'il déchire les tympans de {t}\",'Tempête de la nature':\"déchaîne vent, grêle et épines sur {t}\",'Doigt de mort':\"pointe un doigt vers {t} ; sa chair se flétrit\",")
rep("const SPDT={'Flamme sacrée':'sacré',","const SPDT={'Rayon ardent':'feu','Météore':'feu',\"Lumière de l'aube\":'sacré','Colonne de lumière':'sacré','Doigt de mort':'ombre','Fouet de lianes':'nature','Tempête de la nature':'nature','Cacophonie':'psy','Mot blessant':'arcane','Mot de fin':'arcane','Flamme sacrée':'sacré',")
# SH
rep("'Soins':u=>`+${1+ff(u.lvl/4)}d8${pl(mm(u,'sag')+u.lvl)} PV`,'Flamme sacrée':u=>`${1+ff(u.lvl/4)}d6${pl(mm(u,'sag'))} · sauv. ½`,",
    "'Soins':u=>`+${1+ff(u.lvl/4)}d8${pl(mm(u,'sag')+u.lvl)} PV`,'Flamme sacrée':u=>`${cdie(u.lvl)+tdx(u,'Flamme sacrée')}d8${pl(mm(u,'sag')+tdb(u,'Flamme sacrée'))} · sauv. ½`,")
rep("'Projectiles magiques':u=>`${Math.min(5,1+ff(u.lvl/3))} × 1d4+1 · touche toujours`,",
    "'Projectiles magiques':u=>`${cdie(u.lvl)+1+tdx(u,'Projectiles magiques')} × 1d4+1 · touche toujours`,'Rayon ardent':u=>`${2+ff(u.lvl/4)}d6${pl(mm(u,'int')+tdb(u,'Rayon ardent'))} · sauv. ½`,'Mot blessant':u=>`${cdie(u.lvl)+tdx(u,'Mot blessant')}d8${pl(mm(u,'int')+tdb(u,'Mot blessant'))} · sauv. ½`,'Fouet de lianes':u=>`${cdie(u.lvl)+tdx(u,'Fouet de lianes')}d8${pl(mm(u,'sag')+tdb(u,'Fouet de lianes'))} · sauv. ½`,")
rep("'Moquerie cruelle':u=>`${1+ff(u.lvl/4)}d4${pl(mm(u,'cha'))} · ennemi −1 att.`,","'Moquerie cruelle':u=>`${cdie(u.lvl)+tdx(u,'Moquerie cruelle')}d6${pl(mm(u,'cha')+tdb(u,'Moquerie cruelle'))} · ennemi −1 att.`,")
rep("'Trait nécrotique':u=>`${1+ff(u.lvl/4)}d6${pl(mm(u,'int'))} · sauv. ½`,","'Trait nécrotique':u=>`${cdie(u.lvl)+tdx(u,'Trait nécrotique')}d8${pl(mm(u,'int')+tdb(u,'Trait nécrotique'))} · sauv. ½`,")
open(P,'w').write(s);print('ok')
