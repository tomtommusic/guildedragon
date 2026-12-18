import re
P='/home/claude/guildedragon/index.html';s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
# --- en-tête : portrait fondu, fanion, identité centrée, médaillon à lauriers, rubans PV/énergie
i=s.index('<div class="fshead">');j=s.index('<div class="fsstats">',i)
s=s[:i]+r'''<div class="fshead"><div class="fspor"><img src="${esc(heroPor(h))}" alt="Portrait de ${esc(h.name)}"></div>
  <div class="fspen" aria-hidden="true"><svg viewBox="0 0 70 120" width="70" height="120"><path d="M6 6h58" stroke="#8a6420" stroke-width="4" stroke-linecap="round"/><circle cx="6" cy="6" r="4" fill="#c9a24f"/><circle cx="64" cy="6" r="4" fill="#c9a24f"/><path d="M10 9h50v96l-25-15-25 15z" fill="${AVC[h.av.c]}" stroke="#c9a24f" stroke-width="2.5"/><path d="M15 14h40v80l-20-12-20 12z" fill="none" stroke="#e9c77a" stroke-width="1" opacity=".7"/><text x="35" y="58" text-anchor="middle" font-size="30" fill="#f3e3bf" style="font-variant-emoji:text">${AV[h.av.g]}</text></svg></div>
  <div class="fsid"><h2>${esc(h.name)}</h2>${T.length?`<div class="fstit">✦ ${esc(T[T.length-1])}</div>`:''}<div class="fsline">${raceN(h)} ${clsN(h).toLowerCase()} de niveau ${h.lvl}</div>${h.guild?`<div class="fsguild">❦ ${GU[h.guild].n}</div>`:''}${T.length>1?`<details class="fstits"><summary>${T.length} titres</summary>${T.map(t=>`<span>✦ ${esc(t)}</span>`).join('')}</details>`:''}</div>
  <div class="fslvl"><svg viewBox="0 0 120 120" aria-hidden="true"><g fill="none" stroke="#a8822f" stroke-width="2.2">${Array.from({length:9},(_,k)=>{const a=(200+k*15)*Math.PI/180,b=(340-k*15)*Math.PI/180,x1=60+48*Math.cos(a),y1=60+48*Math.sin(a),x2=60+48*Math.cos(b),y2=60+48*Math.sin(b);return `<ellipse cx="${x1.toFixed(1)}" cy="${y1.toFixed(1)}" rx="7" ry="3.2" transform="rotate(${(200+k*15+90)} ${x1.toFixed(1)} ${y1.toFixed(1)})" fill="#d9b860"/><ellipse cx="${x2.toFixed(1)}" cy="${y2.toFixed(1)}" rx="7" ry="3.2" transform="rotate(${(340-k*15+90)} ${x2.toFixed(1)} ${y2.toFixed(1)})" fill="#d9b860"/>`}).join('')}</g><circle cx="60" cy="60" r="38" fill="#fbf3df" stroke="#a8822f" stroke-width="3"/><circle cx="60" cy="60" r="33" fill="none" stroke="#c9a24f" stroke-width="1"/><path d="M60 4l4 12-4 4-4-4zM60 116l4-12-4-4-4 4z" fill="#a8822f"/></svg><small>NIVEAU</small><b>${h.lvl}</b></div>
  <div class="fsbars">${bar('PV',h.hp,mh,'hp',SKI.heart)}${bar('Énergie',h.mp,mm,'mp',SKI.bolt)}</div>
  <p class="fscodex">${h.pts?`<b>${h.pts} point${h.pts>1?'s':''} à dépenser</b> : ajoute-les à tes caractéristiques${h.pts>=2?' ou prends un don':''}.`:`Tous les 4 niveaux, le Codex t'offre 2 points de caractéristique ou un don. <b>Prochain choix au niveau ${nx}.</b>`}</p></div>
 '''+s[j:]
# tuiles : icône à côté du libellé, gros chiffre, ligne mod/base
rep('<div class="fsst"><div class="fsst1">${sv(SICON[k],30)}<span>${STN[k]}</span></div>','<div class="fsst"><span class="fssti">${sv(SICON[k],40)}</span><span class="fsstl">${STN[k]}</span>')
rep("<small>${sg(mod(e[k]))}${e[k]!==h.stats[k]?` · base ${h.stats[k]}`:''}</small>","<small>${sg(mod(e[k]))}${e[k]!==h.stats[k]?` base ${h.stats[k]}`:''}</small>")
# CA en écusson
rep('<div class="fsca">${tip(`<small>CA</small><b>${CA(h)}</b>`,why(h,\'ca\'))}</div>','<div class="fsca"><svg viewBox="0 0 80 92" aria-hidden="true"><path d="M40 3l34 10v28c0 24-16 40-34 48C22 81 6 65 6 41V13z" fill="#f6e7c2" stroke="#a8822f" stroke-width="3.5"/><path d="M40 10l27 8v23c0 19-12 32-27 39-15-7-27-20-27-39V18z" fill="none" stroke="#c9a24f" stroke-width="1.2"/></svg>${tip(`<small>CA</small><b>${CA(h)}</b>`,why(h,\'ca\'))}</div>')
# icônes de capacité colorées
rep('<span class="fsabi">${ci(abIco(a),26)}</span>','<span class="fsabi" style="--g1:${AB_COL[abIco(a)][0]};--g2:${AB_COL[abIco(a)][1]}">${ci(abIco(a),28)}</span>')
rep("V.perso=()=>{","const AB_COL={heal:['#d9772c','#5a2a0e'],star:['#e2a23a','#7a2a1e'],burst:['#4f7be0','#1b1f5e'],swirl:['#9b4fd0','#2e0f45'],sword:['#d24a32','#4a0f0a']};\nV.perso=()=>{")
# barres : ruban
rep("const bar=(l,v,m,cl,ic)=>`<div class=\"fsbar ${cl}\"><span class=\"fsbi\">${sv(ic,20)}</span><b>${l}</b><span class=\"fsbv\">${v} / ${m}</span><i><em style=\"width:${clamp(v/m*100,0,100)}%\"></em></i></div>`;",
    "const bar=(l,v,m,cl,ic)=>`<div class=\"fsbar ${cl}\"><span class=\"fsbi\">${sv(ic,26)}</span><b>${l}</b><span class=\"fsbv\">${v} / ${m}</span><i><em style=\"width:${clamp(v/m*100,0,100)}%\"></em></i></div>`;")
# ---- CSS : remplacer tout le bloc fiche
i=s.index('\n.fsheet{');j=s.index('\n</style><script>new MutationObserver',i)
CSS=r'''
.fsheet{--ink:#2b1d10;--gold:#a8822f;--gold2:#c9a24f;--wine:#7a1f1e;color:var(--ink);background:radial-gradient(ellipse at 30% 0%,#fdf8ea,#f2e4c4 70%);border-radius:12px;padding:0 14px 14px;margin:-4px -4px 0}
.fsheet .tip{border-bottom:none}
.fshead{position:relative;display:grid;grid-template-columns:230px 76px minmax(0,1fr) 120px minmax(210px,300px);grid-template-areas:"por pen id lvl bars" "por pen id lvl codex";align-items:center;column-gap:12px;min-height:200px;margin:0 -14px}
.fspor{grid-area:por;align-self:stretch;margin:0;min-height:210px;-webkit-mask-image:linear-gradient(90deg,#000 55%,transparent),linear-gradient(#000 70%,transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,#000 55%,transparent),linear-gradient(#000 70%,transparent);mask-composite:intersect;border-top-left-radius:12px;overflow:hidden}
.fspor img{width:100%;height:100%;object-fit:cover;object-position:50% 18%;display:block}
.fspen{grid-area:pen;align-self:start;margin-top:4px;filter:drop-shadow(0 3px 3px #0004)}
.fsid{grid-area:id;text-align:center;min-width:0}
.fsid h2{margin:0;font-size:46px;line-height:1.05;font-family:'Cinzel',Georgia,serif;font-weight:700}
.fstit{display:inline-block;margin:4px 0;padding:2px 16px;border:2px solid var(--gold);border-radius:99px;background:linear-gradient(#fff6dd,#f1dca6);color:#4a2f0a;font-weight:700;font-size:16px;white-space:nowrap;max-width:100%;overflow:hidden;text-overflow:ellipsis}
.fsline{font-size:19px}.fsguild{font-style:italic;color:#4a3a22;font-size:17px}
.fstits{margin-top:2px;font-size:13px}.fstits summary{cursor:pointer;color:#7a5410}.fstits span{display:inline-block;margin:3px 4px 0;padding:0 8px;border:1px solid var(--gold2);border-radius:99px;background:#fffaf0}
.fslvl{grid-area:lvl;position:relative;width:120px;height:120px;display:grid;place-items:center;align-content:center}
.fslvl svg{position:absolute;inset:0;width:100%;height:100%}.fslvl small,.fslvl b{position:relative}
.fslvl small{font-size:11px;letter-spacing:.1em;color:#4a2f0a;font-weight:700}.fslvl b{font-size:40px;line-height:1;font-family:'Cinzel',Georgia,serif}
.fsbars{grid-area:bars;align-self:end;padding-top:8px}
.fscodex{grid-area:codex;align-self:start;margin:4px 0 0;font-size:14px;line-height:1.35}
.fsbar{position:relative;display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:2px 10px;padding:6px 14px 10px 10px;margin-bottom:8px;color:#fff3dc;border:2px solid #c9a24f;border-radius:6px 14px 14px 6px;box-shadow:inset 0 1px 0 #fff4,0 2px 4px #0003}
.fsbar.hp{background:linear-gradient(#a8302a,#6e1712)}.fsbar.mp{background:linear-gradient(#2f62b3,#16336b)}
.fsbar .fsbi{display:grid;color:#ffd6c9}.fsbar.mp .fsbi{color:#cfe2ff}.fsbar b{font-size:17px}.fsbv{font-weight:700;font-size:17px}
.fsbar i{position:absolute;left:44px;right:14px;bottom:5px;height:4px;border-radius:9px;background:#0004;overflow:hidden}.fsbar em{display:block;height:100%}
.fsbar.hp em{background:#ff8f80}.fsbar.mp em{background:#8fc0ff}
.fsstats{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px;margin:10px 0 14px}
.fsst{position:relative;background:linear-gradient(#fdf7e8,#f2e3c1);border:3px double var(--gold);border-radius:6px;padding:10px 8px 8px;text-align:center;display:grid;grid-template-columns:auto 1fr;grid-template-areas:"ic lb" "ic nb" "md md";column-gap:4px;align-items:center;box-shadow:0 2px 4px #6b4a1a22}
.fssti{grid-area:ic;color:#b08a3a}.fsstl{grid-area:lb;font-weight:700;letter-spacing:.04em;font-size:16px}
.fsst>b{grid-area:nb;font-size:42px;line-height:1.05;font-family:'Cinzel',Georgia,serif}.fsst small{grid-area:md;font-size:16px;color:#3a2a14}
.fsst button{grid-column:1/-1;min-height:30px;padding:0 14px;margin-top:4px;justify-self:center}
.fspanels{display:grid;grid-template-columns:1.15fr 1fr 1fr;gap:12px}
.fsp{background:linear-gradient(#fdf8ec,#f6ead0);border:3px double var(--gold);border-radius:6px;overflow:hidden;padding:0 14px 12px;box-shadow:0 2px 4px #6b4a1a22}
.fsp h3{margin:0 -14px 10px;padding:8px 14px;background:linear-gradient(#8f2a24,#6a1a16);border-bottom:2px solid var(--gold2);color:#fff2d8;font-family:'Cinzel',Georgia,serif;font-size:24px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.fsp h3 svg{color:#e9c77a}.fsp h3 span{font-size:13px;line-height:1.35;font-family:Georgia,serif;color:#f6e3c0;flex:1 1 320px;font-weight:400}
.fscomb{display:flex;gap:14px;align-items:center}
.fsca{position:relative;width:92px;height:104px;flex:0 0 92px;display:grid;place-items:center;align-content:center;text-align:center}
.fsca svg{position:absolute;inset:0;width:100%;height:100%}.fsca .tip{position:relative;display:block}
.fsca small{display:block;font-size:20px;font-weight:700;color:#2b1d10;line-height:1}.fsca b{font-size:40px;line-height:1;font-family:'Cinzel',Georgia,serif}
.fscomb dl{flex:1;margin:0;display:grid;grid-template-columns:1fr auto;gap:0}.fscomb dt,.fscomb dd{padding:5px 0;border-bottom:1px solid #d8bf86;font-size:17px}.fscomb dd{margin:0;font-weight:700;text-align:right}
.fsfx{margin:10px 0 0;padding-top:8px;border-top:1px solid #d8bf86;font-size:15px;line-height:1.55;color:#2b1d10}.fsnote{margin:8px 0 0;font-size:12px;color:#8a5a0a}
.fsex{display:grid;grid-template-columns:30px 1fr auto;gap:8px;align-items:center;padding:6px 0;border-bottom:1px solid #d8bf86;font-size:17px}.fsex:last-child{border-bottom:none}.fsex svg{color:#9a7428}.fsex b{text-align:right;font-weight:700}
.fsdon{padding:6px 0;border-bottom:1px solid #d8bf86}.fsdon b{display:block;color:#2e6b2a}.fsdon span{font-size:14px}
.fsempty{text-align:center;color:#2b1d10;padding:14px 0}.fsempty::before{content:'✦';display:block;font-size:44px;color:#a8822f;line-height:1}.fsempty p{margin:10px 0;font-style:italic;font-size:19px;padding-bottom:12px;border-bottom:1px solid #c9a24f}.fsempty small{font-style:italic;font-size:16px}
.fsfeat{margin:12px 0}
.fsabs{margin-top:14px;padding-bottom:4px}.fsab{display:grid;grid-template-columns:62px minmax(160px,230px) 1fr auto;gap:14px;align-items:center;padding:8px 0;border-bottom:1px solid #d8bf86}.fsab:last-child{border-bottom:none}
.fsab.lk{opacity:.55}.fsabi{width:58px;height:58px;border-radius:6px;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,var(--g1),var(--g2));color:#fff1cf;border:2px solid var(--gold);box-shadow:inset 0 0 10px #0006}
.fsabn b{font-size:21px;display:block;font-family:Georgia,serif}.fssig{display:inline-block;margin-top:4px;padding:0 10px;border:1.5px solid var(--gold);border-radius:99px;font-size:13px;color:#4a2f0a;background:linear-gradient(#fff6dd,#f1dca6);margin-right:4px}.fssig.tal{color:#5c2a6b;border-color:#a98bc0;background:#f5ecfa}
.fsabd{font-size:15px;line-height:1.45}.fscost{padding:4px 16px;border:2px solid var(--gold);border-radius:6px;background:linear-gradient(#fdf5df,#eedcae);font-weight:700;font-size:18px;white-space:nowrap;box-shadow:0 1px 2px #0002}
.fsempty small,.fsempty p{display:block}
@media(max-width:1100px){.fshead{grid-template-columns:180px 64px minmax(0,1fr) 110px;grid-template-areas:"por pen id lvl" "bars bars bars bars" "codex codex codex codex"}.fsbars{padding:8px 14px 0}.fscodex{padding:0 14px}.fspen svg{width:60px;height:104px}.fsid h2{font-size:38px}.fsstats{grid-template-columns:repeat(3,minmax(0,1fr))}.fspanels{grid-template-columns:1fr 1fr}.fspanels .fsp:first-child{grid-column:1/-1}}
@media(max-width:620px){.fshead{grid-template-columns:120px minmax(0,1fr) 86px;grid-template-areas:"por id lvl" "bars bars bars" "codex codex codex"}.fspen{display:none}.fspor{min-height:160px}.fsid h2{font-size:30px}.fsline{font-size:16px}.fsguild{font-size:14px}.fslvl{width:86px;height:86px}.fslvl b{font-size:30px}.fsst>b{font-size:32px}.fssti svg{width:30px;height:30px}.fspanels{grid-template-columns:1fr}.fsab{grid-template-columns:48px 1fr auto}.fsabi{width:48px;height:48px}.fsabd{grid-column:2/-1;grid-row:2}.fsabn b{font-size:18px}}'''
s=s[:i]+CSS+s[j:]
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 16h00'",s)
open(P,'w').write(s);print('ok')
