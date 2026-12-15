import re
P='/home/claude/guildedragon/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
rep("const MIMG={'Grishnak':['grishnak','45% 40%'],","const MIMG={'Ogre':['ogre','50% 22%'],'Gnoll':['gnoll','55% 22%'],'Grishnak':['grishnak','50% 20%'],")
rep("'La Matriarche kobold':['matriarche','50% 35%']","'La Matriarche kobold':['matriarche','50% 22%']")
rep("'Gobelin':['gobelin','40% 35%'],'Loup':['loup','55% 40%']","'Gobelin':['gobelin','42% 30%'],'Loup':['loup','62% 35%']")
rep("const CIMG={coffre:'50% 55%',","const CIMG={coffre:'50% 42%',")
# new card
m=re.search(r" const\{a\}=C,cur=C\.over\?null:C\.b,card=\(x,f\)=>\{.*?\n",s)
old=m.group(0)
new=r""" const{a}=C,cur=C.over?null:C.b,card=(x,f)=>{const dead=x.hp<=0,sel=f&&x===cur&&C.foes.length>1,me=x===C.a&&x.isH&&!f,im=me?{src:esc(S.hero.portrait||'hero.jpg'),pos:'50% 15%'}:!x.av&&monImg(x.name);
  const art=im?`<img src="${im.src}" alt="${esc(x.name)}" style="object-position:${im.pos}">`:`<div class="fcph">${x.av?avSvg(x.av,96):'<span aria-hidden="true">☠</span>'}</div>`;
  return `<div class="card fc${sel?' fsel':''}${x.charge&&!dead?' fchg':''}${dead?' fdead':''}${C.shake===x?' shk':''}"><div class="fcimg">${art}${sel?'<span class="fctgt">◎ Cible</span>':''}${dead?'<span class="fcdead">Vaincu</span>':''}<div class="fcname"><b>${esc(x.name)}</b><span>${x.race?raceN(x)+' '+clsN(x).toLowerCase()+' · ':''}niv. ${x.lvl} · ${me?tip('CA '+effCA(x),why(S.hero,'ca',x)):'CA '+effCA(x)}${x.bf.ca?` <b>(${sg(x.bf.ca)})</b>`:''}</span></div></div>${dead?'':fxTags(x)}${dead?'':'<div class="cbars"><div>'+barH('PV',x.hp,x.maxhp,'var(--hp)')+'</div>'+(x.maxmp?'<div>'+barH('Énergie',x.mp,x.maxmp,'var(--en)')+'</div>':'')+'</div>'}${f&&C.foes.length>1&&!dead&&!C.over&&!sel?`<button data-a="tgt" data-v="${C.foes.indexOf(x)}">Cibler</button>`:''}</div>`};
"""
s=s.replace(old,new)
rep("""<div class="fight" style="grid-template-columns:minmax(0,1fr) auto minmax(0,${C.foes.length>1?2:1}fr)"><div class="hcard">""",
    """<div class="fight" style="--fw:${[0,250,225,205,180,160][Math.min(5,C.foes.length)]}px;--n:${Math.min(3,C.foes.length)}"><div class="hcard">""")
css=r"""
/* combat : illustrations mises en valeur */
.fight{grid-template-columns:auto auto minmax(0,1fr)!important;align-items:center!important}
.fight .foes{display:flex!important;flex-wrap:wrap;gap:12px!important;align-items:flex-start}
.fight .card.fc{padding:0!important;overflow:hidden;width:var(--fw);display:flex;flex-direction:column;margin:0}
.fight .hcard .card.fc{width:200px}
.fc .fcimg{position:relative;aspect-ratio:3/4;background:#14100b;overflow:hidden;border-bottom:1px solid #8f6d36}
.fc .fcimg img{width:100%;height:100%;object-fit:cover;display:block;transition:filter .4s,transform .4s}
.fc:not(.fdead):hover .fcimg img{transform:scale(1.03)}
.fc .fcph{width:100%;height:100%;display:grid;place-items:center;background:radial-gradient(circle at 50% 40%,#4a3a26,#14100b);font-size:72px;color:#c9b896}
.fc .fcname{position:absolute;left:0;right:0;bottom:0;padding:34px 10px 8px;background:linear-gradient(rgba(10,7,4,0),rgba(10,7,4,.92) 55%);color:#f3e9d8}
.fc .fcname b{display:block;font-size:17px;line-height:1.15;text-shadow:0 1px 3px #000}
.fc .fcname>span{font-size:13px;color:#e8d9b4}
.fc .fcname .tip,.fc .fcname [tabindex]{color:#f3e9d8}
.fc>.row{margin:6px 8px 0!important}
.fc .cbars{padding:6px 10px 4px}
.fc [data-a=tgt]{margin:2px 10px 10px!important;min-height:34px!important;width:auto!important}
.fc.fsel{border-color:#c38a24!important;box-shadow:0 0 0 3px #e9b54e,0 0 22px #e9b54e99!important;background:#f3e4bf}
.fc.fchg{border-color:#a3231b!important;box-shadow:0 0 0 3px #e0453a,0 0 22px #e0453a99!important}
.fc.fdead{opacity:.8}.fc.fdead img{filter:grayscale(1) brightness(.55)}
.fctgt{position:absolute;top:8px;left:8px;background:#e9b54e;color:#2a1f14;font-weight:700;font-size:12px;border-radius:999px;padding:2px 9px;box-shadow:0 1px 4px #0008}
.fcdead{position:absolute;top:38%;left:0;right:0;text-align:center;font-size:22px;font-weight:700;color:#f3e9d8;letter-spacing:3px;text-transform:uppercase;text-shadow:0 2px 6px #000}
@media(max-width:560px){
 .fight{display:flex!important;flex-direction:column}
 .fight .foes{display:grid!important;grid-template-columns:repeat(var(--n),minmax(0,1fr))!important;gap:8px!important}
 .fight .card.fc{width:auto}
 .fc .fcimg{max-height:250px}
 .fight .foes .fc .fcname{padding:26px 7px 6px}.fight .foes .fc .fcname b{font-size:14px}.fight .foes .fc .fcname>span{font-size:11px}
 .fight .hcard .card.fc{width:auto;display:grid;grid-template-columns:92px minmax(0,1fr);align-items:center}
 .fight .hcard .fc .fcimg{aspect-ratio:auto;height:118px;border-bottom:0;border-right:1px solid #8f6d36;grid-row:1/span 3}
 .fight .hcard .fc .fcname{position:static;background:none;color:inherit;padding:8px 10px 0}.fight .hcard .fc .fcname b{color:inherit;text-shadow:none}.fight .hcard .fc .fcname>span{color:#6b5a40}
 .fight .hcard .fc>*:not(.fcimg){grid-column:2}
}
"""
i=s.find('</style>');s=s[:i]+css+s[i:]
open(P,'w').write(s);print('ok')
