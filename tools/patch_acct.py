# Changement de compte : la partie locale appartient au compte ; déconnexion = sauvegarde puis appareil vidé
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
rep("async function cloudPush(){if(!AU||!S||!S.hero)return;try{const tk=await auToken();S._t=S._t||Date.now();",
    "const freshS=()=>({hero:null,npcs:[],news:[],forum:[],tid:10,drift:Date.now()});\n/* force : envoie aussi une partie sans héros (héros abandonné) */\nasync function cloudPush(force){if(!AU||!S||(!S.hero&&!force))return;try{const tk=await auToken();S._t=S._t||Date.now();S._uid=AU.uid;")
rep("'resolution=merge-duplicates,return=minimal'},body:JSON.stringify({user_id:AU.uid,pseudo:AU.pseudo,data:S,updated_at:new Date().toISOString()})});cloudAt=Date.now();cloudErr=''}catch(e){cloudErr=frErr(e)}}",
    "'resolution=merge-duplicates,return=minimal'},body:JSON.stringify({user_id:AU.uid,pseudo:AU.pseudo,data:S,updated_at:new Date().toISOString()})});cloudAt=Date.now();cloudErr='';return true}catch(e){cloudErr=frErr(e);return false}}")
# synchro : une partie locale d'un autre compte n'est jamais envoyée ici
rep("async function cloudSync(ask){const c=await cloudPull();if(!c){if(S.hero)await cloudPush();return 'Aucune partie en ligne : celle de cet appareil a été envoyée.'}",
    "async function cloudSync(ask){const c=await cloudPull();\n if(S._uid&&S._uid!==AU.uid){S=c&&c.data?c.data:freshS();C=null;save(true);load();view=S.hero?'accueil':'creation';return S.hero?`Partie en ligne chargée : ${hDesc(S)}.`:'Ce compte n\\'a pas encore de héros : crée-le !'}\n if(!c){if(S.hero)await cloudPush();return S.hero?'Aucune partie en ligne : celle de cet appareil a été envoyée.':'Ce compte n\\'a pas encore de héros : crée-le !'}")
# une partie en ligne « sans héros » (héros abandonné) remplace bien la locale vide
# création de compte : ne pas donner le héros d'un autre compte
rep("if(kind==='up'){const j=await sbFetch('/auth/v1/signup',{method:'POST',body:JSON.stringify({email:pMail(p),password:w,data:{pseudo:p}})});",
    "if(kind==='up'){const j=await sbFetch('/auth/v1/signup',{method:'POST',body:JSON.stringify({email:pMail(p),password:w,data:{pseudo:p}})});if(j&&j.user&&S._uid&&S._uid!==j.user.id){S=freshS();C=null;save(true);load();view='creation'}")
# déconnexion
rep("acout:()=>{if(!confirm('Te déconnecter ? Ta partie reste sur cet appareil.'))return;AU=null;auSave();acctMsg='Déconnecté.';cloudAt=0;render()}",
    "acout:async()=>{if(!confirm(\"Te déconnecter ? Ta partie est d'abord sauvegardée en ligne, puis retirée de cet appareil. Tu la retrouveras en te reconnectant, et un autre compte pourra jouer ici.\"))return;acctBusy=true;acctMsg='Sauvegarde en ligne…';render();clearTimeout(cloudTimer);cloudTimer=null;\n if(S.hero&&!(await cloudPush())){acctBusy=false;acctMsg='La sauvegarde en ligne a échoué, alors je ne t\\'ai pas déconnecté (ta partie aurait pu être perdue). '+cloudErr;render();return}\n AU=null;auSave();S=freshS();C=null;save(true);load();acctBusy=false;acctMsg='Déconnecté. Ta partie est en ligne : reconnecte-toi pour la retrouver.';cloudAt=0;view='creation';render()}")
# renoncer au héros : la décision est aussi envoyée en ligne
rep("delyes:()=>{news(`${S.hero.name} a quitté le royaume.`);S.hero=null;CR.name='';save();go('accueil')}",
    "delyes:()=>{news(`${S.hero.name} a quitté le royaume.`);S.hero=null;CR.name='';save();if(AU)cloudPush(true);go('accueil')}")
open(P,'w').write(s);print('ok')
