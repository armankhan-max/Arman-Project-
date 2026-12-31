import fs from 'fs';import {createRequire} from 'module';const require=createRequire(import.meta.url);
import {feature,mesh} from 'topojson-client';import {geoMercator,geoPath} from 'd3-geo';
const {chromium}=(()=>{try{return require('playwright')}catch{return require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright')}})();
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const all=feature(w,w.objects.countries).features;
const pr=geoMercator().scale(25*180/Math.PI).center([48.3,29.6]).translate([640,413]);
const p=geoPath(pr);
const hosts=['Jordan','Iraq','Kuwait','Bahrain','Qatar','United Arab Emirates','Saudi Arabia','Oman'];
const by=n=>all.find(f=>f.properties.name===n);
for(const n of [...hosts,'Iran'])if(!by(n))throw n;
const near=all.filter(f=>{const b=p.bounds(f),big=b[0][0]<-2500&&b[1][0]>2500;if(big)console.log('skip',f.properties.name);return !big});const land=near.map(f=>p(f)).filter(Boolean).join('');
const H=hosts.map(n=>p(by(n))).join(''), I=p(by('Iran'));
const borders=p(mesh(w,w.objects.countries,(a,b)=>a!==b));
// name, base lon/lat, label centre
const P=[['JORDAN',36.78,31.83,190,300],['IRAQ',43.96,36.24,395,205],['KUWAIT',47.52,29.35,455,388],
['BAHRAIN',50.61,26.21,480,470],['QATAR',51.31,25.12,610,655],['UAE',54.55,24.25,790,640],
['SAUDI ARABIA',47.58,24.06,360,545],['OMAN',57.7,19.67,1010,610]];
const src=pr([54.2,30.6]);
let arcs='',pins='',labs='';
for(const [n,lo,la,lx,ly] of P){const [x,y]=pr([lo,la]);
 const mx=(x+src[0])/2,my=(y+src[1])/2-Math.hypot(x-src[0],y-src[1])*.22;
 arcs+=`<path d="M${src}Q${mx},${my} ${x},${y}"/>`;
 const W=n.length*19+34;
 labs+=`<path d="M${x},${y}L${lx},${ly}" stroke="#fff" stroke-width="3"/>`;
 pins+=`<circle cx="${x}" cy="${y}" r="26" fill="url(#gl)"/><circle cx="${x}" cy="${y}" r="13" fill="none" stroke="#ffd21f" stroke-width="3"/><circle cx="${x}" cy="${y}" r="7" fill="#fff" stroke="#c00" stroke-width="3"/>`;
 pins+=`<g filter="url(#ds)"><rect x="${lx-W/2}" y="${ly-23}" width="${W}" height="46" fill="#0b0d10"/><rect x="${lx-W/2}" y="${ly-23}" width="7" height="46" fill="#ffd21f"/><text x="${lx+3}" y="${ly+13.5}" class="l">${n}</text></g>`;}
const font=(f,n,wt)=>`@font-face{font-family:${n};font-weight:${wt};src:url(data:font/woff2;base64,${fs.readFileSync(f).toString('base64')})}`;
const html=`<style>${font('node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2','Anton',400)}${font('node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-700-normal.woff2','BC',700)}
body{margin:0}.l{font:700 39px BC;fill:#fff;text-anchor:middle;letter-spacing:.8px}</style>
<svg width="1280" height="720" viewBox="0 0 1280 720"><defs>
<filter id="rel" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".013 .017" numOctaves="6" seed="8"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0"/><feDiffuseLighting surfaceScale="17" lighting-color="#fff"><feDistantLight azimuth="225" elevation="48"/></feDiffuseLighting></filter>
<radialGradient id="gl"><stop offset="0" stop-color="#ffde59"/><stop offset=".4" stop-color="#ff7a00" stop-opacity=".8"/><stop offset="1" stop-color="#ff3000" stop-opacity="0"/></radialGradient>
<linearGradient id="ir" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff2a1f"/><stop offset="1" stop-color="#b80008"/></linearGradient>
<radialGradient id="vg" cx=".52" cy=".52" r=".72"><stop offset=".55" stop-opacity="0"/><stop offset="1" stop-opacity=".75"/></radialGradient>
<filter id="ds" x="-20%" y="-40%" width="140%" height="200%"><feDropShadow dx="0" dy="4" stdDeviation="4" flood-opacity=".7"/></filter>
<filter id="big" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="0" stdDeviation="16" flood-color="#ff2010" flood-opacity=".75"/></filter>
<clipPath id="lc"><path d="${land}"/></clipPath></defs>
<rect width="1280" height="720" fill="#12384f"/><path d="${land}" fill="#6b6558"/>
<path d="${H}" fill="#a88c5c"/>
<g filter="url(#big)"><path d="${I}" fill="url(#ir)"/></g>
<g clip-path="url(#lc)" style="mix-blend-mode:multiply"><rect width="1280" height="720" filter="url(#rel)" opacity=".75"/></g>
<path d="${borders}" fill="none" stroke="#15120e" stroke-width="2"/>
<path d="${H}" fill="none" stroke="#ffe9bd" stroke-width="2"/><path d="${I}" fill="none" stroke="#fff" stroke-width="4"/>
<rect width="1280" height="720" fill="url(#vg)"/>
<g fill="none" stroke="#ffd21f" stroke-width="4" stroke-dasharray="13 8" filter="url(#ds)">${arcs}</g>${labs}
<text x="835" y="325" style="font:400 118px Anton;fill:#fff;text-anchor:middle;letter-spacing:4px" filter="url(#ds)">IRAN</text>
${pins}
<g filter="url(#ds)"><rect width="1280" height="112" fill="#0b0d10"/><rect y="112" width="1280" height="7" fill="#e3120b"/></g>
<text x="640" y="88" textLength="1210" lengthAdjust="spacingAndGlyphs" style="font:400 78px Anton;fill:#fff;text-anchor:middle">U.S. BASES <tspan fill="#ffd21f">HIT</tspan> BY IRANIAN STRIKES</text>
<g filter="url(#ds)"><rect x="24" y="640" width="336" height="56" fill="#e3120b"/><text x="192" y="681" class="l">PENTAGON REVEALS</text></g>
</svg>`;
const out='/home/user/Arman-Project-/iran_bases_thumbnail';fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();
for(const [s,n] of [[1,'1280x720'],[1.5,'1920x1080']]){const g=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:s});await g.setContent(html);await g.evaluate(()=>document.fonts.ready);await g.screenshot({path:`${out}/thumbnail_${n}.png`});}
await b.close();
