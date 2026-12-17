# Page de connexion obligatoire (sauf dans l'aperçu de Claude, où le serveur des comptes est inaccessible)
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
js=r"""/* connexion obligatoire sur le vrai site ; l'aperçu de Claude (et les fichiers locaux) restent jouables sans compte */
const GATE=/[?&]gate=1/.test(location.search)||(/^https?:/.test(location.protocol)&&!/claude|anthropic|usercontent|localhost|127\.0\.0\.1/.test(location.hostname));
V.connexion=()=>`<div class="gatebox"><img src="apple-touch-icon.png" alt="" class="gatelogo"><h2>La Guilde du Dragon</h2><p class="dim">Connecte-toi pour entrer dans le royaume. Ta partie est liée à ton compte : tu la retrouves sur n'importe quel appareil, et chaque compte a son propre héros.</p>${S.hero&&!S._uid?`<p class="small">Un héros sans compte est déjà sur cet appareil (${hDesc(S)}). Il sera relié au compte que tu crées ou auquel tu te connectes.</p>`:''}${acctBox()}</div>`;
V.compte=()=>"""
rep("V.compte=()=>",js)
rep(" if(!S.hero&&view!=='creation'&&view!=='intro')view=S.seen?'accueil':'intro';",
    " if(!S.hero&&view!=='creation'&&view!=='intro'&&view!=='connexion')view=S.seen?'accueil':'intro';\n const gated=GATE&&!AU;if(gated)view='connexion';else if(view==='connexion')view=S.hero?'accueil':S.seen?'accueil':'intro';document.body.classList.toggle('gate',gated);")
rep("$('#mnav').innerHTML=S.hero&&!fc&&view!=='creation'&&view!=='intro'?mnavHtml():'';",
    "$('#mnav').innerHTML=S.hero&&!fc&&!gated&&view!=='creation'&&view!=='intro'?mnavHtml():'';")
# après une connexion réussie depuis la page de connexion, entrer dans le jeu
rep("else{const j=await sbFetch('/auth/v1/token?grant_type=password',{method:'POST',body:JSON.stringify({email:pMail(p),password:w})});auSet(j,p);acctMsg=await cloudSync(true)}}",
    "else{const j=await sbFetch('/auth/v1/token?grant_type=password',{method:'POST',body:JSON.stringify({email:pMail(p),password:w})});auSet(j,p);acctMsg=await cloudSync(true)}if(view==='connexion')view=S.hero?'accueil':S.seen?'creation':'intro'}")
css="""
body.gate #side,body.gate #acts,body.gate #chip{display:none!important}
body.gate .wrap{display:block;max-width:560px;margin:0 auto}
.gatebox{text-align:center}.gatebox .note{text-align:left}.gatelogo{width:120px;height:120px;border-radius:50%;box-shadow:0 0 0 3px #8c6a2c,0 8px 24px #0006;margin:4px auto 6px;display:block}
"""
i=s.index('</style>');s=s[:i]+css+s[i:]
open(P,'w').write(s);print('ok')
