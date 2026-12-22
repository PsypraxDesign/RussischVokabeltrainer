// Hat jede Sprechblase einen Wiederholen-Knopf (Gorod.hoerKnopf), und spricht er den ganzen Satz?
// node werkzeuge/sprechblasen_pruefen.js <ordner für Bilder> <modul,modul,…>   (eigener Testserver auf Port 5090; „FEHLT“ = nachbessern)
const {starte}=require('./raum_pruefen.js');
const [Z,liste]=process.argv.slice(2);
(async()=>{const t=await starte({port:5090,breite:1280,hoehe:800});const p=t.page;try{
 await p.evaluate(()=>{window.__s=[];Stimmen.sage=(x)=>{window.__s.push(x);return Promise.resolve()}});
 for(const m of liste.split(',')){
  await t.oeffne(m,null,{drei:false}).catch(()=>{});
  const stufen=await p.evaluate(()=>[...document.querySelectorAll('.stufen button[data-stufe]')].map(b=>b.dataset.stufe));
  const aus=[];
  for(const s of stufen){
   await p.evaluate(x=>{const b=document.querySelector(`.stufen button[data-stufe="${x}"]`);b.disabled=false;b.click()},s);await t.pause(450);
   for(let i=0;i<3;i++){await p.evaluate(()=>{const o=document.querySelector('#antworten .antwort:not([disabled])');if(o)o.click()});await t.pause(200);}
   const r=await p.evaluate(()=>{const o={n:0,ohne:[],stumm:[]};
    document.querySelectorAll('.blase,.zeile,.vk-blase,.zd-blase').forEach(b=>{if(b.hidden||!b.offsetWidth)return;o.n++;
     const k=b.querySelector('.blase-hoer,.satz-hoer');if(!k){o.ohne.push(b.className+': '+b.innerText.slice(0,40));return}
     window.__s=[];k.click();const ru=(b.querySelector('.zeile-ru,.ru')||{}).textContent||'';
     const g=x=>x.replace(/\u0301|[^а-яёa-z0-9]/gi,'').toLowerCase();if(window.__s.length!==1||g(window.__s[0]||'')!==g(ru))o.stumm.push(ru+' ≠ '+window.__s)});return o});
   if(r.n){aus.push(`${s}:${r.n}`);if(r.ohne.length||r.stumm.length)console.log('FEHLT',m,s,JSON.stringify(r));
    if(!aus.bild){aus.bild=1;await p.screenshot({path:`${Z}/${m}_${s}.png`})}}
  }
  console.log(m,stufen.length+' Stufen, Blasen:',aus.join(' ')||'keine');
 }
 console.log(t.fehler.length?'KONSOLE '+[...new Set(t.fehler)].slice(0,8).join('\n'):'Konsole sauber');
}finally{await t.zu();}})().catch(e=>{console.error(e);process.exit(1)});
