"""Rendrer ../skeleton/ med HAVENs web-renderer i headless Chromium. WEB_SRC = mappe med origin/main-filene, SHELL = chrome-headless-shell."""
import json,glob,os,subprocess,tempfile,re,html,sys,hashlib
I=os.path.dirname(os.path.abspath(__file__)); K=I+'/../skeleton'; W=os.environ['WEB_SRC']; SH=os.environ['SHELL_BIN']
cfg=json.load(open(K+'/formaalsspec.cellconfiguration.json'))['skeleton']; rep={'renderer':{f:hashlib.md5(open(W+'/'+f,'rb').read()).hexdigest() for f in sorted(os.listdir(W))}}
esc=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
def run(args): return subprocess.run([SH,'--no-sandbox','--disable-gpu','--allow-file-access-from-files','--hide-scrollbars','--virtual-time-budget=3000','--user-data-dir='+tempfile.mkdtemp()]+args,capture_output=True,text=True,timeout=90).stdout
for sf in sorted(glob.glob(K+'/state-*.json')):
    name=os.path.basename(sf)[6:-5]
    if os.environ.get('ONLY') and name not in os.environ['ONLY'].split(','): continue
    for width,suf in ((1280,''),(390,'-smal')) if name in('spes-dokumentverktoy','beslutning','formaalstre-dokumentverktoy') else ((1280,''),):
        h=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{W}/porthole-webo.css"><style>body{{margin:0;background:#F6F4F1;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif}}</style></head><body><main class="canvas product-view view-mode"><div id="root" class="skeleton-host"></div></main><script>window.__e=[];window.onerror=(m)=>window.__e.push(String(m));const ow=console.warn,oe=console.error;console.warn=(...a)=>window.__e.push('w '+a.join(' '));console.error=(...a)=>window.__e.push('e '+a.join(' '));</script><script src="file://{W}/haven-localization.js"></script><script src="file://{W}/skeleton-runtime.js"></script><script>
const R=window.HavenSkeletonRuntime,sk={esc(cfg)};const r=R.createRenderer({{rootElement:document.getElementById('root'),skeleton:sk,onAction:async()=>({{status:'ok'}})}});if(r.setLayoutContext)r.setLayoutContext({{availableWidth:{width-48},availableHeight:900,capabilities:['pointer']}});r.update({esc(json.load(open(sf)))});
setTimeout(()=>{{const v=R.validateSkeleton?R.validateSkeleton(sk):null;const p=document.createElement('script');p.type='application/json';p.id='rep';p.textContent=JSON.stringify({{valid:v,errors:window.__e,unsupported:[...document.querySelectorAll('[data-skeleton-error],.skeleton-unsupported,.skeleton-visualization-fallback')].map(e=>e.dataset.skeletonError||e.textContent),treeRows:document.querySelectorAll('.skeleton-tree-row').length,tableRows:document.querySelectorAll('.skeleton-visualization-table-row').length,buttons:[...document.querySelectorAll('button')].map(b=>b.textContent).filter(t=>t.length>1),height:document.documentElement.scrollHeight,overflowX:document.documentElement.scrollWidth}});document.body.appendChild(p)}},600)</script></body></html>'''
        t=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); t.write(h); t.close()
        dom=run([f'--window-size={width},900','--dump-dom','file://'+t.name]); m=re.search(r'id="rep">(.*?)</script>',dom,re.S)
        if not m: print('INGEN RAPPORT',name); rep[name+suf]=None; continue
        x=json.loads(html.unescape(m.group(1))); rep[name+suf]=x; png=f'{I}/{name}{suf}-'+os.environ.get('VER','v1')+'.png'
        run([f'--window-size={width},{min(max(x["height"],400),6000)}','--force-device-scale-factor=2','--screenshot='+png,'file://'+t.name]); print(name+suf,{k:v for k,v in x.items() if k!='buttons'},x['buttons'][:14])
json.dump(rep,open(I+'/render-report'+('-'+os.environ['VER'] if os.environ.get('VER') else '')+'.json','w'),ensure_ascii=False,indent=1)
