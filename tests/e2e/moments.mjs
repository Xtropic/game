// The big moments, each ending with its credits, and every minigame won, lost and left, by pad: nothing sticks, nothing fails to load, and a
// picture of each is kept in test-results. The games are played by reading their state, as a boy would by looking.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { createServer } from "node:http";
import { readFile, mkdir } from "node:fs/promises";
import { extname, join } from "node:path";
const root = new URL("../../dist-godlee/", import.meta.url).pathname, types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json" };
const server = createServer(async (req, res) => { try { const p = join(root, decodeURIComponent(new URL(req.url, "http://x").pathname).replace(/\/$/, "/index.html")), b = await readFile(p); res.writeHead(200, { "content-type": types[extname(p)] ?? "application/octet-stream" }); res.end(b); } catch { res.writeHead(404); res.end(); } }).listen(0);
const url = `http://127.0.0.1:${server.address().port}/`, fail = (m) => { console.error("FAIL:", m); process.exitCode = 1; };
const browser = await chromium.launch(process.platform === "darwin" ? { channel: "chromium", args: ["--use-angle=metal"] } : {}); await mkdir("test-results", { recursive: true });
async function start(query, out) {
  const page=await browser.newPage({viewport:PART==="games2"?{width:800,height:450}:PART==="games"?{width:1280,height:720}:{width:1920,height:1080}});
  const errors=[]; page.on("pageerror",e=>errors.push(e.message)); page.on("console",m=>m.type()==="error"&&!/vo\/|packs\.json|favicon/.test(m.location()?.url??"")&&errors.push(m.text()+" "+(m.location()?.url??"")));
  await page.addInitScript(()=>{ const pad={id:"Xbox",index:0,connected:true,mapping:"standard",timestamp:0,axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,touched:false,value:0}))}; window.__pad=pad; navigator.getGamepads=()=>[pad,null,null,null]; });
  await page.goto(url+query); await page.waitForFunction(()=>window.__lull?.explore);
  const btn=async(i,ms=70)=>{ await page.evaluate(i=>{const b=window.__pad.buttons[i];b.pressed=true;b.value=1;},i); await page.waitForTimeout(ms); await page.evaluate(i=>{const b=window.__pad.buttons[i];b.pressed=false;b.value=0;},i); await page.waitForTimeout(50); };
  const ex=()=>page.evaluate(()=>window.__lull.explore());
  const top=()=>page.evaluate(()=>window.__lull.game.scenes.top.id);
  let n=0;
  const shot=async(name)=>{ const f=`${out}-${String(n++).padStart(3,"0")}-${name}.jpg`; await page.screenshot({path:"test-results/"+f,type:"jpeg",quality:70}); return f; };
  const flags=o=>page.evaluate(o=>Object.assign(window.__lull.game.flags,o),o);
  const run=name=>page.evaluate(n=>{window.__lull.scene().runner.run([{run:n}]);},name);
  const steps=st=>page.evaluate(n=>{window.__lull.scene().runner.run(n);},st);
  const stop=async()=>{ if(errors.length) fail(`${out}: `+errors.slice(0,5).join(" | ")); await page.close(); };
  return {page,btn,ex,top,shot,flags,run,steps,stop,errors,wait:ms=>page.waitForTimeout(ms)};
}
const A=0,B=1,UP=12,DOWN=13,LEFT=14,RIGHT=15;
const PART=process.argv[2]??"cuts"; // cuts, endings (moments-endings.mjs) games (moments-games.mjs) or games2: four runs, as one would be too long for a slow machine
if(PART==="cuts"){ // the moments
const ids="gl-morning,gl-greyship,gl-burst,gl-burst-ship,gl-burst-well,gl-race,gl-dock,gl-dome,gl-ordinary,gl-spark,gl-lamp,gl-blaze,gl-greyface,gl-lampdies,gl-reunion,gl-bridge,gl-bridge-dad,gl-asleep,gl-skye,gl-keep,gl-drained,gl-godlee,gl-mother,gl-doorway,gl-march,gl-spire,gl-beaten,gl-colours,gl-nanlight,gl-lanterns,gl-hatch,gl-slap,gl-starfall,gl-lantern".split(",");
{ const g=await start("?title&tv&cut","open"); for(let i=0;i<40&&await g.top()!=="title";i++) await g.wait(500); await g.wait(1500); await g.shot("title"); await g.btn(A); await g.wait(1200); await g.shot("difficulty"); await g.stop(); }
const g=await start("?tv&cut","cut"); const {page,shot,wait,flags}=g;
await wait(1500);
await page.evaluate(()=>{const l=window.__lull; l.scene().runner.queue=[]; const t=l.game.scenes.top; if(t.id==="cutscene"){t.end();}}); await wait(300);
await flags({opened:true,"chair.brakk":true,"chair.snooze":true,"chair.marisol":true,"chair.panic":true,glSkyeHome:true,glKadeWith:true,"recruited.fen":true,"recruited.hetty":true});
for(const id of ids){
  for(let k=0;k<12&&await page.evaluate(()=>window.__lull.scene().runner.busy||window.__lull.scene().dialog?.open);k++){await page.evaluate(()=>{const s=window.__lull.scene();s.runner.queue=[];}); await g.btn(A); await wait(120);}
  await page.evaluate(id=>{const r=window.__lull.scene().runner; r.queue=[]; r.run([{cut:id},{say:"",text:"Here is a line of the story, two lines long perhaps, to see how the picture sits behind the words that follow it."},{say:"rhea",text:"\"And one for Lee.\""}]);},id);
  await page.waitForFunction(()=>window.__lull.game.scenes.top.id==="cutscene");
  await page.waitForFunction(()=>window.__lull.game.scenes.top.T>0.05,null,{timeout:60000}).catch(()=>fail("slow "+id));
  const n=await page.evaluate(()=>window.__lull.game.scenes.top.def.shots.length);
  for(let i=0;i<n;i++){
    await page.waitForFunction(i=>{const t=window.__lull.game.scenes.top; return t.ready(i);},i,{timeout:60000}).catch(()=>fail(`not ready ${id} ${i}`));
    for(const p of [0.4,0.85]){ await page.evaluate(([i,p])=>{const t=window.__lull.game.scenes.top; t.hold=true; t.shot=i; t.st=t.def.shots[i].dur*p; t.T=5+t.st;},[i,p]); await wait(90); await shot(`${id}-${i}-${p}`); }
  }
  await page.evaluate(()=>{const t=window.__lull.game.scenes.top; t.hold=false; t.end();}); await wait(500);
  for(let k=0;k<2;k++){ if(k===0){await wait(300); await shot(`${id}-held`);} await g.btn(A); await wait(250); await g.btn(A); await wait(300);} await wait(400);
}
await g.stop();
}
// each version of the ending: every shot of both scenes, then the last card
const V={a:{"gurgle.done":true,"humdrum.done":true,"hurtle.done":true,"countess.done":true,"kettle.done":true,"morning.done":true,"glitterway.done":true,"muddlewood.done":true,glEndSpark:true,glSkyeHome:true,glForgaveKade:true,glUmbraxSpark:true,"kd.mended.clanghammer":true,"rank.derby":4,"rank.pottle":4,"isl.species":7,"glHatsKept":true,"hat.salt":true,"won.tourney.frost-crown":true,...Object.fromEntries("brakk snooze marisol tansy mayor rootwarden hetty doldrum grimma bolli azar oyun kade skye tashi kiteboy founder reefkeeper eagler herder beachkid fen wren bertram mo".split(" ").map(k=>["recruited."+k,true]))},
 b:{"gurgle.done":true,"muddlewood.done":true,glEndSeal:true,glSkyeAsleep:true,glTurnedKade:true,glWentBack:true,"kd.broken.clanghammer":true,"kd.broken.emberglen":true,"kd.broken.sunmarch":true,"kd.broken.cloudspire":true,"recruited.brakk":true,"recruited.snooze":true,"recruited.marisol":true},
 c:{glEndGrey:true,glSkyeHome:true,glTurnedKade:true}};
for (const which of PART==="endings"?["a", "b", "c"]:[]) { // each ending
const g=await start("?tv&cut","end"+which); const {page,shot,wait,flags}=g; await wait(1500);
await page.evaluate(()=>{const l=window.__lull; l.scene().runner.queue=[]; const t=l.game.scenes.top; if(t.id==="cutscene"){t.end();}}); await wait(300);
await flags({opened:true,stage:"g109",glLight:4,glGodLee:true,...V[which]});
await page.evaluate((n)=>{const k=window.__lull.game.kith; const S=["reedcat","mistwing","glass-delver","wadeskin","hearthling","strider","gloamer","brineback"]; for(let i=0;i<n;i++) k["t"+i]={id:"t"+i,name:["Nibbles","Glim","Sir Snips","Puddle","Toastie","Longshanks","Moony","Pinchy"][i],species:S[i],level:5}; k["gl-starwing"]={id:"gl-starwing",name:"Starwing",species:"mistwing",level:20};},which==="a"?8:1);
for(const id of ["gl-remember","gl-credits"]){
  await page.evaluate(id=>{const r=window.__lull.scene().runner; r.queue=[]; r.run([{cut:id}]);},id);
  await page.waitForFunction(()=>window.__lull.game.scenes.top.id==="cutscene");
  await page.waitForFunction(()=>window.__lull.game.scenes.top.T>0.05,null,{timeout:60000}).catch(()=>fail("slow "+id));
  const n=await page.evaluate(()=>window.__lull.game.scenes.top.def.shots.length);
  for(let i=0;i<n;i++){ await page.waitForFunction(i=>{const t=window.__lull.game.scenes.top; return t.ready(i);},i,{timeout:60000}).catch(()=>fail(`not ready ${id} ${i}`));
    await page.evaluate(([i,p])=>{const t=window.__lull.game.scenes.top; t.hold=true; t.shot=i; t.st=t.def.shots[i].dur*p; t.T=5+t.st;},[i,0.7]); await wait(90); await shot(`${id}-${i}`);
    if(id==="gl-remember"&&i&&i+1<n){ const same=await page.evaluate(i=>{const t=window.__lull.game.scenes.top; const pic=()=>{const c=t.prev.getContext("2d").getImageData(0,0,400,200).data; let h=0; for(let k=0;k<c.length;k+=97) h=(h*31+c[k])|0; return h;}; const a=pic(); delete t.needs[i+1]; t.ready(i+1); return a===pic();},i); if(!same) fail(`the picture fading out before ${id} ${i} is drawn over`); } }
  await page.evaluate(()=>{const t=window.__lull.game.scenes.top; t.hold=false; t.end();}); await wait(500);
}
await page.evaluate(()=>window.__lull.scene().runner.run([{end:"gl-finale"}])); await wait(900); await shot("card");
if(which==="a"){ await page.goto(url+"?title&tv"); await page.waitForFunction(()=>window.__lull?.game?.scenes.top?.id==="title"); await wait(1500); await shot("title-again"); for(let i=0;i<30&&await g.top()!=="explore";i++){ await g.btn(A); await wait(700); } await wait(900); await shot("card-reopened"); const c=await page.evaluate(()=>{const s=window.__lull.scene();return {black:s.cover.alpha,god:s.ended?.children.some(c=>c.texture?.width>50&&!c.text)};}); if(!(c.black>0.8&&c.god)) fail("the last card is broken when a finished game is opened again: "+JSON.stringify(c)); }
await g.btn(A); await wait(900); await shot("after"); { const s=await g.ex(); if(s.stage!=="g110"||s.map!=="gl-puddlebrook") fail(`ending ${which} doesn't carry on: ${s.map} ${s.stage}`); else console.log("ok: ending",which,"and on to",s.map); }
await g.stop();
}
const LATER=["crane","organ","island"]; // these need steering: a small window, or a machine with no graphics card is too slow for them (moments-games2.mjs)
if(PART.startsWith("games")){ // the minigames
// plays each minigame with the pad: well, badly and quitting; says how long each took and what the last card said
const g=await start("?tv","mini"); const {btn,ex,shot,flags,steps,wait,page}=g;
await wait(800); for(let i=0;i<80;i++){const s=await ex(); if(!s.dialog&&!s.busy&&!s.fading)break; await btn(A);}
await flags({stage:"g40",glLight:4});
const S=f=>page.evaluate(`(${f})(window.__lull.game.scenes.top)`), top=()=>S("s=>s.id"), ph=()=>S("s=>s.phase");
const text=()=>S(`s=>{const o=[];const w=c=>{if(c.visible===false)return;if(typeof c.text==="string"&&c.text)o.push(c.text);(c.children||[]).forEach(w)};w(s.view);return o.join(" | ").slice(0,260)}`);
const ID={derby:"derby",pottle:"pottle",why:"why",light:"light",cave:"cave",leaves:"mini-leaves",crane:"mini-crane",organ:"mini-organ",island:"island"};
const PM={tip:UP,hop:LEFT,spin:RIGHT,bow:DOWN};
const hold=async(i,on)=>page.evaluate(([i,on])=>{const b=window.__pad.buttons[i];b.pressed=on;b.value=on?1:0;},[i,on]);
const drive={
 async derby(good){ await page.waitForFunction(()=>window.__lull.game.scenes.top.phase!=="intro"); while(await ph()!=="over"){ if(good){ const d=await S(`s=>{const r=s.race,b=r.runners[0];const sc=l=>{let v=-Math.abs(l-b.lane)*.2;for(const p of r.patches){if(p.lane!==l||p.x+p.len<b.x||p.x>b.x+10)continue;v+=p.kind==="lamp"?1.5:p.kind==="moss"?-2:-4}return v};let m=b.lane;for(const l of [0,1,2])if(sc(l)>sc(m)+.01)m=l;return m-b.lane}`); if(d) await btn(d>0?DOWN:UP,40);} await wait(150);} },
 async pottle(good){ for(let k=0;k<900;k++){ const s=await S("s=>({p:s.phase,q:s.game2.seq,a:s.game2.at})"); if(s.p==="over")return; if(s.p==="copy"){ let m=PM[s.q[s.a]]; if(!good||s.q.length>10) m=m===UP?DOWN:UP; await btn(m,40);} else await wait(120);} },
 async why(good){ for(let k=0;k<40;k++){ const s=await S("s=>({p:s.phase,a:s.w.answer,i:s.sel.i})"); if(s.p==="over")return; if(s.p==="ask"){ const want=good?s.a:(s.a+1)%3; for(let j=0;j<(want-s.i+3)%3;j++) await btn(DOWN,40); if(k<3) await shot("why-ask"); } else if(k<4) await shot("why-said"); await btn(A);} },
 async light(good){ for(let lv=0;lv<(good?8:1);lv++){ const sol=await S(`s=>{const P=s.puzzle,ps=P.pieces(),C=P.constructor;let b=null;for(let m=0;m<1<<ps.length;m++){const q=new C(P.level);let n=0;ps.forEach((c,i)=>{if(m&(1<<i)){q.turn(c.x,c.y);n++}});if(q.solved()&&(!b||n<b.length))b=ps.map((c,i)=>i).filter(i=>m&(1<<i))}return b}`);
   if(lv===4) await shot("light-play"); for(const i of sol){ await page.evaluate(i=>{window.__lull.game.scenes.top.cur=i},i); await btn(A,40);} await wait(500); if(lv===4||lv===0) await shot("light-lit"); await page.waitForFunction(()=>{const s=window.__lull.game.scenes.top; return s.phase!=="lit"||s.clock>1.45;}); await btn(A);} if(!good) await btn(B); },
 async cave(good){ for(let k=0;k<40;k++){ const s=await S("s=>({p:s.phase,need:s.s.done?false:s.s.round.needsTop,lit:s.s.topLit,k:s.s.done?0:s.s.round.options.indexOf(s.s.round.answer)})"); if(s.p==="over")return; if(s.p==="ask"){ if(good&&s.need&&!s.lit){await btn(A);await wait(80);await shot("cave-lit");continue;} const want=good?s.k:(s.k+1)%3; for(let j=0;j<want+(s.lit?0:1);j++) await btn(DOWN,40);} else if(k<4) await shot("cave-said"); await btn(A);} },
 async leaves(good){ while(await ph()==="play"){ if(good){ const d=await S(`s=>{const l=s.leaves.filter(l=>l.y<.84).sort((a,b)=>b.y-a.y)[0];if(!l)return 0;const dt=(.86-l.y)/l.vy;const x=l.x0+Math.sin((s.t+dt)*l.freq+l.ph)*l.amp;return Math.abs(x-s.x)<.02?0:x-s.x}`); await hold(RIGHT,d>0);await hold(LEFT,d<0);} await wait(40);} await hold(LEFT,false);await hold(RIGHT,false); },
 async crane(good){ if(!good){ await hold(RIGHT,true); await wait(4000); await hold(RIGHT,false); return; }
   await page.evaluate(([L,R,U])=>{ const set=(i,on)=>{const b=window.__pad.buttons[i];b.pressed=on;b.value=on?1:0;}; const go=()=>{ const s=window.__lull.game.scenes.top; if(s.id!=="mini-crane"||s.phase==="won"){ for(const i of [L,R,U]) set(i,false); if(s.id==="mini-crane") setTimeout(go,5); return; } const want=Math.min(1,[1,2,2][s.n]*s.out/4); set(L,want-s.back>.015); set(R,s.back-want>.015); set(U,s.n===2&&s.high>=1); setTimeout(go,5); }; go(); },[LEFT,RIGHT,UP]); // steered inside the page: from outside, a slow machine's answers come too late to stop in the green
   for(let k=0;k<900&&await top()==="mini-crane";k++){ if(await ph()==="won"){ if(k%8===0) await shot("crane-won"); await wait(700); await btn(A);} await wait(300); } },
 async organ(good){ const K=[LEFT,DOWN,UP,RIGHT],T=[[0,2,1],[0,1,2,3],[3,2,0,1,3]]; let bad=0; for(let k=0;k<600;k++){ const s=await S("s=>({p:s.phase,n:s.n,a:s.at})"); if(s.p==="free")return; if(s.p==="copy"){ let m=T[s.n][s.a]; if(!good){m=(m+1)%4; if(++bad>3) return;} await btn(K[m],50);} else await wait(100);} },
 async island(){ await wait(600); for(let i=0;i<4;i++){ await btn([RIGHT,DOWN,A,A][i]); await wait(400);} await shot("island-play"); },
};
const settle=async()=>{ for(let i=0;i<60;i++){const s=await ex(); if(!s.dialog&&!s.busy&&!s.fading)return; await btn(A);} };
for(const id of Object.keys(ID).filter(id=>LATER.includes(id)===(PART==="games2"))) for(const how of ["good","bad","quit"]){ 
  await steps([{minigame:id}]); await wait(500); if(await top()!==ID[id]){ fail(`${id} did not open`); continue; }
  if(how==="good") await shot(id+"-intro");
  const t=Date.now();
  if(how==="quit"){ await btn(A); await wait(id==="derby"?4500:900); await shot(id+"-mid"); { const n=await S("s=>s.veil?.context?.instructions?.length??0"); if(n>40) fail(`${id}: ${n} plates piled up behind the words`); } await btn(B); await wait(500); for(let i=0;i<4&&await top()===ID[id];i++){ await btn(A); await wait(300); } if(await top()!=="explore") fail(`${id}: leaving it does not work`); else console.log("ok:",id,"can be left"); }
  else { await btn(A); await wait(200); await drive[id](how==="good"); const secs=((Date.now()-t)/1000).toFixed(0); await wait(400); await shot(`${id}-${how}-end`); console.log(id,how,secs+"s",JSON.stringify(await text()).replace(/\\n/g," / ")); for(let i=0;i<5&&await top()===ID[id];i++){ await btn(i<2?A:B); await wait(400);} if(await top()===ID[id]) fail(`${id} (${how}) will not close`); }
  await shot(`${id}-${how}-after`); await settle(); }
{ const f=await page.evaluate(()=>window.__lull.game.flags); if(PART==="games") for(const k of ["derby","pottle","why","light","cave"]) if(!(f["rank."+k]>=(k==="derby"?1:4))) fail(`${k} rank ${f["rank."+k]}`); if(PART==="games2") for(const k of ["won.crane","won.organ"]) if(!f[k]) fail("no "+k); }
await g.stop();
}
await browser.close(); server.close();
