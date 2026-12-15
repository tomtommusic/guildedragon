/* fenêtre des compétences (règles Diablo 2, habillage gothique) */
const SKI={
 bolt:'<path d="M13 2L5 13h6l-2 9 9-12h-6z" fill="currentColor"/>',
 ray:'<path d="M3 21L21 3" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><path d="M14 3h7v7" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="6" cy="18" r="2.5" fill="currentColor"/>',
 ball:'<circle cx="13" cy="11" r="6" fill="currentColor"/><path d="M8 15c-3 2-5 4-6 7 3-1 5-3 7-6M7 10C5 9 3 9 2 10M12 17c0 2 0 4-1 5" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linecap="round"/>',
 meteor:'<circle cx="16" cy="16" r="5" fill="currentColor"/><path d="M12 12L3 3M14 9L8 3M9 14L3 8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 crown:'<path d="M3 18l2-10 4 4 3-7 3 7 4-4 2 10z" fill="currentColor"/><path d="M3 21h18" stroke="currentColor" stroke-width="2"/>',
 flame:'<path d="M12 2c1 4 6 6 6 12a6 6 0 01-12 0c0-3 2-5 3-6 0 2 1 3 2 3 0-3-1-6 1-9z" fill="currentColor"/>',
 missile:'<path d="M3 7h11M3 12h14M3 17h11" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M14 4l4 3-4 3M17 9l4 3-4 3M14 14l4 3-4 3" fill="currentColor"/>',
 mind:'<path d="M12 2l7 7-7 13L5 9z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M5 9h14M12 2v20" stroke="currentColor" stroke-width="1.3"/>',
 arcray:'<circle cx="12" cy="12" r="3" fill="currentColor"/><path d="M12 2v5M12 17v5M2 12h5M17 12h5" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.4" stroke-dasharray="2 3"/>',
 clock:'<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 6v6l4 3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 eye:'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3.5" fill="currentColor"/>',
 armor:'<path d="M8 3l4 2 4-2 4 3-2 4v10H6V10L4 6z" fill="currentColor" opacity=".9"/><path d="M9 11h6M9 15h6" stroke="#2a1d12" stroke-width="1.4"/>',
 bubble:'<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 9a5 5 0 014-2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="13" r="3" fill="currentColor"/>',
 counter:'<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M6 6l12 12" stroke="currentColor" stroke-width="2.2"/>',
 frost:'<path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 4l3 3 3-3M9 20l3-3 3 3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
 sun:'<circle cx="12" cy="12" r="4.5" fill="currentColor"/><path d="M12 1v4M12 19v4M1 12h4M19 12h4M4.2 4.2l2.8 2.8M17 17l2.8 2.8M4.2 19.8L7 17M17 7l2.8-2.8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 arcane:'<path d="M12 2l2.5 7.5H22l-6 4.5 2.3 7.5L12 17l-6.3 4.5L8 14 2 9.5h7.5z" fill="currentColor" opacity=".9"/>',
 ward:'<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="currentColor" opacity=".85"/>',
 sword:'<path d="M15 3h6v6L9.5 20.5 7 18l-3.5 3.5-1-1L6 17l-2.5-2.5z" fill="currentColor"/>',
 sword2:'<path d="M4 20L18 6M15 3h6v6" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M6 14l4 4" stroke="currentColor" stroke-width="2.4"/>',
 swords:'<path d="M4 3l10 10M3 4l1-1M20 3L10 13M21 4l-1-1M6 15l-3 3 3 3 3-3M18 15l3 3-3 3-3-3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 whirl:'<path d="M12 12c0-2 2-3 4-2 3 1 3 5 1 7-3 3-8 2-10-1-3-4-1-10 4-11 5-1 9 2 10 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
 axe:'<path d="M5 21L15 7" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><path d="M13 3c4 0 8 3 8 8-3 0-5-1-7-3l-3-1z" fill="currentColor"/>',
 heart:'<path d="M12 21s-8-5-8-11a4.5 4.5 0 018-3 4.5 4.5 0 018 3c0 6-8 11-8 11z" fill="currentColor"/>',
 skin:'<path d="M5 4c3 1 4 1 7 0 3 1 4 1 7 0v8c0 5-3 8-7 10-4-2-7-5-7-10z" fill="currentColor" opacity=".9"/><path d="M8 9h8M8 13h8" stroke="#2a1d12" stroke-width="1.5"/>',
 wall:'<path d="M3 6h18v14H3z" fill="currentColor"/><path d="M3 10h18M3 15h18M8 6v4M15 6v4M11 10v5M18 10v5M6 15v5M13 15v5" stroke="#2a1d12" stroke-width="1.4"/>',
 anvil:'<path d="M3 7h13c0 3 3 4 5 4v2h-6l-1 2h2v3H6v-3h2l-1-2C4 13 3 10 3 7z" fill="currentColor"/>',
 blood:'<path d="M12 2s7 8 7 13a7 7 0 01-14 0c0-5 7-13 7-13z" fill="currentColor"/>',
 drop:'<path d="M12 2s6 7 6 12a6 6 0 01-12 0c0-5 6-12 6-12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="15" r="2.5" fill="currentColor"/>',
 plus:'<path d="M12 3v18M3 12h18" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>',
 double:'<path d="M3 20L13 6M9 20L19 6" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><path d="M11 3h4v4M17 3h4v4" fill="none" stroke="currentColor" stroke-width="2"/>',
 banner:'<path d="M5 2v20" stroke="currentColor" stroke-width="2"/><path d="M6 3h13l-3 5 3 5H6z" fill="currentColor"/>',
 cross:'<path d="M10 2h4v6h6v4h-6v10h-4V12H4V8h6z" fill="currentColor"/>',
 halo:'<ellipse cx="12" cy="5" rx="7" ry="2.5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="13" r="4" fill="currentColor"/><path d="M5 22c1-4 4-5 7-5s6 1 7 5" fill="currentColor"/>',
 shield2:'<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="currentColor" opacity=".9"/><path d="M12 6v12M7 10h10" stroke="#2a1d12" stroke-width="2"/>',
 hand:'<path d="M8 13V5a1.5 1.5 0 013 0v6V3.5a1.5 1.5 0 013 0V11V5a1.5 1.5 0 013 0v9c0 4-3 8-7 8-3 0-5-2-6-5l-1.5-4a1.4 1.4 0 012.5-1z" fill="currentColor"/>',
 dagger:'<path d="M18 2l4 4-11 11-4-4z" fill="currentColor"/><path d="M6 12l6 6M8 16l-5 5" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
 target:'<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/>',
 skull:'<path d="M12 2a8 8 0 00-8 8c0 3 1 5 3 6v4h10v-4c2-1 3-3 3-6a8 8 0 00-8-8z" fill="currentColor"/><circle cx="9" cy="11" r="2" fill="#2a1d12"/><circle cx="15" cy="11" r="2" fill="#2a1d12"/><path d="M10 20v-3M14 20v-3" stroke="#2a1d12" stroke-width="1.4"/>',
 cloak:'<path d="M8 3h8l1 3c2 5 3 10 3 15-3-1-5-1-8 0-3-1-5-1-8 0 0-5 1-10 3-15z" fill="currentColor"/><circle cx="12" cy="6" r="2" fill="#2a1d12"/>',
 boot:'<path d="M8 3h6v9l5 3c1.5.8 2 2 2 3.5V20H5v-5c1-1 2-2 2-4z" fill="currentColor"/>',
 boot2:'<path d="M3 14l8-1 4-9 3 1-2 9 4 3-1 4H3z" fill="currentColor"/>',
 cloud:'<path d="M6 18a4 4 0 010-8 6 6 0 0111-1 4.5 4.5 0 011 9z" fill="currentColor"/><path d="M7 21l1-2M12 21l1-2M17 21l1-2" stroke="currentColor" stroke-width="1.6"/>',
 coin:'<circle cx="12" cy="12" r="9" fill="currentColor"/><circle cx="12" cy="12" r="6" fill="none" stroke="#2a1d12" stroke-width="1.5"/><path d="M12 8v8M9.5 10h4a1.5 1.5 0 010 3h-3a1.5 1.5 0 000 3h4" stroke="#2a1d12" stroke-width="1.4" fill="none"/>',
 flask:'<path d="M9 2h6M10 2v6L4.5 18a2.5 2.5 0 002.2 3.7h10.6a2.5 2.5 0 002.2-3.7L14 8V2" fill="currentColor"/>',
 bow:'<path d="M6 3c8 2 13 7 15 15" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M6 3L21 18M3 21l9-9" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>',
 rain:'<path d="M4 3l3 6M10 3l3 6M16 3l3 6M5 11l3 6M11 11l3 6M17 11l3 6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M2 21h20" stroke="currentColor" stroke-width="2"/>',
 arrow:'<path d="M3 21L19 5" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><path d="M13 4h8v8z" fill="currentColor"/><path d="M3 16l2 3 3 2" stroke="currentColor" stroke-width="2" fill="none"/>',
 wolf:'<path d="M4 3l4 5h8l4-5v9l-3 4-2 5h-6l-2-5-3-4z" fill="currentColor"/><circle cx="9.5" cy="11" r="1.3" fill="#2a1d12"/><circle cx="14.5" cy="11" r="1.3" fill="#2a1d12"/>',
 wolf2:'<path d="M2 5l3 3h5l3-3v6l-2 3-1 3H6l-1-3-3-3z" fill="currentColor"/><path d="M11 9l3 3h5l3-3v6l-2 3-1 3h-4l-1-3-3-3z" fill="currentColor" opacity=".7"/>',
 fang:'<path d="M4 4c3 1 5 1 8 0 3 1 5 1 8 0-1 4-2 6-4 7l-1 9-3-7-3 7-1-9C6 10 5 8 4 4z" fill="currentColor"/>',
 track:'<ellipse cx="8" cy="15" rx="3" ry="4" fill="currentColor"/><ellipse cx="16" cy="8" rx="3" ry="4" fill="currentColor"/><circle cx="5" cy="9" r="1.5" fill="currentColor"/><circle cx="13" cy="2.5" r="1.5" fill="currentColor"/>',
 trap:'<path d="M3 15h18M5 15l2-6 2 6 2-6 2 6 2-6 2 6 2-6" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="19" r="2" fill="currentColor"/>',
 quill:'<path d="M20 3c-7 1-12 6-14 13l-2 5 5-2c7-2 11-8 11-16z" fill="currentColor"/>',
 thunder:'<path d="M11 2L4 14h6l-2 8 10-13h-6l3-7z" fill="currentColor"/>',
 leaf:'<path d="M20 4C9 4 4 9 4 16c0 2 1 4 1 4s2-1 4-1c7 0 11-6 11-15z" fill="currentColor"/><path d="M5 20L15 9" stroke="#2a1d12" stroke-width="1.5"/>',
 palm:'<path d="M7 21v-8l-3-4 2-1 3 3V4a1.5 1.5 0 013 0v7V3a1.5 1.5 0 013 0v8V5a1.5 1.5 0 013 0v10c0 3-2 6-5 6z" fill="currentColor"/><circle cx="20" cy="4" r="2" fill="none" stroke="currentColor" stroke-width="1.4"/>',
 lotus:'<path d="M12 4c2 3 3 6 0 12-3-6-2-9 0-12zM3 9c4 0 7 3 9 7-5 0-8-3-9-7zM21 9c-4 0-7 3-9 7 5 0 8-3 9-7z" fill="currentColor"/><path d="M4 19h16" stroke="currentColor" stroke-width="2"/>',
 gem:'<path d="M6 3h12l4 6-10 12L2 9z" fill="currentColor"/><path d="M2 9h20M9 3l3 6 3-6M12 9v12" stroke="#2a1d12" stroke-width="1.2" fill="none"/>',
 wind:'<path d="M3 8h12a3 3 0 10-3-3M3 13h16a3 3 0 11-3 3M3 18h8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
 mask:'<path d="M3 5c6 2 12 2 18 0 0 9-4 15-9 15S3 14 3 5z" fill="currentColor"/><path d="M7 10c1-1 2-1 3 0M14 10c1-1 2-1 3 0M9 15c2 1 4 1 6 0" stroke="#2a1d12" stroke-width="1.6" fill="none"/>',
 note:'<path d="M9 18V5l11-2v12" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="6.5" cy="18" r="3" fill="currentColor"/><circle cx="17.5" cy="15" r="3" fill="currentColor"/>',
 rapier:'<path d="M3 21L20 4" stroke="currentColor" stroke-width="1.8"/><circle cx="6" cy="18" r="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M3 15l6 6" stroke="currentColor" stroke-width="2"/>',
 thorn:'<path d="M4 20C8 14 12 10 20 4" stroke="currentColor" stroke-width="2.4" fill="none"/><path d="M8 15l-3-1M11 11l-1-3M14 9l3 1M16 7l0-3M10 13l3 1" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 bramble:'<path d="M3 20c3-6 5-6 9 0M10 20c3-7 6-7 11 0M6 14l-2-3M8 14l1-3M15 13l-1-3M18 13l2-3" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"/>',
 storm:'<path d="M6 13a4 4 0 010-8 6 6 0 0111-1 4.5 4.5 0 011 9z" fill="currentColor"/><path d="M12 13l-3 5h4l-2 5" stroke="currentColor" stroke-width="2" fill="none"/>',
 bear:'<circle cx="6" cy="6" r="3" fill="currentColor"/><circle cx="18" cy="6" r="3" fill="currentColor"/><path d="M12 5c5 0 8 4 8 9s-4 8-8 8-8-3-8-8 3-9 8-9z" fill="currentColor"/><circle cx="9" cy="12" r="1.3" fill="#2a1d12"/><circle cx="15" cy="12" r="1.3" fill="#2a1d12"/><ellipse cx="12" cy="16" rx="2.5" ry="1.8" fill="#2a1d12"/>',
 claw:'<path d="M5 21C6 13 9 7 14 3M10 21c1-7 3-12 8-16M15 21c0-5 2-9 6-12" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
 flower:'<circle cx="12" cy="8" r="3.5" fill="currentColor"/><circle cx="7.5" cy="11" r="3.5" fill="currentColor"/><circle cx="16.5" cy="11" r="3.5" fill="currentColor"/><circle cx="12" cy="10.5" r="2" fill="#2a1d12"/><path d="M12 14v8" stroke="currentColor" stroke-width="2"/>',
 rage:'<path d="M4 6l4 4M20 6l-4 4" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><path d="M12 7c5 0 8 4 8 8s-3 7-8 7-8-3-8-7 3-8 8-8z" fill="currentColor"/><path d="M8 16h8l-2 3h-4z" fill="#2a1d12"/>',
 horn:'<path d="M3 9c6 0 12-3 18-7v20c-6-4-12-7-18-7z" fill="currentColor"/>',
 hammer:'<path d="M3 21l9-9" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><path d="M10 6l5-5 8 8-5 5z" fill="currentColor"/>',
 bones:'<path d="M7 7l10 10M17 7L7 17" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><circle cx="5.5" cy="5.5" r="2" fill="currentColor"/><circle cx="18.5" cy="18.5" r="2" fill="currentColor"/><circle cx="18.5" cy="5.5" r="2" fill="currentColor"/><circle cx="5.5" cy="18.5" r="2" fill="currentColor"/>',
 bones2:'<path d="M8 3a5 5 0 00-5 5c0 2 1 3 2 4v3h6v-3c1-1 2-2 2-4a5 5 0 00-5-5zM16 9a5 5 0 00-5 5c0 2 1 3 2 4v3h6v-3c1-1 2-2 2-4a5 5 0 00-5-5z" fill="currentColor"/>',
 book:'<path d="M4 4h7c1 0 1 1 1 1v15s0-1-1-1H4zM20 4h-7c-1 0-1 1-1 1v15s0-1 1-1h7z" fill="currentColor"/>',
 dawn:'<path d="M2 18h20" stroke="currentColor" stroke-width="2"/><path d="M6 18a6 6 0 0112 0z" fill="currentColor"/><path d="M12 4v4M4.5 8.5l2.5 2.5M19.5 8.5L17 11M2 14h3M19 14h3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'};
const ski=(k,sz=30)=>`<svg viewBox="0 0 24 24" width="${sz}" height="${sz}" aria-hidden="true">${SKI[k]||SKI.arcane}</svg>`;
let skSel=null,skTab=0;
function skDetail(h,id){const T=SKT[h.cls],s=T.sk[id],r=skR(h,id),cap=skCap(h,s),miss=(s.req||[]).filter(q=>!skR(h,q)),tc=T.tabs[s.tab].c;
 const cn=skCan(h,id),warn=r?'':h.lvl<s.lvl?`Niveau ${s.lvl} requis.`:miss.length?`Il faut d'abord ${miss.map(q=>T.sk[q].n).join(', ')}.`:'';
 const capm=r>=cap&&r<SK_MAX&&h.lvl>=s.lvl?`Rang max pour ton niveau : ${cap}. Prochain rang au niveau ${s.lvl+r}.`:'';
 return `<div class="skdi" style="--tc:${tc}">${ski(s.ic,52)}</div><h4>${s.n}</h4><div class="skrk">${s.pas?'Passif':'Actif'} · Rang ${r} / ${SK_MAX}</div><div class="skdiv"></div><p>${s.d}</p><div class="skdiv"></div>
 ${r?`<p class="sksub">Rang actuel :</p><p class="skval">${s.v(r)}</p>`:''}${r<SK_MAX?`<p class="sksub">${r?'Au rang suivant :':'Au rang 1 :'}</p><p class="skval">${s.v(r+1)}</p>`:''}
 ${s.act?`<p class="sksub">Coût :</p><p class="skval">${s.act.c?s.act.c+' énergie':'gratuit'}${s.act.sig?' · charges par repos':''}</p>`:''}
 ${s.syn?`<div class="sksyn"><b>Synergies</b>${s.syn.map(([q,p])=>`<div>${T.sk[q].n} : +${p} % par point <span>(${skR(h,q)})</span></div>`).join('')}</div>`:''}
 ${(s.req||[]).length?`<p class="sksub">Prérequis :</p><p class="skval">${s.req.map(q=>T.sk[q].n).join(', ')}</p>`:''}
 <div class="skreq"><span>Niveau requis :</span><b>${s.lvl}</b></div>${warn?`<p class="skwarn">${warn}</p>`:''}${capm?`<p class="skwarn" style="color:#d8c9a6!important;font-weight:400">${capm}</p>`:''}
 <button class="skbtn" data-a="sklearn" data-v="${id}" ${cn?'':'disabled'}><span>✚</span> Apprendre</button>`}
function skHtml(h){const T=SKT[h.cls],pts=skPts(h),ids=Object.keys(T.sk);if(!skSel||!T.sk[skSel])skSel=ids[0];const cost=respecCost(h),cu=C&&!C.over?C.a:null,hp=cu?cu.hp:h.hp,mp=cu?cu.mp:h.mp;
 const col=(tab,i)=>{const mine=ids.filter(id=>T.sk[id].tab===i),tp=mine.reduce((a,id)=>a+skR(h,id),0);
  const arrows=mine.flatMap(id=>(T.sk[id].req||[]).filter(q=>T.sk[q].tab===i).map(q=>{const a=T.sk[q],b=T.sk[id],x1=a.col*100+50,y1=a.row*100+64,x2=b.col*100+50,y2=b.row*100+8;return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/><polygon points="${x2-9},${y2-12} ${x2+9},${y2-12} ${x2},${y2}"/>`})).join('');
  return `<div class="skcol${i===skTab?' skon':''}" style="--tc:${tab.c}"><div class="skth"><span class="skem">${ski(tab.ic,40)}</span><b>${tab.n}</b><span class="skpt">${tp}</span></div><div class="skgrid"><svg class="skarr" viewBox="0 0 300 600" preserveAspectRatio="none">${arrows}</svg>${mine.map(id=>{const s=T.sk[id],r=skR(h,id),lock=h.lvl<s.lvl||(s.req||[]).some(q=>!skR(h,q)),cn=skCan(h,id);
   return `<button class="sktile${r?' skhas':''}${lock&&!r?' sklock':''}${cn?' skcan':''}${skSel===id?' sksel':''}" style="left:${(s.col+.5)/3*100}%;top:${(s.row*100+36)/6}%" data-a="sksel" data-v="${id}" aria-label="${esc(s.n)}, rang ${r} sur ${SK_MAX}"><span class="skic">${ski(s.ic,32)}</span><span class="skn">${r}/${SK_MAX}</span><span class="sklv">${s.lvl}</span><span class="sklb">${s.n}</span></button>`}).join('')}</div></div>`};
 const orb=(cls,v,m,l)=>`<div class="skorb ${cls}" title="${l}"><i style="height:${clamp(v/m*100,0,100)}%"></i><span>${v}<small>/${m}</small></span></div>`;
 return `<div class="skwin" id="talents"><div class="skhead"><div class="skplaque"><span class="skorn">❦</span><h3>Arbre de compétences</h3><span class="skorn">❦</span></div><div class="skcx"><span class="cx">[ CODEX ]</span> ${pts?`Tu as <b>${pts}</b> point${pts>1?'s':''} de compétence à placer.`:'Aucun point à placer.'} Tu en gagnes un à chaque niveau. Une compétence s'ouvre à son niveau (petit chiffre) si ses prérequis ont au moins un point. Dix rangs au maximum, et un rang de plus par niveau gagné.</div></div>
 <div class="sktabs">${T.tabs.map((t,i)=>`<button data-a="sktab" data-v="${i}" class="${i===skTab?'on':''}" style="--tc:${t.c}">${t.n}</button>`).join('')}</div>
 <div class="skbody"><div class="skcols">${T.tabs.map(col).join('')}</div><div class="skdet">${skDetail(h,skSel)}</div></div>
 <div class="skfoot">${orb('skred',hp,maxHP(h),'PV')}<div class="skmid"><b>${pts}</b> point${pts>1?'s':''} restant${pts>1?'s':''}${skSpent(h)?`<button data-a="skreset" ${h.gold<cost?'disabled':''}>Réapprendre · ${cost} or</button>`:''}</div>${orb('skblue',mp,maxMP(h),'Énergie')}</div></div>`}
