import fs from 'fs';import {execSync} from 'child_process';import {createRequire} from 'module';const require=createRequire(import.meta.url);
import {feature,mesh} from 'topojson-client';import {geoMercator,geoPath} from 'd3-geo';
let pw;try{pw=require('playwright')}catch{pw=require(execSync('npm root -g').toString().trim()+'/playwright')}
const K=24,LON=47.5,BOT=17.6; // px per degree, centre longitude, mercator-degree at y=700
const R=6378137*Math.PI/180,x0=(LON-640/K)*R,x1=(LON+640/K)*R,yb=(BOT-20/K)*R,yt=yb+720/K*R;
if(!fs.existsSync('sat.jpg'))execSync(`curl -sSf -m 60 -o sat.jpg "https://gibs.earthdata.nasa.gov/wms/epsg3857/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.1.1&LAYERS=BlueMarble_ShadedRelief_Bathymetry&STYLES=&SRS=EPSG:3857&BBOX=${x0},${yb},${x1},${yt}&WIDTH=2560&HEIGHT=1440&FORMAT=image/jpeg"`);
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json')),O=w.objects.countries,all=feature(w,O).features;
const pr=geoMercator().scale(K*180/Math.PI).center([LON,0]).translate([640,700+BOT*K]),p=geoPath(pr);
const hosts=['Jordan','Iraq','Kuwait','Bahrain','Qatar','United Arab Emirates','Saudi Arabia','Oman'];
const by=n=>all.find(f=>f.properties.name===n);
const H=hosts.map(n=>p(by(n))).join(''),I=p(by('Iran')),B=p(mesh(w,O,(a,b)=>a!==b)),
 HB=p(mesh(w,O,(a,b)=>a!==b&&hosts.includes(a.properties.name)&&hosts.includes(b.properties.name)));
const P=[['JORDAN',36.78,31.83,'l',0],['IRAQ',43.96,36.24,'b',0],['KUWAIT',47.52,29.35,'l',0],['BAHRAIN',50.61,26.21,'l',-27],['QATAR',51.31,25.12,'l',-4],['UAE',54.55,24.25,'b',0],['SAUDI ARABIA',47.58,24.06,'l',8],['OMAN',57.7,19.67,'t',0]];
let out='';
for(const [n,lo,la,s,dy] of P){const [x,y]=pr([lo,la]),W=n.length>8?236:n.length*20+22,h=40;
 const lx=s==='l'?x-W/2-14:x,ly=(s==='b'?y+36:s==='t'?y-36:y)+dy;
 out+=`<rect x="${lx-W/2}" y="${ly-h/2}" width="${W}" height="${h}" fill="#0a0a0a"/><text x="${lx}" y="${ly+12.5}" class="l">${n}</text><circle cx="${x}" cy="${y}" r="8" fill="#fff" stroke="#0a0a0a" stroke-width="4"/>`;}
const small=[['EGYPT',29.5,26.6],['SYRIA',38.6,35.1],['SUDAN',31.5,19],['PAKISTAN',66,28.3],['AFGHANISTAN',66.2,33.6]].map(([n,a,b])=>{const [x,y]=pr([a,b]);return `<text x="${x}" y="${y}" class="s">${n}</text>`}).join('');
const [ix,iy]=pr([54.6,32.6]);
const F='/usr/share/fonts/opentype/inter/Inter-Black.otf',b64=f=>fs.readFileSync(f).toString('base64');
const html=`<style>@font-face{font-family:IB;src:url(data:font/otf;base64,${b64(F)})}@font-face{font-family:BC;src:url(data:font/woff2;base64,${b64('node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-700-normal.woff2')})}
body{margin:0}.l{font:28px IB;fill:#fff;text-anchor:middle}.s{font:24px BC;fill:#fff;opacity:.75;text-anchor:middle;letter-spacing:1px;paint-order:stroke;stroke:#000;stroke-opacity:.5;stroke-width:3px}</style>
<svg width="1280" height="720"><image href="data:image/jpeg;base64,${b64('sat.jpg')}" width="1280" height="720" style="filter:brightness(.8) saturate(.8) contrast(1.1)"/>
<path d="${B}" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="1.3"/>
<path d="${H}" fill="#e8201c" fill-opacity=".86"/><path d="${HB}" fill="none" stroke="#ffb3a8" stroke-width="1.8"/>
<path d="${I}" fill="#000" fill-opacity=".28" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>
${small}<text x="${ix}" y="${iy+30}" style="font:84px IB;fill:#fff;text-anchor:middle;letter-spacing:4px;paint-order:stroke;stroke:#000;stroke-opacity:.6;stroke-width:8px">IRAN</text>${out}
<rect x="42" y="38" width="1196" height="76" fill="#f4f4f4"/><text x="640" y="94" textLength="1156" lengthAdjust="spacingAndGlyphs" style="font:52px IB;fill:#111;text-anchor:middle">U.S. BASES HIT BY IRANIAN STRIKES</text>
<rect x="9" y="9" width="1262" height="702" fill="none" stroke="#d40000" stroke-width="18"/></svg>`;
const b=await pw.chromium.launch();
for(const [s,n] of [[1,'1280x720.png'],[1.5,'1920x1080.jpg']]){const g=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:s});await g.setContent(html);await g.evaluate(()=>document.fonts.ready);await g.screenshot({path:'v2_'+n,...(n.endsWith('jpg')?{type:'jpeg',quality:93}:{})});}
await b.close();
