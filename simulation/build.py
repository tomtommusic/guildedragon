import re,os
H=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(H,'..','index.html')).read()
js=re.findall(r'<script>\n(\{[\s\S]*?)</script>',s)[-1]
i=js.index("\nload();\n")
js=js[:i]+"\nglobalThis.G={heroFx,makeUnique,UNIQ,CA,ATK,DB,abcDo,ABC,abL,doDefend,abyssDJ,abMod,abL,get S(){return S},set S(v){S=v},get C(){return C},BAL,gateBoss,bossFoes,curioDo,campDo,pickCurio,CURIOS,gateSetup,roomRegen,djRooms,djBoss,findDJ,SEALED,xpFor,lootRar,newHero,makeItem,combatant,startFight,enemyTurn,check,alive,pack,packSize,mkMon,mkBoss,weak,MON,DJ,genGates,CL,potRoll,heal,maxHP,maxMP,RK,RKMIN,rIdx,d,R,pick,clamp,mod,eff,swing,ST,talFx,TREES,TAB,abList,chgLeft,chgMax,restChg,abCost,talPts,CASTERS,cdie,spell,talTxt,talHtml,get V(){return V},get H(){return H},render,reward,abPackSize,pickCurio,curioDo,SKT,skAuto,hasSK,enc,MHIDE,trOf,ZONES,elite,mpool,MTR,redGate,REDR,weekId,grimAmbush,SERR,TITANS,wbTitan,WB,wbMon,swAct,parAct};\n}"
stub='''const el=new Proxy({},{get:(t,k)=>k==='classList'?{toggle(){},contains(){return false},add(){},remove(){}}:k==='getBoundingClientRect'?()=>({top:0,height:0}):k==='style'?{setProperty(){}}:(typeof k==='string'&&['insertAdjacentHTML','scrollIntoView','addEventListener'].includes(k))?()=>{}:t[k],set:(t,k,v)=>{t[k]=v;return true}});
globalThis.document={body:el,querySelector:()=>el,querySelectorAll:()=>[],addEventListener(){},createElement:()=>el};
globalThis.window={scrollTo(){},scrollY:0};globalThis.localStorage={getItem:()=>null,setItem(){}};
globalThis.MutationObserver=class{observe(){}};
globalThis.location={search:'',protocol:'file:',hostname:''};globalThis.matchMedia=()=>({matches:false});globalThis.innerWidth=1200;globalThis.innerHeight=900;
'''
open(os.path.join(H,'game.js'),'w').write(stub+js)
