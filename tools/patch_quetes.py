import re
P='/home/claude/guildedragon/index.html';s=open(P).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index('function sCard(q,main){');j=s.index('V.aventure=()=>{',i)
s=s[:i]+r'''/* images de quêtes (qi/<id>.jpg) et de zones (zi/<n>.jpg) : ajouter la clé quand l'image existe */
const QIMG=new Set([]),ZIMG=new Set([]);
const qPic=q=>{if(QIMG.has(q.id))return{src:`qi/${q.id}.jpg`,pos:'50% 35%'};let b=null;for(const [k,f] of PNJ){const i=(q.hook||'').indexOf(k);if(i>=0&&(!b||i<b.i))b={i,f}}return b?{src:`pnj/${b.f}.jpg`,pos:'50% 18%'}:null};
function sCard(q,main){const h=S.hero,x=h.sq[q.id],st=x&&x.st,pic=qPic(q);
 let body;
 if(st==='task'){const t=x.task;body=`<div class="small">${esc(t.txt)}${t.k==='drop'?` (${Math.min(t.c||0,t.n)} / ${t.n})`:''}${t.dlt?` · ${tleft(t.dlt)}`:''}</div><div class="qst">En cours</div>`}
 else if(st==='ready'||st==='act')body=`<div class="small">${st==='ready'?'Tu peux reprendre là où tu en étais.':'Quête commencée.'}</div><button class="qbtn" data-a="quest" data-v="${q.id}">${st==='ready'?'Reprendre':'Continuer'}</button>`;
 else body=`<div class="small">${esc(q.hook)}</div><button class="qbtn" data-a="quest" data-v="${q.id}">Accepter</button>`;
 return `<div class="qcard gfr${main?' qmain':''}${pic?'':' nopic'}">${pic?`<div class="qimg"><img src="${pic.src}" alt="" style="object-position:${pic.pos}" loading="lazy"></div>`:''}<div class="qct"><h3>${esc(q.n)}</h3><span class="qdv" aria-hidden="true"></span>${body}</div></div>`}
'''+s[j:]
rep("return `${grimBan(h)}<h2>Le récit</h2><p class=\"qacth\">","return `${grimBan(h)}<div class=\"qhd\"><h2>Le récit</h2><span class=\"qorn\" aria-hidden=\"true\"><i></i><img src=\"favicon.png\" alt=\"\"><i></i></span></div><p class=\"qacth\">")
rep("'<div class=\"card qc qmain\"><div class=\"small\">Le récit reprendra quand tu seras plus fort.</div></div>'","'<div class=\"qcard gfr qmain nopic\"><div class=\"qct\"><div class=\"small\">Le récit reprendra quand tu seras plus fort.</div></div></div>'")
rep("${sides.length?`<h3 style=\"margin-top:18px\">Rumeurs et requêtes</h3><div class=\"grid\">${sides.map(q=>sCard(q,0)).join('')}</div>`:''}",
    "${sides.length?`<h3 class=\"qsec\"><span aria-hidden=\"true\">❖</span> Rumeurs et requêtes</h3><div class=\"qside\">${sides.map(q=>sCard(q,0)).join('')}</div>`:''}")
rep("<details class=\"qjour\"><summary>Journal du récit (${done.length})</summary>","<details class=\"qjour gfr\"><summary><span aria-hidden=\"true\">📖</span> Journal du récit (${done.length})</summary>")
rep("${goalBar('aventure')}<h2 style=\"margin-top:22px\" id=\"chasse\">Chasse dans les terres sauvages</h2><p class=\"dim\">Une rencontre au hasard dans la zone choisie. La plupart des bêtes sont à ta mesure, mais tu peux croiser les plus dangereuses du coin. Fuir est possible.</p>${(()=>{const hd=huntDay(),left=BAL.huntDay-hd.n;return `<p class=\"small\"><b>${left>0?`Encore ${left} chasse${left>1?'s':''} aujourd'hui.`:'Tu as assez chassé pour aujourd\\'hui. Tes jambes refusent d\\'aller plus loin : reviens demain.'}</b>${qZone(0)!=null||sGoals().some(g=>g.zone!=null)?' Les chasses pour ta quête ne comptent pas.':''}</p>`})()}<div class=\"grid\">${ZONES.map((z,i)=>`<div class=\"card${qZone(i)?' qtarget':''}\">${qZone(i)?`<div class=\"qtag\">! Quête : cherche ici (${qZone(i).prog})</div>`:''}<b>${z.n}</b><div class=\"small dim\">Niveaux ${z.min} à ${z.max===30?'30':z.max}<br>${z.p.join(', ')}</div><button data-a=\"hunt\" data-v=\"${i}\" ${qZone(i)?'class=\"main\" ':''}${h.hp<=0||(huntDay().n>=BAL.huntDay&&!qZone(i))?'disabled':''}>Chasser</button></div>`).join('')}</div>`;",
    "${goalBar('aventure')}<h3 class=\"qsec qbig\" id=\"chasse\"><span aria-hidden=\"true\">🐾</span> Chasse dans les terres sauvages</h3>${(()=>{const hd=huntDay(),left=BAL.huntDay-hd.n;return `<div class=\"qhint\"><p>Une rencontre au hasard dans la zone choisie. La plupart des bêtes sont à ta mesure, mais tu peux croiser les plus dangereuses du coin. Fuir est possible.${qZone(0)!=null||sGoals().some(g=>g.zone!=null)?' Les chasses pour ta quête ne comptent pas.':''}</p><span class=\"qleft\">${left>0?`Encore ${left} chasse${left>1?'s':''} aujourd'hui.`:'Plus de chasse aujourd\\'hui : reviens demain.'}</span></div>`})()}<div class=\"zgrid\">${ZONES.map((z,i)=>`<div class=\"zcard gfr${qZone(i)?' qtarget':''}\">${ZIMG.has(i)?`<img class=\"zimg\" src=\"zi/${i}.jpg\" alt=\"\" loading=\"lazy\">`:`<div class=\"zimg zph\" aria-hidden=\"true\">${['🌲','⛰️','🌫️','🏔️','🌋','💎'][i]||'🗺️'}</div>`}<div class=\"zb\">${qZone(i)?`<div class=\"qtag\">! Quête : cherche ici (${qZone(i).prog})</div>`:''}<b>${z.n}</b><span class=\"zlv\">Niveaux ${z.min} à ${z.max}</span><div class=\"zmon\">${z.p.join(', ')}</div><button class=\"qbtn\" data-a=\"hunt\" data-v=\"${i}\" ${h.hp<=0||(huntDay().n>=BAL.huntDay&&!qZone(i))?'disabled':''}>Chasser</button></div></div>`).join('')}</div>`;")
CSS=r'''
/* page des quêtes : parchemin, cadres dorés */
.gfr{position:relative;border:3px solid #c9a24f;border-radius:4px;background:linear-gradient(135deg,#8a2620 0 8px,transparent 8px) top left/16px 16px no-repeat,linear-gradient(225deg,#8a2620 0 8px,transparent 8px) top right/16px 16px no-repeat,linear-gradient(45deg,#8a2620 0 8px,transparent 8px) bottom left/16px 16px no-repeat,linear-gradient(315deg,#8a2620 0 8px,transparent 8px) bottom right/16px 16px no-repeat,radial-gradient(120% 100% at 50% 20%,#fdf6e6,#f1e1bf);box-shadow:inset 0 0 0 2px #fbf1dc,inset 0 0 0 3px #b8913f,0 2px 6px #6b4a1a33}
.qhd{display:flex;align-items:center;gap:14px}.qhd h2{margin:0;font-size:40px;font-family:'Cinzel',Georgia,serif;color:#2b1d10}
.qorn{flex:1;display:flex;align-items:center;gap:8px}.qorn i{flex:1;height:2px;background:linear-gradient(90deg,transparent,#8c6a2c,#8c6a2c,transparent);position:relative}.qorn i::after{content:'';position:absolute;right:0;top:-4px;width:8px;height:8px;border:1.5px solid #8c6a2c;transform:rotate(45deg);background:#f6ead0}.qorn i:last-child::after{left:0;right:auto}
.qorn img{width:54px;height:54px;object-fit:contain;filter:sepia(1) saturate(4) hue-rotate(-30deg) brightness(.75)}
.qacth{margin:0 0 10px!important}
.qcard{display:flex;overflow:hidden;min-height:150px;margin-bottom:6px}
.qcard .qct{flex:1 1 55%;padding:16px 18px;display:flex;flex-direction:column;gap:6px;justify-content:center}
.qcard h3{margin:0;font-family:'Cinzel',Georgia,serif;font-size:21px;color:#2b1d10}
.qmain h3{font-size:30px}
.qdv{display:block;height:1px;width:70%;background:linear-gradient(90deg,#8c6a2c,transparent);position:relative;margin:2px 0 4px}.qdv::after{content:'';position:absolute;left:40%;top:-3px;width:6px;height:6px;border:1px solid #8c6a2c;transform:rotate(45deg);background:#f6ead0}
.qcard .small{font-size:15px;line-height:1.45;color:#2b1d10}.qst{font-size:13px;color:#7a5410;font-style:italic}
.qimg{flex:0 0 42%;position:relative;overflow:hidden}.qimg img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.qmain{flex-direction:row-reverse;min-height:190px}.qmain .qimg{flex-basis:58%}.qmain .qimg::after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#f6ead0,transparent 30%)}
.qside .qimg::after{content:'';position:absolute;inset:0;background:linear-gradient(270deg,#f6ead0,transparent 30%)}
.qside{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:12px}
.qsec{display:flex;align-items:center;gap:10px;margin:22px 0 10px;font-family:'Cinzel',Georgia,serif;font-size:24px;color:#2b1d10}.qsec span{color:#8a2620}
.qsec::after{content:'';flex:1;height:1px;background:linear-gradient(90deg,#8c6a2c,transparent)}.qsec.qbig{font-size:30px}
.qbtn{align-self:flex-start;min-width:60%;margin-top:6px;padding:8px 28px;position:relative;background:linear-gradient(#8a2620,#5e1712)!important;color:#fff1d2!important;border:2px solid #c9a24f!important;border-radius:6px;font-family:'Cinzel',Georgia,serif;font-size:18px;box-shadow:0 2px 4px #0005,inset 0 0 0 1px #3a0d0a}
.qbtn::before,.qbtn::after{content:'◆';position:absolute;top:50%;transform:translateY(-50%);font-size:9px;color:#e2b44a}.qbtn::before{left:10px}.qbtn::after{right:10px}
.qbtn:disabled{filter:grayscale(.6);opacity:.6}
.qjour{margin-top:14px;padding:4px 14px}.qjour summary{cursor:pointer;padding:8px 0;font-family:'Cinzel',Georgia,serif;font-size:19px}
.qhint{display:flex;gap:14px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin:-4px 0 12px}.qhint p{margin:0;flex:1 1 380px;font-size:15px;color:#2b1d10}
.qleft{padding:6px 16px;border-radius:999px;background:linear-gradient(#8a2620,#5e1712);color:#fff1d2;border:2px solid #c9a24f;font-weight:700;font-size:14px;white-space:nowrap}
.zgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.zcard{display:flex;flex-direction:column;overflow:hidden}
.zimg{width:100%;height:110px;object-fit:cover;display:block;border-bottom:2px solid #c9a24f}.zph{display:grid;place-items:center;font-size:44px;background:linear-gradient(#e9dcc0,#d8c39a)}
.zb{display:flex;flex-direction:column;gap:5px;padding:10px 14px 14px;flex:1}.zb b{font-family:'Cinzel',Georgia,serif;font-size:19px}
.zlv{align-self:flex-start;padding:1px 14px;border-radius:999px;background:linear-gradient(#8a2620,#5e1712);color:#fff1d2;border:1.5px solid #c9a24f;font-size:13px;font-weight:700}
.zmon{font-size:13.5px;line-height:1.4;flex:1}.zb .qbtn{align-self:stretch;min-width:0}
.zcard.qtarget{box-shadow:inset 0 0 0 2px #fbf1dc,inset 0 0 0 3px #b8913f,0 0 0 3px #e9b54e,0 0 14px #e9b54e88}
@media(max-width:620px){.qhd h2{font-size:30px}.qorn img{width:40px;height:40px}.qcard,.qmain{flex-direction:column}.qimg,.qmain .qimg{flex-basis:auto;height:150px}.qmain .qimg::after,.qside .qimg::after{background:linear-gradient(0deg,#f6ead0,transparent 40%)}.qbtn{align-self:stretch}.qside{grid-template-columns:1fr}}
</style><script>new MutationObserver'''
rep("</style><script>new MutationObserver",CSS)
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-18 17h20'",s)
open(P,'w').write(s);print('ok')
