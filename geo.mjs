import fs from 'fs';import{createRequire}from'module';const r=createRequire('/home/claude/ag/');const T=r('topojson-client');
const w=JSON.parse(fs.readFileSync('/home/claude/ag/node_modules/world-atlas/countries-50m.json'));
const f=T.feature(w,w.objects.countries).features;console.log(f.length,f.slice(0,3).map(z=>[z.id,z.properties]));
const us=f.find(z=>z.id=='840');const P=us.geometry.coordinates.filter(p=>{const c=p[0][0];return c[0]>-126&&c[1]>24&&c[1]<50&&c[0]<-60});console.log('polis',P.length);
const my=l=>Math.log(Math.tan(Math.PI/4+l*Math.PI/360))*180/Math.PI,iy=y=>(Math.atan(Math.exp(y*Math.PI/180))*2-Math.PI/2)*180/Math.PI;
const mv=(lo,la,dx,dy,a)=>{const cx=-96,cy=my(39);const x=lo-cx,y=my(la)-cy,c=Math.cos(a),s=Math.sin(a);return[cx+dx+x*c-y*s,iy(cy+dy+x*s+y*c)]};
for(const[dx,dy,a]of[[58,2,.12],[58,-1,.2],[57,0,.17]]){console.log(dx,dy,a);for(const[n,lo,la]of[['NYC',-74,40.7],['Maine',-67,45],['CapeCod',-70,41.7],['Miami',-80.2,25.8],['Seattle',-124,48],['SanDiego',-117,32.5],['Brownsv',-97.2,25.9],['Kansas',-98,38.5],['Kentucky',-85,37.5],['Illinois',-89,40],['Minn',-95,49]])console.log('  ',n,mv(lo,la,dx,dy,a).map(v=>+v.toFixed(1)).join(' '))}
console.log('----');
for(const[dx,dy,a]of[[61,-3,.24],[62,-3,.22],[62,-5,.2]]){console.log(dx,dy,a);for(const[n,lo,la]of[['NYC',-74,40.7],['Maine',-67,45],['CapeCod',-70,41.7],['Hatteras',-75.5,35.2],['Miami',-80.2,25.8],['Seattle',-124,48],['SanDiego',-117,32.5]])console.log('  ',n,mv(lo,la,dx,dy,a).map(v=>+v.toFixed(1)).join(' '));
 // Azores inversa
 const cx=-96,cy=my(39);const X=-28-cx-dx,Y=my(38.6)-cy-dy,c=Math.cos(-a),s=Math.sin(-a);console.log('   Azores caen en',(X*c-Y*s+cx).toFixed(1),iy(X*s+Y*c+cy).toFixed(1))}
