// Ekte stagingside og ekte renderer. Svaret endres bare i denne nettleseren; serveren får ingen endring.
const inn=require('./logg_inn.js');const fs=require('fs');const rader=JSON.parse(fs.readFileSync(__dirname+'/rader.json'));
const ingen='Ingen arrangementer passer interessene du har lagret. Prøv andre ord i Butler-samtalen, for eksempel et videre tema.';
let modus;const gaa=(o,f)=>{if(o&&typeof o==='object'){f(o);for(const v of Object.values(o))gaa(v,f)}};
let innsatt=0;
const endre=j=>{gaa(j,o=>{
 if(Array.isArray(o)){const i=o.findIndex(e=>e&&e.List&&e.List.keypath==='arendalsukaMatching.state.recommendedSessions');
  if(i>0&&!JSON.stringify(o).includes('sessionMatchMessage')&&modus!=='forslag'){const t=JSON.parse(JSON.stringify(o[i-1]));const k=Object.keys(t)[0];delete t[k].text;t[k].keypath='arendalsukaMatching.state.sessionMatchMessage';if(t[k].modifiers){t[k].modifiers.fontSize=14;t[k].modifiers.fontWeight='medium';t[k].modifiers.foregroundColor='#1a1c19'}o.splice(i,0,t);innsatt++;console.log('mal',JSON.stringify(t).slice(0,400))}}
 else{ if('recommendedSessions' in o&&'myInterests' in o){o.sessionMatchMessage=modus==='ingen'?ingen:'';o.recommendedSessions=modus==='forslag'?rader:[]}
  if(o.program&&'visibleSessionCards' in o.program&&o.ui&&modus==='fordeg'){o.program.visibleSessionCards=[];o.program.emptyState=ingen;o.program.loadingHint='';o.ui.emptyState=ingen;o.ui.resultSummary='Viser 0 av 0 treff. Snevre inn med søk, dag, tema eller formål.'}}
});return j};
(async()=>{const{b,c,BASE}=await inn('A');try{for(const [m,konf,navn,vp] of [['ingen','Arendalsuka Matches','matches-ingen-treff',[1100,700]],['ingen','Arendalsuka Matches','matches-ingen-treff-mobil',[390,844]],['forslag','Arendalsuka Matches','matches-med-forslag',[1100,1000]],['fordeg','Arendalsuka Participant Program','program-fordeg-ingen-treff',[1100,900]]]){
 modus=m;const p=await c.newPage();await p.setViewportSize({width:vp[0],height:vp[1]});
 await p.route(/porthole\/(bootstrap|action)/,async r=>{let s;try{s=await r.fetch()}catch{return}const t=await s.text();let j;try{j=JSON.parse(t)}catch{return r.fulfill({response:s})}await r.fulfill({response:s,body:JSON.stringify(endre(j))})});
 await p.goto(BASE+'/porthole?configurationName='+encodeURIComponent(konf),{timeout:45000});await p.waitForTimeout(10000);
 await p.screenshot({path:`${__dirname}/${navn}-v1.png`});console.log(navn,innsatt);await p.close();}
}finally{await b.close()}})().catch(e=>{console.error(String(e).slice(0,400));process.exit(1)});
