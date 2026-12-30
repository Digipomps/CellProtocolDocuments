// node shot.js <PalazzoScaffold/Public> <utmappe>   (NODE_PATH må peke på playwright)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const [,,pub,out]=process.argv;
const mime={'.css':'text/css','.js':'text/javascript','.png':'image/png','.woff2':'font/woff2','.html':'text/html','.svg':'image/svg+xml'};
(async()=>{const b=await chromium.launch({channel:'chrome'});
await Promise.all([['/palazzo','01-gjest-bred-v1',1440,1000,1],['/palazzo','02-gjest-smal-v1',390,844,1],['/m?v=huset','03-huset-vanlig-v1',1440,900],['/m?v=rediger','04-rediger-v1',1440,900],['/m?v=hjelper','05-hjelper-forslag-v1',1440,900],['/m?v=publiser','06-publiser-v1',1440,900],['/m?v=publisert','07-publisert-angre-v1',1440,900],['/m?v=allergi','08-allergidata-v1',1440,900],['/m?v=avtale','09-avtale-v1',1440,900],['/m?v=rediger','10-rediger-telefon-v1',390,844]].map(async([url,n,w,h,full])=>{
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});p.on('pageerror',e=>console.log(n,'FEIL',e.message));
await p.route('**/*',r=>{const u=new URL(r.request().url());if(u.host!=='palazzo.test')return r.abort();let q=u.pathname;
 if(q.startsWith('/palazzo/api'))return r.fulfill({contentType:'application/json',body:fs.readFileSync(path.join(__dirname,'state-prod.json'))});
 const file=q==='/m'?path.join(__dirname,'mock-husredigering.html'):path.join(pub,q==='/palazzo'?'/palazzo/index.html':q);
 if(!fs.existsSync(file))return r.fulfill({status:404,body:''});r.fulfill({contentType:mime[path.extname(file)]||'application/octet-stream',body:fs.readFileSync(file)})});
await p.goto('http://palazzo.test'+url,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${out}/${n}.png`,fullPage:!!full});await p.close();console.log(n)}));
await b.close()})();
