# Page des Brèches : thème sombre et violet d'après la maquette
import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,cnt=1):
    global s
    n=s.count(a);assert n==cnt,(n,a[:90]);s=s.replace(a,b)

# carte de brèche commune
rep("V.donjons=()=>{const h=S.hero;",r"""const gThumb=(bn,rk,cls)=>{const im=bn&&monImg(bn);return `<div class="gthumb ${cls||''}">${im?`<img src="${im.src}" alt="" style="object-position:${im.pos}">`:'<span class="gswirl"></span>'}${rk?`<span class="grk">${rk}</span>`:''}</div>`};
const gCard=({cls,thumb,title,meta,mons,extra,btn})=>`<div class="gcard ${cls||''}">${thumb}<div class="gbody"><h3>${title}</h3><div class="gmeta">${meta}</div>${mons?`<div class="gmon">${mons}</div>`:''}${extra||''}</div><div class="gact">${btn}</div></div>`;
const PORTAL='<svg viewBox="0 0 64 64" width="58" height="58" aria-hidden="true"><defs><radialGradient id="pg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#f3e6ff"/><stop offset=".35" stop-color="#b07cff"/><stop offset="1" stop-color="#3a1670"/></radialGradient></defs><path d="M32 4l7 6 9-1 2 9 8 5-4 8 4 8-8 5-2 9-9-1-7 6-7-6-9 1-2-9-8-5 4-8-4-8 8-5 2-9 9 1z" fill="#2a1446" stroke="#9b6ad8" stroke-width="1.5"/><circle cx="32" cy="32" r="17" fill="url(#pg)"/><path d="M32 20c8 0 12 6 9 11s-11 5-11 0 6-5 6-2" fill="none" stroke="#2a1446" stroke-width="2.4" stroke-linecap="round"/></svg>';
V.donjons=()=>{const h=S.hero;""")

rep(""" return `<h2>Les brèches</h2><div class="codex" style="margin-bottom:14px">""",
    """ return `<div class="bhead">${PORTAL}<div><h2>Les Brèches</h2><p>Entre dans une brèche et affronte les monstres venus des profondeurs de l'Abîme.</p></div></div><div class="codex bcodex" style="margin-bottom:14px">""")

old_grid="""<div class="grid">${S.gates.list.map(g=>`<div class="card"><div class="row"><span class="rk" style="font-size:20px">${g.rank}</span><b style="flex:1">${esc(g.n)}</b></div><div class="small dim" style="margin-top:6px">Niveaux ${g.min} à ${g.max} · ${djRooms(g)} salles + gardien<br>${g.p.join(', ')}${g.sealed?'<br><i>Un halo anormalement sombre entoure cette brèche.</i>':''}${g.min>h.lvl+3?'<br><b style="color:#a02a1e">Danger mortel pour ton rang</b>':''}</div>${gmods(g).length?`<div class="row" style="gap:4px;margin-top:6px">${gmTags(g)}</div>`:''}<button data-a="dungeon" data-v="${g.id}">Entrer</button></div>`).join('')}</div>"""
new_grid="""<div class="glist">${S.gates.list.map((g,i)=>gCard({cls:(g.sealed?'sealed ':'')+(i===0?'hot':''),thumb:gThumb(g.bn,g.rank),title:esc(g.n),meta:`Niveaux ${g.min} à ${g.max} · ${djRooms(g)} salles + gardien`,mons:g.p.join(', '),extra:`${g.sealed?'<div class="gnote"><i>Un halo anormalement sombre entoure cette brèche.</i></div>':''}${g.min>h.lvl+3?'<div class="gnote gdanger">Danger mortel pour ton rang</div>':''}${gmods(g).length?`<div class="gtags">${gmTags(g)}</div>`:''}`,btn:`<button class="genter" data-a="dungeon" data-v="${g.id}">Entrer <span aria-hidden="true">›</span></button>`})).join('')}</div>"""
rep(old_grid,new_grid)
# s'il en reste après ce rep, le gabarit avait changé
s=s.replace("""${S.gates.list.length?'':`<div class="card" style="margin-bottom:14px">""","""${S.gates.list.length?'':`<div class="card bempty" style="margin-bottom:14px">""")

old_leg="""<h2 style="margin-top:22px">Brèches légendaires</h2><p class="dim">Trois brèches qui ne se referment jamais. Leurs gardiens ont des noms.</p><div class="grid">${DJ.map(dj=>`<div class="card"><b>${dj.n}</b> ${h.clears[dj.id]?'<span class="tag">vaincue</span>':''}<div class="small dim">Niveau ${dj.min}+ · ${djRooms(dj)} salles + gardien<br>${dj.d}</div><button data-a="dungeon" data-v="${dj.id}" ${h.lvl<dj.min?'disabled':''}>${h.lvl<dj.min?'Niveau '+dj.min+' requis':'Entrer'}</button></div>`).join('')}</div>`};"""
new_leg="""<h2 style="margin-top:22px">Brèches légendaires</h2><p class="bsub">Trois brèches qui ne se referment jamais. Leurs gardiens ont des noms.</p><div class="glist">${DJ.map(dj=>gCard({cls:'leg',thumb:gThumb(dj.boss&&dj.boss.name||dj.boss),title:`${dj.n}${h.clears[dj.id]?' <span class="tag">vaincue</span>':''}`,meta:`Niveau ${dj.min}+ · ${djRooms(dj)} salles + gardien`,mons:dj.d,btn:`<button class="genter" data-a="dungeon" data-v="${dj.id}" ${h.lvl<dj.min?'disabled':''}>${h.lvl<dj.min?'Niveau '+dj.min+' requis':'Entrer <span aria-hidden="true">›</span>'}</button>`})).join('')}</div>`};"""
rep(old_leg,new_leg)

# brèche rouge
a=s.index("const redCard=()=>{");b=s.index("};",s.index("</div>`};",a))+2
s=s[:a]+r"""const redCard=()=>{const h=S.hero,g=redGate(),left=Math.max(1,Math.ceil((RED0+(g.week+1)*WK-Date.now())/864e5)),ok=h.lvl>=g.lo&&h.lvl<=g.hi,done=h.redW===g.week,used=h.redT===g.week;
 return gCard({cls:'red',thumb:gThumb(null,'R','redsw'),title:'La Brèche rouge de la semaine',meta:`Niveaux ${g.lo} à ${g.hi} seulement · ${djRooms(g)} salles + gardien renforcé · se referme dans ${left} jour${left>1?'s':''}`,mons:`Monstres au niveau ${g.hi}, aucune fuite possible. <b>Une seule tentative par semaine.</b> Récompense : un objet légendaire, beaucoup d'XP et le titre « Survivant de la brèche rouge ».<br>${g.p.join(', ')}`,extra:`<div class="gtags">${gmTags(g)}</div>`,
  btn:done?'<div class="gstate">Vaincue cette semaine</div>':used?'<div class="gstate">Tentative utilisée</div>':!ok?`<div class="gstate">Ton niveau (${h.lvl}) ne correspond pas</div>`:'<button class="genter" data-a="redgo">Entrer <span aria-hidden="true">›</span></button>'})};"""+s[b:]
rep("""{const _d=V.donjons;V.donjons=()=>{const o=_d(),i=o.indexOf('<div class="grid">');return i<0?o:o.slice(0,i)+`<div style="margin-bottom:14px">${redCard()}</div>`+o.slice(i)}}""",
    """{const _d=V.donjons;V.donjons=()=>{const o=_d(),k='<div class="glist">',i=o.indexOf(k);return i<0?o:o.slice(0,i+k.length)+redCard()+o.slice(i+k.length)}}""")

# classe de vue
rep("m.classList.toggle('vcombat',view==='combat');","m.classList.toggle('vcombat',view==='combat');m.classList.toggle('vbreche',view==='donjons');")

css=r"""
/* --- page des Brèches : thème sombre et violet --- */
#main.vbreche{background:radial-gradient(ellipse 70% 50% at 85% 30%,#6a2fb455,transparent 70%),radial-gradient(ellipse 60% 60% at 70% 90%,#4a1d8a44,transparent 70%),radial-gradient(circle at 15% 10%,#2a1446,transparent 50%),linear-gradient(180deg,#130b1f,#0b0713 60%,#0d0818);color:#e9ddff;border-radius:14px;padding:18px 16px 24px;box-shadow:inset 0 0 0 1px #3b2560,0 10px 40px #0008}
#main.vbreche>h2{color:#efe3ff;font-family:'Cinzel',Georgia,serif;text-shadow:0 2px 10px #8a4dff66}
#main.vbreche .bsub{color:#bca8df;font-style:italic;margin-top:-4px}
#main.vbreche .bhead{display:flex;align-items:center;gap:14px;margin:0 0 12px}
#main.vbreche .bhead svg{filter:drop-shadow(0 0 12px #9b5cff99);flex:0 0 auto}
#main.vbreche .bhead h2{margin:0;font-size:clamp(28px,6vw,42px);color:#efe3ff;font-family:'Cinzel',Georgia,serif;letter-spacing:.02em;text-shadow:0 2px 14px #8a4dff88}
#main.vbreche .bhead p{margin:2px 0 0;color:#cdbbef;font-style:italic}
#main.vbreche .bcodex{background:#1b1030cc;border-color:#5b3a92;color:#e3d6fb}
#main.vbreche .bcodex .cx{color:#c9a2ff}
#main.vbreche .bempty{background:#f1e4c6}
.glist{display:flex;flex-direction:column;gap:14px;margin-bottom:8px}
.gcard{display:grid;grid-template-columns:110px 1fr auto;gap:14px;align-items:center;padding:10px 14px 10px 10px;border-radius:10px;background:linear-gradient(180deg,#f3e6c8,#e4d0a6);color:#2a1f12;border:2px solid #7b52b8;box-shadow:0 0 0 1px #2a1446,0 0 16px #8a4dff55,inset 0 0 18px #b08a5244}
.gcard.hot{border-color:#a874ff;box-shadow:0 0 0 1px #2a1446,0 0 22px #a874ffaa,inset 0 0 18px #b08a5244}
.gcard.sealed{border-color:#4a3a5a;box-shadow:0 0 0 1px #000,0 0 18px #000c,inset 0 0 30px #3a2a4a66}
.gcard.leg{border-color:#b08a3a;box-shadow:0 0 0 1px #3a2a10,0 0 14px #d6a64e55,inset 0 0 18px #b08a5244}
.gcard.red{border-color:#e0453a;box-shadow:0 0 0 1px #4a0d0a,0 0 22px #ff3b2fbb,inset 0 0 18px #b04a3a33}
.gthumb{position:relative;width:110px;height:110px;border-radius:6px;overflow:hidden;background:#1a0f28;border:1px solid #5b3a92;box-shadow:inset 0 0 12px #000a}
.gthumb img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(1.05) contrast(1.05)}
.gthumb .grk{position:absolute;top:5px;left:5px;min-width:26px;height:30px;padding:0 4px;display:grid;place-items:center;font-weight:700;font-size:17px;color:#f2c55a;background:#120a1c;border:1px solid #c79a3c;clip-path:polygon(0 0,100% 0,100% 78%,50% 100%,0 78%)}
.gswirl{position:absolute;inset:0;background:repeating-conic-gradient(from 0deg,#2a0f3f 0 12deg,#6a2fb4 18deg,#2a0f3f 30deg),radial-gradient(circle,#c79aff,#3a1670 70%);background-blend-mode:screen;filter:blur(1.5px)}
.gthumb.redsw{background:#2a0606;border-color:#c2392b}
.gthumb.redsw .gswirl{background:repeating-conic-gradient(from 20deg,#3a0606 0 10deg,#e0453a 16deg,#3a0606 26deg),radial-gradient(circle,#ffb08a,#5a0d0a 70%);background-blend-mode:screen;border-radius:50%;inset:6px;filter:blur(1px)}
.gthumb.redsw .grk{color:#ff8a7a;border-color:#e0453a}
.gbody{min-width:0}
.gbody h3{margin:0 0 2px;font-size:19px;font-family:'Cinzel',Georgia,serif;color:#24180c;line-height:1.25}
.gmeta{font-size:14px;color:#4a3a22;margin-bottom:4px}
.gmon{font-size:13px;color:#3a2c18;line-height:1.35}
.gnote{font-size:13px;margin-top:4px;color:#4a3a5a}
.gnote.gdanger{color:#a02a1e;font-weight:700}
.gtags{display:flex;flex-wrap:wrap;gap:4px;margin-top:6px}
.gcard .tag.gmod{background:#ead9ff;border-color:#7b52b8;color:#3f1f78}
.gcard.red .tag.gmod{background:#ffe1dc;border-color:#c2392b;color:#7a1a12}
.genter{min-width:118px;padding:10px 16px;border-radius:9px;font-weight:700;font-size:17px;color:#f3e7ff;background:linear-gradient(180deg,#2c1b44,#140b22);border:2px solid #8f63d6;box-shadow:0 0 12px #8a4dff66,inset 0 1px 0 #ffffff22;white-space:nowrap}
.genter span{margin-left:6px;color:#c9a2ff}
.genter:hover:not(:disabled){border-color:#c9a2ff;box-shadow:0 0 18px #a874ffaa}
.gcard.red .genter{border-color:#e0453a;box-shadow:0 0 12px #ff3b2f77}.gcard.red .genter span{color:#ff9a8a}
.gcard.leg .genter{border-color:#c79a3c;box-shadow:0 0 10px #d6a64e55}.gcard.leg .genter span{color:#f2c55a}
.gstate{font-size:13px;font-weight:700;color:#7a1a12;max-width:140px;text-align:center}
@media(max-width:600px){.gcard{grid-template-columns:84px 1fr;gap:10px}.gthumb{width:84px;height:84px}.gact{grid-column:1/-1}.genter{width:100%}.gstate{max-width:none}.gbody h3{font-size:17px}#main.vbreche{padding:14px 10px 20px}}
"""
rep("\n.tag.gmod{border-color:#6b4fa3;","\n"+css+".tag.gmod{border-color:#6b4fa3;")
open(P,'w').write(s);print('ok')
