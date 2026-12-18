# Forum : barre de mise en forme, correcteur (LanguageTool), plume soignée, portraits ; quête du Codex « écrire au forum »
import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)

# 1) mise en forme : **gras**, __souligné__, *italique / action*
rep("const fmt=t=>esc(t).replace(/\\*(.+?)\\*/g,'<i>$1</i>').replace(/\\n/g,'<br>');",
    "const fmt=t=>esc(t).replace(/\\*\\*(.+?)\\*\\*/g,'<b>$1</b>').replace(/__(.+?)__/g,'<u>$1</u>').replace(/\\*(.+?)\\*/g,'<i>$1</i>').replace(/\\n/g,'<br>');")

# 2) portraits + plume dans les messages
rep("function postHtml(p){const a=author(p.who);return `<div class=\"post\"><div class=\"pa\">${avSvg(a.av,40)}<div>",
    "function postHtml(p){const a=author(p.who),por=p.who==='@h'&&S.hero?heroPor(S.hero):null;return `<div class=\"post\"><div class=\"pa\">${por?`<img class=\"ppor\" src=\"${esc(por)}\" alt=\"\">`:avSvg(a.av,40)}<div>")
rep("<div class=\"pb\"><div class=\"ts\">${when(p.ts)}</div>${fmt(p.t)}</div></div>`}",
    "<div class=\"pb\"><div class=\"ts\">${when(p.ts)}${p.ok?' · <span class=\"plume\" title=\"Relu par le correcteur, aucune faute trouvée\">✒ Plume soignée</span>':''}</div>${fmt(p.t)}</div></div>`}")

# 3) éditeur commun + correcteur
js=r"""/* --- éditeur du forum : mise en forme et correcteur (LanguageTool, gratuit, sans clé) --- */
let LT=null,ltBusy=false,ltPend=null;
const edBar=()=>`<div class="edbar" role="toolbar" aria-label="Mise en forme"><button type="button" data-a="edfmt" data-v="**" title="Gras"><b>G</b></button><button type="button" data-a="edfmt" data-v="*" title="Italique (action)"><i>I</i></button><button type="button" data-a="edfmt" data-v="__" title="Souligné"><u>S</u></button><span class="edsep"></span><button type="button" data-a="ltcheck" ${ltBusy?'disabled':''}>✒ Vérifier mon texte</button></div>`;
const edArea=(ph,rows)=>`${edBar()}<textarea id="msg" rows="${rows||5}" spellcheck="true" lang="fr" placeholder="${esc(ph)}">${esc(draft)}</textarea><div id="ltp">${ltPanel()}</div><p class="edtip">À la taverne, on soigne sa plume. Le correcteur relit ton message avant de l'afficher. Un message sans faute porte la marque « ✒ Plume soignée ».</p>`;
function ltNames(){const n=new Set(['Brumefosse','Aurvandel','Sombrécaille','Ysmaël','Haute-Lande','Codex','Éveillé','Éveillés','Borin','Oswin','Rikkit','Grishnak','Anselme','Nyssa','Ysolde','Mordecai','Grimbald','HRP','Abîme','Guilde']);
 if(S.hero)S.hero.name.split(/[\s-]+/).forEach(w=>n.add(w));Object.keys(MON).forEach(m=>m.split(/[\s']+/).forEach(w=>n.add(w)));return n}
function ltPanel(){if(ltBusy)return '<div class="ltbox">Le correcteur relit ton texte…</div>';if(!LT)return '';
 if(LT.err)return `<div class="ltbox">Le correcteur n'est pas joignable pour l'instant (${esc(LT.err)}). Relis-toi bien !${ltPend?` <button data-a="pubforce">Publier</button>`:''}</div>`;
 if(!LT.m.length)return `<div class="ltbox ltok">✒ Aucune faute trouvée. Belle plume !</div>`;
 return `<div class="ltbox"><b>${LT.m.length} faute${LT.m.length>1?'s':''} possible${LT.m.length>1?'s':''}.</b> Touche une suggestion pour corriger.${LT.m.map((m,i)=>{const t=LT.t,a=Math.max(0,m.offset-25),b=Math.min(t.length,m.offset+m.length+25);
  return `<div class="ltm"><div class="ltc">${a?'…':''}${esc(t.slice(a,m.offset))}<mark>${esc(t.substr(m.offset,m.length))||'␣'}</mark>${esc(t.slice(m.offset+m.length,b))}${b<t.length?'…':''}</div><div class="small">${esc(m.message)}</div>${m.replacements.length?`<div class="ltr">${m.replacements.slice(0,4).map((r,j)=>`<button data-a="ltfix" data-v="${i}:${j}">${esc(r.value)||'(supprimer)'}</button>`).join('')}</div>`:''}</div>`}).join('')}
  ${ltPend?`<div class="row" style="margin-top:8px"><button data-a="ltpost">Je corrige</button><button data-a="pubforce">Publier quand même</button></div><p class="small" style="margin:6px 0 0">Publié avec des fautes, le message ne porte pas la plume et ne compte pas pour la quête du Codex.</p>`:''}</div>`}
function ltRedraw(){const p=$('#ltp');if(p)p.innerHTML=ltPanel();document.querySelectorAll('[data-a="ltcheck"]').forEach(b=>b.disabled=ltBusy)}
async function ltRun(){const t=draft;if(!t.trim())return null;ltBusy=true;ltRedraw();
 try{const masked=t.replace(/\*\*|__|\*/g,m=>' '.repeat(m.length));const body=new URLSearchParams({text:masked,language:'fr',disabledRules:'WHITESPACE_RULE,FRENCH_WHITESPACE,COMMA_PARENTHESIS_WHITESPACE'});
  const r=await fetch('https://api.languagetool.org/v2/check',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body});if(!r.ok)throw new Error('erreur '+r.status);
  const j=await r.json(),names=ltNames();const m=(j.matches||[]).filter(x=>{const w=t.substr(x.offset,x.length);return !(/^[A-ZÀ-Ý]/.test(w)&&names.has(w))&&w.trim()!==''||(x.replacements||[]).length});
  LT={t,m}}catch(e){LT={t,m:[],err:/fetch|network|Failed/i.test(String(e))?'pas de connexion':String(e.message||e)}}
 ltBusy=false;ltRedraw();return LT}
function ltApply(i,j){if(!LT||LT.t!==draft)return;const m=LT.m[i],r=m&&m.replacements[j];if(!r)return;const d=r.value.length-m.length;
 draft=draft.slice(0,m.offset)+r.value+draft.slice(m.offset+m.length);LT.t=draft;LT.m.splice(i,1);LT.m.forEach(x=>{if(x.offset>m.offset)x.offset+=d});const ta=$('#msg');if(ta)ta.value=draft;ltRedraw()}
const wordsOf=t=>(t.replace(/\*\*|__|\*/g,' ').match(/[A-Za-zÀ-ÿ'’-]+/g)||[]).length;
/* publication : le correcteur passe d'abord ; sans faute = plume, et compte pour la quête du Codex */
async function pubGate(kind,force){if(!draft.trim())return;if(kind==='new'&&!dtitle.trim())return;
 let ok=false;if(!force){const r=(LT&&LT.t===draft&&!LT.err)?LT:await ltRun();if(r&&!r.err&&r.m.length){ltPend=kind;ltRedraw();return}ok=!!(r&&!r.err)}
 ltPend=null;const post={who:'@h',t:draft.trim(),ts:Date.now()};if(ok)post.ok=1;const h=S.hero;
 if(ok){h.plume=(h.plume||0)+1;h.titles=h.titles||[];for(const [n,tt] of [[5,'Plume soignée'],[25,'Fine plume'],[100,'Barde du Dragon Ivre']])if(h.plume>=n&&!h.titles.includes(tt)){h.titles.push(tt);news(`${h.name} reçoit le titre « ${tt} » pour la qualité de sa plume.`)}}
 const q=dly();if((ok||(LT&&LT.err))&&wordsOf(post.t)>=30&&dgoal().f)q.f=(q.f||0)+1;
 if(kind==='new'){const th={id:S.tid++,board:S.board||'taverne',title:dtitle.trim(),posts:[post]};S.forum.push(th);S.cur=th.id;dtitle='';view='thread'}
 else{const th=S.forum.find(x=>x.id===S.cur);th.posts.push(post)}
 draft='';LT=null;save();render()}
let invSel=null;"""
rep("let invSel=null;",js)
# formulaires
rep("""<label class="small" for="msg" style="margin-top:8px;display:block">Message</label><textarea id="msg" rows="4" placeholder="Écris en roleplay. Mets les actions entre astérisques : *${esc(h.name)} pousse la porte de la taverne.*">${esc(draft)}</textarea>""",
    """<label class="small" for="msg" style="margin-top:8px;display:block">Message</label>${edArea(`Écris en roleplay. Les actions se mettent en italique : *${h.name} pousse la porte de la taverne.*`)}""")
rep("""<h3>Répondre</h3><textarea id="msg" rows="4" placeholder="*Ton personnage s'approche…*">${esc(draft)}</textarea><div class="row" style="margin-top:8px"><button class="main" data-a="reply">Répondre</button><span class="dim small">Astuce : *entre astérisques* = action en italique. Préfixe « HRP : » pour parler hors du jeu.</span></div>""",
    """<h3>Répondre</h3>${edArea(`*${S.hero.name} s'approche du comptoir…*`)}<div class="row" style="margin-top:8px"><button class="main" data-a="reply">Répondre</button><span class="dim small">Italique = action de ton personnage. Commence par « HRP : » pour parler hors du jeu.</span></div>""")
# actions
rep(" newthread:()=>{const t=dtitle.trim(),m=draft.trim();if(!t||!m)return;"," newthread:()=>pubGate('new'),\n _oldnew:()=>{const t=dtitle.trim(),m=draft.trim();if(!t||!m)return;")
rep(" reply:()=>{const m=draft.trim();if(!m)return;"," reply:()=>pubGate('reply'),\n edfmt:v=>{const ta=$('#msg');if(!ta)return;const a=ta.selectionStart,b=ta.selectionEnd,sel=ta.value.slice(a,b)||'texte';ta.value=ta.value.slice(0,a)+v+sel+v+ta.value.slice(b);draft=ta.value;ta.focus();ta.setSelectionRange(a+v.length,a+v.length+sel.length)},\n ltcheck:()=>{ltPend=null;ltRun()},\n ltfix:v=>{const [i,j]=v.split(':').map(Number);ltApply(i,j)},\n ltpost:()=>{ltPend=null;ltRedraw();const ta=$('#msg');if(ta)ta.focus()},\n pubforce:()=>{const k=ltPend||'reply';pubGate(k,true)},\n _oldreply:()=>{const m=draft.trim();if(!m)return;")
# le texte change : l'ancienne vérification n'est plus valable
rep("if(e.target.id==='msg')draft=e.target.value;","if(e.target.id==='msg'){draft=e.target.value;if(LT&&!ltBusy&&LT.t!==draft){LT=null;ltPend=null;ltRedraw()}}")
# changer de sujet/forum remet le correcteur à zéro
rep(" board:v=>{S.board=v;draft='';"," board:v=>{S.board=v;draft='';LT=null;ltPend=null;")
rep(" thread:v=>{S.cur=+v;draft='';"," thread:v=>{S.cur=+v;draft='';LT=null;ltPend=null;")

# 4) quête du Codex : certains jours, écrire au forum
rep("const DGOAL={k:[8,'Vaincre des monstres'],d:[1,\"Remporter un duel d'arène\"],g:[1,'Fermer une brèche']};",
    "const DGOAL={k:[8,'Vaincre des monstres'],d:[1,\"Remporter un duel d'arène\"],g:[1,'Fermer une brèche']};\n/* environ 2 jours sur 7 : le duel est remplacé par un message roleplay au forum (30 mots, sans faute) */\nconst dayN=()=>{const t=today();let x=0;for(const c of t)x=(x*31+c.charCodeAt(0))>>>0;return x};\nconst dgoal=()=>dayN()%7<2?{k:DGOAL.k,f:[1,'Écrire un message roleplay au forum (30 mots, sans faute)'],g:DGOAL.g}:DGOAL;")
rep("all=Object.keys(DGOAL).every(k=>q[k]>=DGOAL[k][0])","all=Object.keys(dgoal()).every(k=>(q[k]||0)>=dgoal()[k][0])")
rep("${Object.entries(DGOAL).map(([k,[n,l]])=>`<div class=\"lbl\" style=\"color:#cfe6ff;margin-top:6px\"><span>${l}</span><span>${Math.min(q[k],n)} / ${n}</span></div><div class=\"bar\"><i style=\"width:${Math.min(100,q[k]/n*100)}%;background:#6cb8ff\"></i></div>`).join('')}",
    "${Object.entries(dgoal()).map(([k,[n,l]])=>`<div class=\"lbl\" style=\"color:#cfe6ff;margin-top:6px\"><span>${k==='f'?`<button class=\"cxlink\" data-a=\"nav\" data-v=\"taverne\">${l}</button>`:l}</span><span>${Math.min(q[k]||0,n)} / ${n}</span></div><div class=\"bar\"><i style=\"width:${Math.min(100,(q[k]||0)/n*100)}%;background:#6cb8ff\"></i></div>`).join('')}")

css="""
.post .ppor{width:100%;max-width:140px;aspect-ratio:3/4;object-fit:cover;object-position:50% 12%;border-radius:4px;border:2px solid #8f6d36;display:block;margin:0 0 8px}
.post .pa{display:block}
.plume{font-weight:700;color:#5a3d10}
.edbar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:0 0 6px}.edbar button{min-width:44px;min-height:40px;padding:4px 10px;margin:0;font-size:17px}
.edsep{flex:1}
.edtip{font-size:13px;color:var(--dim);margin:6px 0 0}
.ltbox{margin-top:8px;padding:10px 12px;border:1px solid var(--line);border-left:4px solid #8f6d36;border-radius:6px;background:#fffaf0;font-size:15px}
.ltbox.ltok{border-left-color:#3f7a2a}
.ltm{margin-top:8px;padding-top:8px;border-top:1px dashed var(--line)}.ltc{font-size:15px}.ltc mark{background:#ffe08a;color:#000;text-decoration:underline wavy #a02a1e;text-underline-offset:3px;font-weight:700;padding:0 2px}
.ltr{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.ltr button{margin:0;min-height:36px;padding:4px 10px}
.cxlink{background:none;border:0;padding:0;margin:0;min-height:0;color:inherit;text-decoration:underline;font:inherit;text-align:left;cursor:pointer}
@media(max-width:560px){.post .pa{display:flex}.post .ppor{width:64px;max-width:64px;margin:0}}
"""
k=s.index('</style>');s=s[:k]+css+s[k:]
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 05h10'",s)
open(P,'w').write(s);print('ok')
