// Ús: node tools/foto.mjs <url> <sortida.png> [amplada] [alçada] [scrollY ...]
import { chromium } from 'playwright';
const [u,o,w=1440,h=900,...ys]=process.argv.slice(2);
const b=await chromium.launch({channel:'chrome',headless:true}); const c=await b.newContext({viewport:{width:+w,height:+h},isMobile:+w<700,hasTouch:+w<700}); const p=await c.newPage();
const er=[];p.on('console',m=>m.type()==='error'&&er.push(m.text()));p.on('pageerror',e=>er.push(e.message));
await p.goto(u);await p.waitForTimeout(2600);
if(!ys.length)await p.screenshot({path:o}); let k=0;
for(const y of ys){const t=isNaN(y)?await p.evaluate(s=>document.querySelector(s).getBoundingClientRect().top+scrollY,y.split('+')[0])+(+(y.split('+')[1]||0))*h:+y;
 await p.evaluate(t=>scrollTo(0,t),t);await p.waitForTimeout(1100);await p.screenshot({path:o.replace('.png',`-${k++}.png`)});}
console.log('amplada doc',await p.evaluate(()=>document.documentElement.scrollWidth),'alçada',await p.evaluate(()=>document.documentElement.scrollHeight),er.length?er:'sense errors');await b.close();
