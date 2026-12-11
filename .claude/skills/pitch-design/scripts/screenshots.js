const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(800);
const n=await p.evaluate(()=>document.querySelectorAll('.slide').length);
for(let i=0;i<n;i++){await p.evaluate(i=>{location.hash='#f'+(i+1);},i);await p.keyboard.press(i?'ArrowRight':'Home');await p.waitForTimeout(4500);await p.screenshot({path:process.argv[3]+'/s'+String(i+1).padStart(2,'0')+'.jpg',type:'jpeg',quality:70});}
console.log('folien',n,'fehler',JSON.stringify(errs));await b.close();process.exit(0)})();
