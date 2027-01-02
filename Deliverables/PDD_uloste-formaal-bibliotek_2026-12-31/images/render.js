// Rendrer ../skeleton gjennom CellScaffolds egen web-renderer. Filene og md5 står i README.md.
// WEB_SRC=<mappe med de fire filene> NODE_PATH=... node render.js
const fs=require("fs"),path=require("path"),{chromium}=require("playwright");
const SRC=process.env.WEB_SRC||"/tmp/web", SK=path.join(__dirname,"../skeleton"), only=process.argv[2];
const les=f=>JSON.parse(fs.readFileSync(path.join(SK,f),"utf8"));
const html=`<!doctype html><html lang="nb"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="/porthole-webo.css"><link rel="stylesheet" href="/admin-skeleton.css"><style>body{margin:0}.canvas{padding:0}</style></head><body><main class="canvas product-view view-mode"><div id="root" class="skeleton-host"></div></main><script src="/haven-localization.js"></script><script src="/skeleton-runtime.js"></script></body></html>`;
async function side(b,vp,state,cfg,errs){const p=await b.newPage({viewport:vp,deviceScaleFactor:2});
 p.on("pageerror",e=>errs.push(String(e)));p.on("console",m=>{if(["warning","error"].includes(m.type()))errs.push(m.text())});
 await p.route("**/*",r=>{const u=new URL(r.request().url()).pathname;if(u==="/")return r.fulfill({contentType:"text/html",body:html});const f=path.join(SRC,path.basename(u));return fs.existsSync(f)?r.fulfill({path:f}):r.abort()});
 await p.goto("http://kandidat.test/");
 await p.evaluate(({s,state,w,hh})=>{window.__a=[];window.__r=HavenSkeletonRuntime.createRenderer({rootElement:document.getElementById("root"),skeleton:s,onAction:async(k,v)=>{window.__a.push({keypath:k,payload:v});return{status:"ok"}},onFieldInput:(f,v)=>{window.__a.push({keypath:f.targetKeypath,payload:v,via:"onFieldInput"})}});
  window.__r.setLayoutContext({availableWidth:w-32,availableHeight:hh,capabilities:w<700?["touch"]:["pointer","hover","keyboard","drag"]});window.__r.update(state)},{s:cfg.skeleton,state,w:vp.width,hh:vp.height});
 await p.waitForTimeout(150);return p}
(async()=>{const b=await chromium.launch(),cfg=les("dette-kan-haven-bli.cellconfiguration.json"),rep={};
 for(const s of ["fylt","apen","bli-med","kvittering","ingen-treff","forslag-sendt","feil-sending","feil-lasting"])for(const [n,vp] of [["pc",{width:1180,height:820}],["mobil",{width:390,height:844}]]){
  const id=`${s}-${n}`;if(only&&!id.startsWith(only))continue;const errs=[],p=await side(b,vp,les(`state-${s}.json`),cfg,errs);
  await p.screenshot({path:path.join(__dirname,`haven-${id}-v4.png`),fullPage:true});
  rep[id]={errs,...await p.evaluate(()=>({feil:[...document.querySelectorAll("[data-skeleton-error]")].map(e=>e.textContent),overflow:document.documentElement.scrollWidth-innerWidth,
   utenNavn:[...document.querySelectorAll("button")].filter(e=>!e.hidden&&!(e.ariaLabel||e.textContent).trim()).length,knapper:document.querySelectorAll("button").length,
   lave:[...document.querySelectorAll("button,input,select")].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height<36}).length,hoyde:document.body.scrollHeight}))};
  console.log(id,JSON.stringify(rep[id]));await p.close()}
 if(!only){const akt={};const gjor=async(navn,state,vp,f)=>{const p=await side(b,vp,les(`state-${state}.json`),cfg,[]);await f(p);await p.waitForTimeout(700);akt[navn]=await p.evaluate(()=>window.__a);await p.close()};
  const PC={width:1180,height:820},M={width:390,height:844};
  const kl=(p,n)=>p.getByRole("button",{name:n}).first().click();
  for(const [k,vp] of [["pc",PC],["mobil",M]]){
  await gjor(k+" søk + Enter","fylt",vp,async p=>{const f=p.locator(".skeleton-textfield input, input.skeleton-textfield").first();await f.fill("brev");await f.press("Enter")});
  await gjor(k+" tema","fylt",vp,p=>p.locator("select").selectOption({label:"Penger, rettigheter og papirmølla"}));
  await gjor(k+" nivå","fylt",vp,p=>kl(p,/Trenger en kobling/));
  await gjor(k+" rad","fylt",vp,p=>p.locator("button:visible",{hasText:"Møte forberedt til legetimen"}).last().click());
  await gjor(k+" vis flere","fylt",vp,p=>kl(p,/Vis flere/));
  await gjor(k+" bidrag","apen",vp,p=>kl(p,/Prøve en tidlig/));
  await gjor(k+" tekst, så bli med","bli-med",vp,async p=>{await p.locator("textarea").first().fill("Jeg hjelper naboen med brev");await kl(p,"Bli med på dette")});
  await gjor(k+" foreslå","ingen-treff",vp,p=>kl(p,"Send forslaget"));
  await gjor(k+" prøv igjen","feil-lasting",vp,p=>kl(p,"Prøv igjen"));}
  await gjor("pc rute i veggen","fylt",PC,p=>p.locator(".skeleton-grid .skeleton-grid button, .skeleton-list .skeleton-grid button").nth(63).click());
  await gjor("pc tema i veggen","fylt",PC,p=>kl(p,"Helse og omsorg"));
  rep.handlinger=akt;console.log(JSON.stringify(akt,null,1));fs.writeFileSync(path.join(__dirname,"render-report.json"),JSON.stringify(rep,null,1))}
 await b.close()})().catch(e=>{console.error(e);process.exit(1)});
