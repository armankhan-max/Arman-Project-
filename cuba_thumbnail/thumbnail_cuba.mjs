import fs from 'fs';import {execSync} from 'child_process';import {createRequire} from 'module';const require=createRequire(import.meta.url);
import {feature} from 'topojson-client';import {geoMercator,geoPath} from 'd3-geo';
let pw;try{pw=require('playwright')}catch{pw=require(execSync('npm root -g').toString().trim()+'/playwright')}
const K=96,pr=geoMercator().scale(K*180/Math.PI).center([-79.55,21.6]).translate([630,518]),p=geoPath(pr);
const R=6378137*Math.PI/180,ll=pr.invert([0,0]),x0=ll[0]*R,x1=x0+1280/K*R,yt=6378137*Math.log(Math.tan(Math.PI/4+ll[1]*Math.PI/360)),yb=yt-720/K*R;
if(!fs.existsSync('cubasat.jpg'))execSync(`curl -sSf -m 60 -o cubasat.jpg "https://gibs.earthdata.nasa.gov/wms/epsg3857/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.1.1&LAYERS=BlueMarble_ShadedRelief_Bathymetry&STYLES=&SRS=EPSG:3857&BBOX=${x0},${yb},${x1},${yt}&WIDTH=1920&HEIGHT=1080&FORMAT=image/jpeg"`);
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const C=p(feature(w,w.objects.countries).features.find(f=>f.properties.name==='Cuba'));
const [hx,hy]=pr([-82.34,23.13]);// Havana port
const b64=f=>fs.readFileSync(f).toString('base64');
const cx=985,cy=262,r=212,d=Math.hypot(cx-hx,cy-hy),ux=(cx-hx)/d,uy=(cy-hy)/d;
const mk=(a,b)=>`<style>@font-face{font-family:O;src:url(data:font/woff2;base64,${b64('node_modules/@fontsource/oswald/files/oswald-latin-500-normal.woff2')})}body{margin:0}text{font:128px O;fill:#fff}</style>
<svg width="1280" height="720"><defs><clipPath id="c"><path d="${C}"/></clipPath><clipPath id="k"><circle cx="${cx}" cy="${cy}" r="${r}"/></clipPath>
<filter id="ds" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="4" dy="6" stdDeviation="6" flood-opacity=".75"/></filter>
<radialGradient id="v" r=".75"><stop offset=".5" stop-opacity="0"/><stop offset="1" stop-opacity=".65"/></radialGradient></defs>
<rect width="1280" height="720" fill="#0a1420"/>
<image href="data:image/jpeg;base64,${b64('cubasat.jpg')}" width="1280" height="720" style="filter:saturate(.45) brightness(.75) contrast(1.15)"/>
<rect width="1280" height="720" fill="#0b1c30" opacity=".35"/>
<g clip-path="url(#c)"><image href="data:image/jpeg;base64,${b64('cubasat.jpg')}" width="1280" height="720" style="filter:grayscale(1) brightness(2.3) contrast(1.25)"/><rect width="1280" height="720" fill="#d9682a" style="mix-blend-mode:multiply"/></g>
<path d="${C}" fill="none" stroke="#f08a24" stroke-width="3" stroke-linejoin="round"/><rect width="1280" height="720" fill="url(#v)"/>
<g stroke="#e5172b" fill="none"><path d="M${hx},${hy}L${cx-ux*r},${cy-uy*r}" stroke-width="8"/><circle cx="${hx}" cy="${hy}" r="21" stroke-width="7"/></g>
<g filter="url(#ds)"><circle cx="${cx}" cy="${cy}" r="${r+5}" fill="#e5172b"/></g>
<image href="data:image/jpeg;base64,${b64('cuba.jpg')}" x="${cx-r}" y="${cy-r}" width="${2*r}" height="${2*r}" clip-path="url(#k)" style="filter:contrast(1.08) saturate(1.1)"/>
<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#e5172b" stroke-width="10"/>
<text x="62" y="148" filter="url(#ds)" id="a">${a}</text><rect id="bx" x="60" y="166" width="10" height="130" fill="#e5172b" filter="url(#ds)"/><text x="88" y="284" id="b">${b}</text></svg>`;
const D='/home/user/Arman-Project-/cuba_thumbnail';fs.mkdirSync(D,{recursive:true});
const br=await pw.chromium.launch();
for(const [n,a,b] of [['A_cuba_attacked','CUBA','ATTACKED'],['B_why_cuba','WHY','CUBA?']]){const g=await br.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});await g.setContent(mk(a,b));await g.evaluate(async()=>{await document.fonts.ready;document.getElementById('bx').setAttribute('width',document.getElementById('b').getBBox().width+56)});await g.screenshot({path:`${D}/${n}_1920x1080.jpg`,type:'jpeg',quality:93});}
await br.close();
