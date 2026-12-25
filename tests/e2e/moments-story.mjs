// The story's biggest scenes played where the story puts them, line by line, by pad, with a picture of each: the tour (Parts 1 to 10), then the last
// hour from the top of the Spire to carrying on after the last card, once for each ending. Written by the round 2 auditor.
// node moments-story.mjs tour | choices | a | b | c
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http"; import { readFile, mkdir } from "node:fs/promises"; import { extname, join } from "node:path";
const root=new URL("../../dist-godlee/",import.meta.url).pathname, types={".html":"text/html",".js":"text/javascript",".css":"text/css",".json":"application/json",".mp3":"audio/mpeg",".webp":"image/webp"};
const server=createServer(async(q,r)=>{try{const b=await readFile(join(root,decodeURIComponent(new URL(q.url,"http://x").pathname).replace(/\/$/,"/index.html")));r.writeHead(200,{"content-type":types[extname(q.url.split("?")[0].replace(/\/$/,"/index.html"))]??"application/octet-stream"});r.end(b);}catch{r.writeHead(404);r.end();}}).listen(0);
const A=0,B=1,X=2,Y=3,LB=4,RB=5,UP=12,DOWN=13,LEFT=14,RIGHT=15;
async function start(query,dir){
  await mkdir("test-results",{recursive:true}); const browser=await chromium.launch({...(process.platform==="darwin"?{channel:"chromium"}:{}),args:["--autoplay-policy=no-user-gesture-required",...(process.platform==="darwin"?["--use-angle=metal"]:[])]});
  const ctx=await browser.newContext({viewport:{width:1920,height:1080}}); const page=await ctx.newPage(); const errors=[];
  page.on("pageerror",e=>{errors.push(e.message);console.log("PAGEERROR",e.message)}); page.on("console",m=>m.type()==="error"&&!/favicon/.test(m.location()?.url??"")&&errors.push(m.text().slice(0,200)+" "+(m.location()?.url??"")));
  await page.addInitScript(()=>{const pad={id:"Xbox",index:0,connected:true,mapping:"standard",timestamp:0,axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,touched:false,value:0}))};window.__pad=pad;navigator.getGamepads=()=>[pad,null,null,null];});
  const url=`http://127.0.0.1:${server.address().port}/`; await page.goto(url+query); await page.waitForFunction(()=>window.__lull?.explore,null,{timeout:90000});
  const set=(i,on)=>page.evaluate(([i,on])=>{const b=window.__pad.buttons[i];b.pressed=on;b.value=on?1:0;},[i,on]);
  const wait=ms=>page.waitForTimeout(ms);
  const btn=async(i,ms=80)=>{await set(i,true);await wait(ms);await set(i,false);await wait(50);};
  const t0=Date.now(); let n=0; const sec=()=>((Date.now()-t0)/1000).toFixed(1);
  const shot=async name=>{const f=`test-results/${dir}-${String(n++).padStart(3,"0")}-${name}.jpg`;await page.screenshot({path:f,type:"jpeg",quality:75});return f;};
  const st=()=>page.evaluate(()=>{const l=window.__lull,t=l.game.scenes.top,e=l.explore(),s=l.scene();return{top:t.id,phase:t.phase,cut:t.id==="cutscene"?t.def.id:"",sh:t.id==="cutscene"?t.shot:-1,sn:t.id==="cutscene"?t.def.shots.length:0,st:t.st,held:s.held?s.held.sc.def.id+":"+s.held.lines:"",dialog:e.dialog,choosing:e.choosing,busy:e.busy,fading:e.fading,ended:e.ended,map:e.map,stage:e.stage,obj:e.objective,note:e.note,toast:s.toastLabel?.text??"",mus:l.sound?.current??l.sound?.now??""}});
  const text=()=>page.evaluate(()=>{const o=[];const w=c=>{if(c.visible===false||c.alpha===0)return;if(typeof c.text==="string"&&c.text){const b=c.getBounds();const r=b.rectangle??b;o.push({t:c.text,x:Math.round(r.x),y:Math.round(r.y),r:Math.round(r.x+r.width),b:Math.round(r.y+r.height),px:Math.round((c.style?.fontSize??0)*(c.worldTransform?.d??1)*10)/10})}(c.children||[]).forEach(w)};w(window.__lull.game.scenes.top.view);return{W:window.__lull.game.width,H:window.__lull.game.height,o}});
  // report text that is small (css px at 1080p <24) or outside the 5% margin
  const check=async name=>{const{W,H,o}=await text();const z=1920/W;for(const e of o){const out=e.x<W*.05-1||e.r>W*.95+1||e.y<H*.05-1||e.b>H*.95+1,small=e.px*z<23.9;if(out||small)console.log("  CHECK",name,out?"EDGE":"",small?"SMALL":"",(e.px*z).toFixed(1)+"px",[e.x/W,e.y/H,e.r/W,e.b/H].map(v=>(v*100).toFixed(1)).join(","),JSON.stringify(e.t.slice(0,60)));}};
  const flags=o=>page.evaluate(o=>Object.assign(window.__lull.game.flags,o),o);
  const run=s=>page.evaluate(s=>{const r=window.__lull.scene().runner;r.run(s);},s);
  const noFight=()=>page.evaluate(()=>{const s=window.__lull.scene();for(const k of ["battle","army","duel"])s[k]=(id,d)=>{window.__fights=(window.__fights||[]).concat(k+":"+id);setTimeout(()=>d(true),50)};s.runner.host.battle=s.battle});
  const clear=async()=>{await page.evaluate(()=>{const l=window.__lull;l.scene().runner.queue=[];const t=l.game.scenes.top;if(t.id==="cutscene")t.end();});for(let i=0;i<30;i++){const s=await st();if(s.top==="explore"&&!s.dialog&&!s.busy&&!s.fading)return;await page.evaluate(()=>{window.__lull.scene().runner.queue=[]});await btn(A);await wait(100);}};
  const stop=async()=>{const bad=[...new Set(errors)].filter(e=>!/\/vo\/|packs\.json/.test(e));if(bad.length)fail(dir+": "+bad.slice(0,4).join(" | "));await browser.close();};
  return{page,set,btn,wait,shot,st,text,check,flags,run,noFight,clear,stop,errors,sec,url,ctx};
}
const PART=process.argv[2]??"tour", fail=m=>{console.error("FAIL:",m);process.exitCode=1;};
if(PART==="tour"||PART==="choices"){
// big moments, each from the map where the story starts it. node tour.mjs outdir name...
const S={greyShip:["g10","gl-puddlebrook",16,12],afterBurst:["g11","gl-puddlebrook",16,12],race:["g25","gl-cloudspire",29,13],nanShield:["g27","gl-arena",10,8],lamp:["g30","gl-lamproom",8,3],pram:["g72","gl-lighthouse",10,10],greyLighthouse:["g73","gl-lighthouse",10,10],toLonely:["g79","gl-lighthouse",12,9],cages:["g91","gl-doors",14,5],bridge9:["g93","gl-gloam",20,10],umbrax:["g95","gl-gloam",30,11]};
const EX={"recruited.brakk":true,"recruited.fen":true,"recruited.hetty":true,"recruited.snooze":true,"recruited.marisol":true,"recruited.oyun":true,glPainted:true};
for(const [dir,names,PICK] of (PART==="tour"?[["tour",Object.keys(S).filter(k=>k!=="bridge9"&&k!=="toLonely"),0]]:[["talk",["bridge9"],0],["fight",["bridge9"],1],["told",["umbrax"],1],["dog",["cages","toLonely"],0],["refuse",["pram"],1]])){
const g=await start("?tv&cut",dir); const {st,btn,shot,wait,sec,flags,run,noFight,clear}=g; await wait(1500); await clear(); await noFight();
for(const n of names){const [stg,map,x,y]=S[n]; await flags({stage:stg,opened:true,...EX,glRaidOver:false,glScoutsDown:false,glSavedCrew:dir==="talk",glToldNan:dir==="told",glWentWithKade:dir==="dog",hero:dir==="dog"?"ash":"rhea"}); if(n==="greyShip")await flags({glWellBroken:false}); await run([...(n==="pram"?[{follow:["ash"]}]:[]),{goto:{map,x,y,facing:"up"}}]); await wait(1500); await run([{run:n}]); console.log("=====",n,sec());
 let last="",idle=0,post=0,seen=0,t0=Date.now();
 while(idle<6&&Date.now()-t0<1200000){const s=await st();if(n==="greyShip"&&s.map==="gl-shed")break; const key=s.top+s.cut+s.sh+s.dialog;
  if(s.top==="cutscene"){idle=0;seen=1;post=0;if(key!==last&&s.st>.9){last=key;console.log(sec(),"CUT",s.cut,s.sh,"/",s.sn,s.map);await shot(`${s.cut}-${s.sh}`)}else await wait(100);continue;}
  if(s.dialog){idle=0;if(seen&&!s.held&&++post>7&&n!=="umbrax"&&n!=="nanShield"&&n!=="greyShip"&&n!=="cages"&&n!=="pram")break;if(key!==last){last=key;if(s.held||post<3||post%(n==="greyShip"?3:n==="cages"||n==="pram"?2:6)===0){await wait(500);await shot(`${n}-${s.held?"held":"plain"}`)}console.log(sec(),"SAY",s.held,s.map,"|",s.dialog.slice(0,130));}
   if(s.choosing)for(let i=0;i<PICK;i++)await btn(DOWN);await wait(250);await btn(A,60);await wait(120);continue;}
  if(s.busy||s.fading){idle=0;await wait(200);continue;}idle++;await wait(200);}
 const s=await st();console.log("after",s.map,s.stage,s.top,"|",s.obj);await clear();}
await g.stop(); }
}
// the last hour as the story plays it: walk up to Umbrax at the top of the Spire, choose, Lantern Night, Bertram, Orla, egg, ending, card, reload, carry on
for(const v of PART==="tour"||PART==="choices"?[]:[PART]){ const FULL=Object.fromEntries("brakk snooze marisol tansy mayor rootwarden hetty doldrum grimma bolli azar oyun kade skye tashi kiteboy founder reefkeeper eagler herder beachkid fen wren bertram mo hob".split(" ").map(k=>["recruited."+k,true]));
const V={a:{...FULL,"gurgle.done":true,"humdrum.done":true,"hurtle.done":true,"countess.done":true,"kettle.done":true,"morning.done":true,"glitterway.done":true,"muddlewood.done":true,glSkyeHome:true,glForgaveKade:true,glKadeWith:true,glToldNan:true,glUmbraxSpark:true,"kd.mended.clanghammer":true,"rank.derby":4,"rank.pottle":4,"isl.species":7,"hat.salt":true,"won.tourney.frost-crown":true},
 b:{"gurgle.done":true,"muddlewood.done":true,glSkyeAsleep:true,glTurnedKade:true,glWentBack:true,"kd.broken.clanghammer":true,"kd.broken.emberglen":true,"kd.broken.sunmarch":true,"kd.broken.cloudspire":true,"recruited.brakk":true,"recruited.snooze":true,"recruited.marisol":true},c:{glSkyeHome:true,glTurnedKade:true}}[v], PICK={a:0,b:1,c:2}[v];
const g=await start("?title&tv&cut","fin"+v); const {st,btn,shot,wait,sec,check,flags,run,noFight,clear,page}=g; await wait(1500);
await btn(A);await wait(600);await btn(A);await wait(3000);for(let i=0;i<120;i++){const s=await st();if(s.top==='explore'&&!s.dialog&&!s.busy&&!s.fading)break;await btn(s.top==='cutscene'?B:A);await wait(150);}await noFight();
await page.evaluate(n=>{const k=window.__lull.game.kith;const S=["reedcat","mistwing","glass-delver","wadeskin","hearthling","strider","gloamer","brineback"];for(let i=0;i<n;i++)k["t"+i]={...Object.values(k)[0],id:"t"+i,name:["Nibbles","Glim","Sir Snips","Puddle","Toastie","Longshanks","Moony","Pinchy"][i],species:S[i],level:5};},v==="a"?8:0);
await flags({stage:"g103",opened:true,glLight:4,glGodLee:true,glSavedCrew:true,glWellBroken:true,...V}); await run([{goto:{map:"gl-spiretop",x:7,y:8,facing:"up"}}]); await wait(2500); await shot("spiretop"); console.log("start",JSON.stringify(await st()).slice(0,400));
const pos=()=>page.evaluate(()=>{const p=window.__lull.scene().player;return[(p.x+6)/16,(p.y+10)/16]});
let ended=0;
async function talk(max=400){let last="",idle=0;for(let k=0;k<max*8&&idle<6;k++){const s=await st();const key=s.top+s.cut+s.sh+s.dialog;
 if(s.ended){ended=1;return;}
 if(s.top==="cutscene"){idle=0;if(key!==last&&s.st>.9){last=key;console.log(sec(),"CUT",s.cut,s.sh,"/",s.sn,s.map);await shot(`${s.cut}-${s.sh}`);}else await wait(100);continue;}
 if(s.dialog){idle=0;if(key!==last){last=key;await wait(450);await shot(s.held?"held":"say");console.log(sec(),"SAY",s.held,s.map,"|",s.dialog.slice(0,140));}
  if(s.choosing&&/end for Lord Umbrax/.test(s.dialog)){await wait(1000);for(let i=0;i<PICK;i++)await btn(DOWN);await wait(300);await shot("choice");}await btn(A,60);await wait(100);continue;}
 if(s.busy||s.fading){idle=0;await wait(200);continue;}idle++;await wait(200);}}
async function walkTo(x,y){for(let i=0;i<60;i++){const[a,b]=await pos();const dx=x-a,dy=y-b;if(Math.abs(dx)+Math.abs(dy)<1.4)return true;const s=await st();if(s.dialog||s.busy)return true;const b1=Math.abs(dx)>Math.abs(dy)!==(i%5===4)?(dx>0?RIGHT:LEFT):(dy>0?DOWN:UP);await btn(b1,Math.min(400,150*Math.max(Math.abs(dx),Math.abs(dy))));}return false;}
await btn(UP,900);await wait(400);if(!(await st()).dialog){await btn(UP,700);await btn(A);await wait(300);}await talk();
console.log("after umbrax",JSON.stringify(await st()).slice(0,400),await pos());await shot("lantern-night-walk");
if((await st()).stage==="g108"){console.log("to bertram",await walkTo(17,13),await pos());const lit=()=>page.evaluate(()=>!!window.__lull.game.flags.glBertramLit);
 // Hetty stands just below his row: whoever speaks first is heard out, then up a step and on to Bertram
 for(let i=0;i<14&&!(await lit());i++){if(!(await st()).dialog){await btn((await pos())[1]>13.9?UP:RIGHT,220);await btn(A);await wait(500);}const d=(await st()).dialog;if(d){console.log("got",d);await talk();}}
 if(!(await lit()))fail(v+" never lit Bertram's lantern"); await shot("bertram-after");
 console.log("to orla",await walkTo(13.3,16),await pos());if(!(await page.evaluate(()=>0))&&!(await st()).dialog){await btn(DOWN,300);await btn(A);await wait(400);} if(!(await st()).dialog){console.log("placed at Orla by hand, was",await pos());await run([{goto:{map:"gl-puddlebrook",x:13,y:16,facing:"down"}}]);await wait(2000);await btn(DOWN,100);await btn(A);await wait(400);}console.log("got",(await st()).dialog);await talk();}
if(!ended)fail(v+" never reached the last card"); console.log("ENDED",ended,sec());console.log("party",JSON.stringify(await page.evaluate(()=>{const e=window.__lull.explore();return{f:e.followers,seen:e.seen,kith:Object.values(window.__lull.game.kith).map(k=>[k.id,k.species,k.name])}})));await wait(1500);await shot("card");await check("card");await btn(9);await wait(500);await shot("card-menu");
await wait(500);await page.reload();await page.waitForFunction(()=>window.__lull?.explore,null,{timeout:90000});await wait(3000);await shot("reload-title");console.log("reload",JSON.stringify(await st()).slice(0,200));await btn(A);await wait(3000);await shot("card-again");await check("card-again");console.log("again",JSON.stringify(await st()).slice(0,200));
await btn(A);await wait(3000);await shot("carry");console.log("carry",JSON.stringify(await st()));const q=await pos();await btn(DOWN,700);console.log("walk",q,await pos());await wait(500);await page.reload();await page.waitForFunction(()=>window.__lull?.explore,null,{timeout:90000});await wait(2500);await btn(A);await wait(2500);await shot("second-load"); if(v==="a"){await flags({"buddy.rhea":"gl-starwing"});await wait(900);await btn(RIGHT,500);await wait(700);await shot("starwing-beside");}console.log("second",JSON.stringify(await st()).slice(0,300));
{const s=await st();if(s.ended||s.map!=="gl-puddlebrook")fail(v+" does not carry on: "+s.map);} await g.stop(); }
server.close();
