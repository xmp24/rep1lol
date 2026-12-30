import {createRequire} from 'module';import fs from 'fs';const rq=createRequire(import.meta.url);
const tj=rq('topojson-client'),d3=await import('d3-geo');
const w=rq('world-atlas/countries-50m.json'),w10=rq('world-atlas/countries-10m.json');
const fc=tj.feature(w,w.objects.countries).features,by=n=>fc.find(f=>f.properties.name==n);
const rd=s=>s.replace(/\d+\.\d+/g,m=>(+m).toFixed(1));const out={};
const merc=d3.geoMercator().scale(300).translate([0,0]);
for(const[k,n]of[['gl','Greenland'],['ar','Argentina']]){const f=by(n);let p=d3.geoPath(merc),c=p.centroid(f);const m2=d3.geoMercator().scale(300).translate([-c[0],-c[1]]);const mm=rd(d3.geoPath(m2)(f));const bb=d3.geoPath(m2).bounds(f);
 const g=d3.geoCentroid(f);const e=d3.geoAzimuthalEqualArea().rotate([-g[0],-g[1]]).scale(300).translate([0,0]);const cc=d3.geoPath(e).centroid(f);e.translate([-cc[0],-cc[1]]);out[k]={merc:mm,real:rd(d3.geoPath(e)(f)),bm:bb,br:d3.geoPath(e).bounds(f),am:d3.geoPath(m2).area(f),ar:d3.geoPath(e).area(f)}}
{const f10=tj.feature(w10,w10.objects.countries).features;const near=f10.filter(f=>['Panama','Costa Rica','Colombia'].includes(f.properties.name));const pr=d3.geoMercator().center([-79.75,9.15]).scale(56000).translate([960,560]);pr.clipExtent([[-200,-200],[2120,1280]]);out.pa=near.map(f=>[f.properties.name,rd(d3.geoPath(pr)(f)||'')]);out.pt={car:pr([-79.917,9.37]),pac:pr([-79.56,8.93])}}
{const pr=d3.geoNaturalEarth1().rotate([-150,0]).fitExtent([[60,60],[1860,980]],{type:'Sphere'});out.mundo=rd(d3.geoPath(pr)(tj.feature(rq('world-atlas/countries-110m.json'),rq('world-atlas/countries-110m.json').objects.countries)));out.ciu=Object.fromEntries(Object.entries({KI:[-157.4,1.9],JP:[139.7,35.7],MX:[-99,19.4],BK:[-176.5,.2],ES:[-3.7,40.4]}).map(([k,v])=>[k,pr(v)]))}
fs.writeFileSync('src/geo.json',JSON.stringify(out));for(const k of['gl','ar'])console.log(k,out[k].bm,out[k].br,out[k].am|0,out[k].ar|0);console.log(out.pt,JSON.stringify(out).length)
