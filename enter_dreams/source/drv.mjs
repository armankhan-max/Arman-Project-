// node drv.mjs still <w> <out-prefix> scene:t scene:t ... | node drv.mjs seg <port> <out.mp4> scene f0 f1
import {createRequire} from 'module';const require=createRequire(import.meta.url);import http from 'http';import fs from 'fs';import {spawn} from 'child_process';
let pw;try{pw=require('playwright')}catch{pw=require('/opt/node22/lib/node_modules/playwright')}
const [,,mode,...a]=process.argv;const mt={js:'text/javascript',html:'text/html',json:'application/json'};
const srv=http.createServer((q,s)=>{const p=import.meta.dirname+q.url.split('?')[0];if(!fs.existsSync(p)||fs.statSync(p).isDirectory()){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':mt[p.split('.').pop()]||'application/octet-stream'});s.end(fs.readFileSync(p))});await new Promise(r=>srv.listen(0,r));
const b=await pw.chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();
p.on('console',m=>{const t=m.text();if(!/GPU stall|PCFSoft|404/.test(t))console.log('>',t.slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,600)));
await p.goto(`http://localhost:${srv.address().port}/src/index.html`);await p.waitForFunction('window.ready',null,{timeout:15000});
let code=0;try{
if(mode==='still'){const w=+a[0];await p.evaluate(([w,h])=>boot(w,h),[w,w*9/16]);let cur='';for(const s of a.slice(2)){const[n,t]=s.split(':');if(n!==cur){console.log(n,'dur',await p.evaluate(n=>load(n),n));cur=n}
 const T0=Date.now();const j=await p.evaluate(t=>frame(t),+t);fs.writeFileSync(`${a[1]}${n}_${(+t).toFixed(1).padStart(5,'0')}.jpg`,Buffer.from(j,'base64'));process.stdout.write((Date.now()-T0)+'ms ')}console.log()}
else if(mode==='chk'){await p.evaluate(()=>boot(320,180));for(const n of a){await p.evaluate(n=>load(n),n);console.log(n,(await p.evaluate(()=>chk())).join(' | '))}}
else{const[out,n,f0,f1,w='1920']=a;await p.evaluate(([w,h])=>boot(w,h),[+w,+w*9/16]);await p.evaluate(n=>load(n),n);
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-threads','1',out+'.part.mp4'],{stdio:['pipe','inherit','inherit']});
 for(let f=+f0;f<+f1;f++){const j=await p.evaluate(t=>frame(t),f/24);if(!ff.stdin.write(Buffer.from(j,'base64')))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c)throw new Error('ffmpeg '+c);fs.renameSync(out+'.part.mp4',out)}
}catch(e){console.log('FAIL',e.stack.slice(0,1500));code=1}
await b.close();srv.close();process.exit(code);
