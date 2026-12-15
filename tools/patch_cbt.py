import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
# icons
ICO=r'''/* icônes des boutons de combat */
const CI={
 sword:'<path d="M14.5 3H21v6.5L10 20.5 7.5 18 3 22l-1-1 4-4.5L3.5 14z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M5 13l6 6M17 7l-7 7" stroke="currentColor" stroke-width="1.8"/>',
 swirl:'<path d="M12 12c0-1.5 1.5-2.5 3-2 2 .7 2.4 3.4 1 5-1.8 2.1-5.3 2-7-.2-2.2-2.8-1-6.8 2.2-8 3.8-1.4 8 .9 8.9 4.8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/>',
 heal:'<path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 9v6M9 12h6" stroke="currentColor" stroke-width="1.8"/>',
 star:'<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>',
 burst:'<path d="M12 2v5M12 17v5M2 12h5M17 12h5M4.9 4.9l3.5 3.5M15.6 15.6l3.5 3.5M4.9 19.1l3.5-3.5M15.6 8.4l3.5-3.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="12" r="2.6" fill="currentColor"/>',
 shield:'<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M12 5v14" stroke="currentColor" stroke-width="1.4"/>',
 flask:'<path d="M9 2h6M10 2v6L4.5 18a2.5 2.5 0 002.2 3.7h10.6a2.5 2.5 0 002.2-3.7L14 8V2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M7 15h10" stroke="currentColor" stroke-width="1.6"/>',
 flee:'<path d="M4 5l7 7-7 7M12 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
 crossed:'<path d="M4 3l9 9M3 4l1-1M20 3l-9 9M21 4l-1-1M6.5 14.5l-3 3 3 3 3-3M17.5 14.5l3 3-3 3-3-3M8 13l3 3M16 13l-3 3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'};
const ci=(k,sz=22)=>`<svg viewBox="0 0 24 24" width="${sz}" height="${sz}" aria-hidden="true" class="ci">${CI[k]}</svg>`;
const abIco=x=>x.h?'heal':x.once?'star':x.aoe?'burst':(x.c===0||/sort|Sort|\+ (INT|SAG|CHA)/.test(x.d))?'swirl':'sword';
const cbtn=(attrs,icon,title,sub,cls='')=>`<button ${attrs} class="cb ${cls}"><span class="cbi">${ci(icon)}</span><span class="cbt">${title}${sub?`<small>${sub}</small>`:''}</span></button>`;
'''
rep("V.combat=()=>{",ICO+"V.combat=()=>{")
# actions
m=re.search(r"else\{const D=C\.busy\?'disabled':'';acts=`<button class=\"main\" data-a=\"act\" data-v=\"atk\".*?\n",s)
old=m.group(0)
new=r"""else{const D=C.busy?'disabled':'';const ab=a.abs.filter(x=>x.l<=a.lvl);
  acts=cbtn(`data-a="act" data-v="atk" ${D}`,'sword','Attaquer',`${a.dmg.join('d')}${sg(a.db)} dmg${a.bf.die?' +1d'+a.bf.die:''} · ${sg(a.atk+(a.bf.atk||0))} att.`,'main')
  +`<div class="cgrp">${ab.map(x=>{const i=a.abs.indexOf(x),ac=abCost(a,x),sig=x.sig?chgLeft(h,x):-1,mx=x.sig?chgMax(h,x):0,off=a.mp<ac||(x.once&&a.bf[x.once])||sig===0;
   return cbtn(`data-a="act" data-v="ab${i}" ${off?'disabled':D} title="${esc(x.d)}"`,abIco(x),`${x.n}${x.once&&a.bf[x.once]?' (actif)':''}${x.sig?` <span class="pips" aria-label="${sig} charge${sig>1?'s':''} sur ${mx}">${'●'.repeat(sig)}${'○'.repeat(mx-sig)}</span>`:''}`,`${(x.sh||SH[x.n]||(()=>''))(a)}${ac?` · ${ac} én.`:' · gratuit'}`)}).join('')}</div>`
  +`<div class="cutil">${POTS.filter(([k])=>h.pots[k]>0).map(([k,l])=>cbtn(`data-a="act" data-v="pot${k}" ${D}`,'flask',l,`×${h.pots[k]}`)).join('')}${cbtn(`data-a="act" data-v="def" ${D}`,'shield','Se défendre',`½ dégâts${CASTERS.includes(a.cls)?'':' · +2 én.'}`)}${C.o.noFlee?'':cbtn(`data-a="act" data-v="flee" ${D}`,'flee',C.o.kind==='pvp'?'Abandonner':'Fuir','')}</div>`}
"""
s=s.replace(old,new)
# top bar + scene background
rep("""return `<div class="ctop"><button data-a="sidetog" class="sidetog\"""","""const bgi=(C.foes.find(f=>f.hp>0&&!f.av&&monImg(f.name))||C.foes.find(f=>!f.av&&monImg(f.name)));
 return `<div class="ctop"><div class="cturn">${ci('crossed',26)}<span>Tour ${C.turn}</span></div><button data-a="sidetog" class="sidetog\"""")
rep("""<div class="fight${C.foes.length===1?' fn1':''}" style="--fw:""","""<div class="fight${C.foes.length===1?' fn1':''}" style="--bg:url('${bgi?monImg(bgi.name).src:'banner2.jpg'}');--fw:""")
rep("""<div class="vs">contre</div>""","""<div class="vs" aria-label="contre"><span>VS</span></div>""")
css=r"""
/* ===== combat : scène + panneaux (maquettes) ===== */
#main.vcombat>.ctop{display:flex;align-items:center;justify-content:center;position:relative;margin:-4px 0 10px}
#main.vcombat>.ctop .sidetog{position:absolute;right:0;top:50%;transform:translateY(-50%)}
.cturn{display:flex;align-items:center;gap:10px;font-size:26px;font-weight:700;color:#2a1f14;letter-spacing:.02em}
.cturn::before,.cturn::after{content:'';display:block;width:min(22vw,260px);height:2px;background:linear-gradient(90deg,transparent,#8c5d17)}
.cturn::after{background:linear-gradient(90deg,#8c5d17,transparent)}
.cturn .ci{color:#8c5d17}
#main.vcombat .fight{position:relative;isolation:isolate;overflow:hidden;border:2px solid #8c5d17;border-radius:10px;padding:18px 18px 16px;background:#120c07;box-shadow:0 0 0 1px #e9b54e44 inset,0 6px 18px #0005}
#main.vcombat .fight::before{content:'';position:absolute;inset:-40px;background:var(--bg) center 30%/cover no-repeat;filter:blur(16px) brightness(.55) saturate(1.15);z-index:-2}
#main.vcombat .fight::after{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,transparent 35%,#0b0704cc 100%),linear-gradient(transparent 60%,#0b0704aa);z-index:-1}
#main.vcombat .fight .card.fc{background:linear-gradient(#21170ee6,#140d08ee);border:2px solid #b8862f;color:#f3e9d8;box-shadow:0 4px 14px #000a}
#main.vcombat .fight .fc .lbl{color:#e8d9b4}
#main.vcombat .fight .fc .bar{background:#3a2a1a;border-color:#6b4f2a}
#main.vcombat .fight .fc .tag{background:#2a1d12;color:#f0e0bb;border-color:#8c5d17}
#main.vcombat .fight .fc.fsel{background:linear-gradient(#3a2810e6,#1c120aee)}
#main.vcombat .fight .fc [data-a=tgt]{background:linear-gradient(#3a2a1a,#1d140c);color:#f3e9d8;border:1px solid #b8862f}
#main.vcombat .fight .vs{display:grid;place-items:center;width:74px;height:74px;font-style:normal}
#main.vcombat .fight .vs span{font-size:34px;font-weight:800;color:#f2c55a;letter-spacing:-.02em;text-shadow:0 2px 0 #5a3a10,0 0 14px #e9b54e88,0 3px 8px #000;font-family:Georgia,serif}
#main.vcombat .fight .vs::before{content:'';position:absolute;width:64px;height:64px;border:2px solid #e9b54e88;border-radius:50%;transform:rotate(45deg);box-shadow:0 0 18px #e9b54e44}
#main.vcombat .fight .vs{position:relative}
/* journal en parchemin */
#main.vcombat>.log{background:#f6ecd4;border:2px solid #b8862f;box-shadow:0 0 0 4px #f6ecd4 inset,0 0 0 5px #d8bf8a inset;border-radius:8px;padding:12px 16px}
.log>div{position:relative;padding-left:28px!important}
.log>div::before{position:absolute;left:2px;top:4px;width:20px;text-align:center;font-variant-emoji:text;color:#8c5d17;font-weight:700}
.log>.hit::before{content:'⚔'}.log>.miss::before{content:'↺';color:#8a7a60}.log>.heal::before{content:'✚';color:#a3197a}.log>.sys::before{content:'ℹ';font-style:normal}.log>.bad::before{content:'✖';color:#b3121b}.log>.warn::before{content:'⚠';color:#b3121b}.log>.bossin::before{content:'☠';color:#7a1d10}
/* boutons d'action */
#main.vcombat .cside>.acts{display:flex!important;flex-direction:column;gap:8px}
#main.vcombat .cside .cgrp{display:grid;grid-template-columns:1fr 1fr;gap:8px}
#main.vcombat .cside .cutil{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px}
.cb{display:flex!important;align-items:center;gap:10px;text-align:left;line-height:1.15;width:100%;margin:0!important;padding:8px 12px!important;min-height:52px;background:linear-gradient(#2e2218,#17110b)!important;color:#f3e9d8!important;border:1px solid #b8862f!important;border-radius:8px!important;box-shadow:0 0 0 1px #00000066 inset,0 2px 4px #0006}
.cb:hover:not([disabled]){border-color:#f2c55a!important;box-shadow:0 0 0 1px #f2c55a55 inset,0 0 10px #e9b54e55}
.cb .cbi{flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#0d0906;border:1px solid #8c5d17;color:#f2c55a}
.cb .cbt{display:flex;flex-direction:column;font-weight:700;font-size:16px;min-width:0}
.cb .cbt small{font-weight:400;font-size:12.5px;color:#d8c9a6;margin-top:2px}
.cb.main{background:linear-gradient(#f4c662,#c98d2a)!important;color:#2a1a08!important;border-color:#f7dc8f!important;min-height:58px;box-shadow:0 0 0 1px #fff3 inset,0 0 14px #e9b54e66}
.cb.main .cbt{font-size:20px}.cb.main .cbt small{color:#4a3210}
.cb.main .cbi{background:#2a1a08;color:#f2c55a}
.cb[disabled]{opacity:.42;filter:grayscale(.4)}
.cb .pips{color:#f2c55a}
@media(max-width:560px){.cturn{font-size:20px}.cturn::before,.cturn::after{width:40px}#main.vcombat .fight{padding:10px}#main.vcombat .fight .vs{display:none}.cb{min-height:48px;padding:6px 8px!important;gap:8px}.cb .cbi{width:28px;height:28px}.cb .cbt{font-size:14.5px}}
"""
i=s.find('</style>');s=s[:i]+css+s[i:]
open(P,'w').write(s);print('ok')
