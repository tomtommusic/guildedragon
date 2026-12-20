import re
P='/home/claude/guildedragon/index.html';s=open(P).read()
i=s.find('function arHtml(');j=s.find('async function arSend',i)
NEW_AR=r'''const ARI={lau:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M5 21C9 15 13 9 21 4"/><path d="M8 17c-3 0-4-2-4-3 2 0 4 1 4 3zM11 13c-3-1-3-3-3-4 2 0 4 2 3 4zM14 10c-2-1-2-3-2-4 2 0 3 2 2 4zM10 17c0 2 2 3 4 3 0-2-2-3-4-3zM13 13c1 2 3 2 4 2-1-2-2-3-4-2zM16 9c1 2 3 2 4 2-1-2-2-3-4-2z" fill="currentColor" stroke="none"/></svg>',
 lvl:'<svg viewBox="0 0 24 24" fill="currentColor"><rect x="3" y="14" width="4" height="7" rx=".5"/><rect x="10" y="9" width="4" height="12" rx=".5"/><rect x="17" y="4" width="4" height="17" rx=".5"/></svg>',
 cup:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 3h10v4a5 5 0 0 1-10 0z"/><path d="M7 4H4v2a4 4 0 0 0 4 4M17 4h3v2a4 4 0 0 1-4 4" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M11 12h2v4h3v3H8v-3h3z"/></svg>',
 crown:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 10H5z"/><rect x="5" y="19" width="14" height="2" rx=".5"/></svg>',
 sw:'<svg viewBox="0 0 32 32" fill="currentColor"><path d="M4 3l3 0 13 13-2 2L5 6z"/><path d="M28 3l-3 0-13 13 2 2L27 6z"/><path d="M8 19l5 5-2 2-1.5-1.5L6 28l-2-2 3.5-3.5L6 21z"/><path d="M24 19l-5 5 2 2 1.5-1.5L26 28l2-2-3.5-3.5L26 21z"/></svg>',
 lf:'<svg viewBox="0 0 40 60" fill="currentColor"><path d="M30 58C12 48 6 30 14 4" fill="none" stroke="currentColor" stroke-width="2.4"/><ellipse cx="9" cy="14" rx="3.2" ry="7" transform="rotate(-25 9 14)"/><ellipse cx="7" cy="27" rx="3.2" ry="7" transform="rotate(-45 7 27)"/><ellipse cx="10" cy="40" rx="3.2" ry="7" transform="rotate(-65 10 40)"/><ellipse cx="18" cy="9" rx="3" ry="6.5" transform="rotate(25 18 9)"/><ellipse cx="17" cy="22" rx="3" ry="6.5" transform="rotate(30 17 22)"/><ellipse cx="20" cy="35" rx="3" ry="6.5" transform="rotate(20 20 35)"/><ellipse cx="25" cy="47" rx="3" ry="6" transform="rotate(5 25 47)"/></svg>'};
const arDiv=`<div class="ardiv"><span></span><b>◆</b><span></span></div>`;
function arCard(o){return `<div class="arcard${o.me?' me':''}"><img class="arpor" src="${esc(o.por)}" alt=""><div class="arinfo"><div class="arname">${o.me?`<i class="arcr">${ARI.crown}</i>`:''}${esc(o.name)}${o.tag?` <span class="artag">${o.tag}</span>`:''}</div><div class="arrow"><i>${ARI.lau}</i><span class="lab">Race et classe :</span> <span>${o.rc}</span></div><div class="arrow"><i>${ARI.lvl}</i><span class="lab">Niveau :</span> ${rk(o.lvl)} <span>${o.lvl}</span></div>${o.hon!=null?`<div class="arrow"><i>${ARI.cup}</i><span class="lab">Honneur :</span> <span>${o.hon}</span></div>`:''}</div><div class="arside">${o.btn}</div></div>`}
const arBtn=(a,v,lab,dis)=>dis?`<button class="arbtn off" disabled><i class="arl">${ARI.lf}</i>${lab}<i class="arl r">${ARI.lf}</i></button>`:`<button class="arbtn" data-a="${a}" data-v="${esc(v)}"><i class="arsw">${ARI.sw}</i>${lab}</button>`;
const arHon=n=>`${n.honor||0} (${n.w||0} V · ${n.l||0} D)`;
function arHtml(){const h=S.hero,me=arCard({me:1,name:'Moi',por:heroPor(h),rc:`${raceN(h)} ${clsN(h).toLowerCase()}`,lvl:h.lvl,hon:arHon(h),btn:arBtn('','','Ton reflet',1)});
 if(!AU)return me+`<p class="armsg">Connecte-toi à ton compte pour défier les autres Éveillés.</p>`;
 arLoad();if(ARS.st==='err')return me+`<p class="armsg">${ARS.err==='nosrv'?'Les registres de l\'arène des Éveillés ne sont pas encore ouverts.':'Le héraut ne trouve pas ses registres : '+esc(ARS.err)} <button data-a="arref">Réessayer</button></p>`;
 if(ARS.st!=='ok')return me+`<p class="armsg">Le héraut consulte ses registres…</p>`;
 const L=[...ARS.list].sort((a,b)=>(b.hero.honor||0)-(a.hero.honor||0));
 return me+(L.length?L.map(x=>{const n=x.hero,dn=ARS.done.has(x.uid);return arCard({name:n.name,por:heroPor(n),rc:`${RACES[n.race].n} ${CL[n.cls].n.toLowerCase()}`,lvl:n.lvl,hon:arHon(n),btn:arBtn('pduel',x.uid,dn?'Demain':'Défier',dn)})}).join(''):`<p class="armsg">Aucun autre Éveillé ne s'est entraîné ces deux dernières semaines.</p>`)
 +(ARS.inbox.length?`<div class="arinbox"><h4>Défis reçus</h4><ul>${ARS.inbox.map(d=>`<li><b>${esc(d.a_name)}</b> (niv. ${d.a_lvl}) a défié ton reflet ${d.won?'et l\'a vaincu':'et a mordu la poussière'} · ${new Date(d.at).toLocaleDateString('fr-CA',{day:'numeric',month:'long'})}</li>`).join('')}</ul></div>`:'')}
'''
s=s[:i]+NEW_AR+s[j:]
i=s.find('V.arene=()=>{');j=s.find('V.marche=',i)
NEW_V=r'''V.arene=()=>{
 const h=S.hero,opp=gladiators();
 return `<div class="arena"><div class="arhd"><h2><i class="arlf">${ARI.lf}</i>Les Éveillés<i class="arlf r">${ARI.lf}</i></h2>${arDiv}<p>Chaque défi t'oppose au reflet d'un autre joueur : son héros, son équipement et ses capacités, guidés par la magie de l'arène.<br>Un défi par adversaire et par jour.</p>${arDiv}</div>
 ${arHtml()}
 <div class="arhd sm"><h2><i class="arlf">${ARI.lf}</i>Les gladiateurs<i class="arlf r">${ARI.lf}</i></h2>${arDiv}<p>Des combattants de métier payés par la ville. Ils changent quand tu gagnes un niveau. Les guérisseurs de l'arène te remettent sur pied après chaque duel : on n'y perd que son honneur.</p></div>
 ${opp.map(n=>arCard({name:n.name,tag:'PNJ',por:PIMG.has('p_'+n.cls)?'por/p_'+n.cls+'.jpg':heroPor(n),rc:`${RACES[n.race].n} ${CL[n.cls].n.toLowerCase()}`,lvl:n.lvl,hon:null,btn:arBtn('duel',n.name,'Défier')})).join('')}</div>`;
};
'''
s=s[:i]+NEW_V+s[j:]
CSS=r'''
.arena{background:#15110d;color:#e8dcc4;border:1px solid #5a4422;border-radius:8px;overflow:hidden;padding-bottom:10px;container-type:inline-size}
.arhd{text-align:center;padding:96px 18px 6px;background:linear-gradient(to bottom,rgba(21,17,13,0) 35%,rgba(21,17,13,.75) 62%,#15110d 80%),url(ui/arena_ban.jpg) top center/100% auto no-repeat,#15110d}
.arhd.sm{background:none;padding:18px 18px 4px}
.arhd h2{display:flex;align-items:center;justify-content:center;gap:10px;margin:0;font-family:'Cinzel',Georgia,serif;font-weight:700;font-size:40px;line-height:1.1;color:#f3d98e;background:linear-gradient(#fbe7a8,#d9a648);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 2px 3px #000)}
.arhd.sm h2{font-size:26px}
.arlf{display:inline-block;width:26px;height:40px;color:#d6a94a;-webkit-text-fill-color:initial;flex:none}
.arhd.sm .arlf{width:18px;height:28px}
.arlf.r{transform:scaleX(-1)}
.arlf svg{width:100%;height:100%}
.ardiv{display:flex;align-items:center;gap:8px;margin:6px auto;max-width:60%;color:#d6a94a;font-size:11px}
.ardiv span{flex:1;height:1px;background:linear-gradient(90deg,transparent,#b8913f,transparent)}
.arhd p{margin:6px auto 8px;max-width:640px;font-size:15.5px;line-height:1.45;color:#eee3cc;text-shadow:0 1px 2px #000}
.arcard{position:relative;display:grid;grid-template-columns:118px 1fr auto;gap:14px;align-items:center;margin:14px 12px;padding:6px 14px 6px 6px;background:radial-gradient(120% 140% at 30% 0%,#2a2118,#16110d 70%);border:2px solid #a8823b;border-radius:5px;box-shadow:inset 0 0 0 3px #16110d,inset 0 0 0 4px #6e5426,0 4px 10px #000a}
.arcard::before{content:'◆';position:absolute;top:-9px;left:84px;color:#d6a94a;font-size:13px;text-shadow:0 0 3px #000}
.arcard.me{border-color:#e6bd5c;box-shadow:inset 0 0 0 3px #16110d,inset 0 0 0 4px #a8823b,0 0 14px #e2b44a55,0 4px 10px #000a}
.arpor{width:118px;height:132px;object-fit:cover;object-position:50% 15%;border:2px solid #c9a24f;box-shadow:0 0 0 3px #1a140f,0 0 0 4px #7a5c27;border-radius:3px}
.arname{display:flex;align-items:center;gap:6px;font-family:'Cinzel',Georgia,serif;font-size:23px;color:#f0e4c8;padding-bottom:5px;margin-bottom:5px;border-bottom:1px solid #5d4720}
.arcr{display:inline-flex;width:26px;height:22px;color:#e2b44a}.arcr svg{width:100%;height:100%}
.artag{font-family:Georgia,serif;font-size:11px;padding:1px 7px;border:1px solid #8a6a2c;border-radius:10px;color:#d6c39a}
.arrow{display:flex;align-items:center;gap:7px;margin:5px 0;font-size:15px;color:#e8dcc4}
.arrow i{display:inline-flex;width:18px;height:18px;color:#d6a94a;flex:none}.arrow i svg{width:100%;height:100%}
.arrow .lab{color:#e8dcc4}
.arrow .rk{background:#120e0b;color:#f0cf7a;border:1.5px solid #c9a24f}
.arside{display:flex;align-items:center}
.arbtn{position:relative;min-width:112px;margin-top:16px;padding:9px 16px;background:linear-gradient(#a32b22,#6a1913 60%,#4e110d)!important;color:#fff1d2!important;border:2px solid #d9b25a!important;border-radius:4px;font-family:'Cinzel',Georgia,serif;font-size:19px;box-shadow:0 3px 6px #000b,inset 0 0 0 1px #3a0d0a,inset 0 1px 0 #ffffff22;cursor:pointer}
.arbtn::before,.arbtn::after{content:'◆';position:absolute;top:50%;transform:translateY(-50%);font-size:8px;color:#e2b44a}
.arbtn::before{left:-5px}.arbtn::after{right:-5px}
.arsw{position:absolute;top:-25px;left:50%;transform:translateX(-50%);width:32px;height:32px;color:#e9d39a;filter:drop-shadow(0 1px 2px #000)}.arsw svg{width:100%;height:100%}
.arbtn.off{margin-top:0;background:linear-gradient(#8a847c,#57524c)!important;color:#efe9de!important;border-color:#a59c8d!important;opacity:1;filter:none;cursor:default;padding:9px 20px}
.arbtn.off::before,.arbtn.off::after{display:none}
.arl{position:absolute;top:50%;left:-9px;transform:translateY(-50%);width:13px;height:26px;color:#b9ad97}.arl.r{left:auto;right:-9px;transform:translateY(-50%) scaleX(-1)}.arl svg{width:100%;height:100%}
.armsg{margin:10px 16px;color:#d9cbb0;font-size:14.5px;text-align:center}
.arinbox{margin:6px 16px 4px;padding:8px 12px;border:1px solid #5d4720;border-radius:5px;background:#1c1611}
.arinbox h4{margin:0 0 4px;font-family:'Cinzel',Georgia,serif;color:#f0cf7a}
.arinbox ul{margin:0;padding-left:18px;font-size:14px;color:#e8dcc4}
@container (max-width:520px){.arhd{padding-top:64px}.arhd h2{font-size:32px}.arhd p{font-size:14px}.ardiv{max-width:80%}
 .arcard{grid-template-columns:96px 1fr auto;gap:10px;margin:12px 8px;padding-right:10px}.arcard::before{left:66px}
 .arpor{width:96px;height:112px}.arname{font-size:19px}.arrow{font-size:13.5px;gap:5px}.arrow i{width:16px;height:16px}
 .arbtn{min-width:90px;font-size:16px;padding:8px 12px}.arsw{width:28px;height:28px;top:-22px}}
@container (max-width:380px){.arcard{grid-template-columns:78px 1fr}.arside{grid-column:1/-1;justify-content:center;padding:4px 0 6px}.arpor{width:78px;height:92px}.arcard::before{left:50px}}
'''
s=s.replace('</style>',CSS+'</style>',1)
s=re.sub(r"const GAME_VERSION='[^']*'","const GAME_VERSION='2026-12-19 19h55'",s)
open(P,'w').write(s);print('ok')
