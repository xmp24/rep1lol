(()=>{var Yu=Object.defineProperty;var Zr=(i,e,t)=>()=>{if(t)throw t[0];try{return i&&(e=i(i=0)),e}catch(n){throw t=[n],n}};var Zu=(i,e)=>{for(var t in e)Yu(i,t,{get:e[t],enumerable:!0})};function Ju(i){for(let e=i.length-1;e>=0;--e)if(i[e]>=65535)return!0;return!1}function $u(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function nr(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function Xh(){let i=nr("canvas");return i.style.display="block",i}function dc(...i){let e="THREE."+i.shift();Es?Es("log",e,...i):console.log(e,...i)}function qh(i){let e=i[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=i[1];t&&t.isStackTrace?i[0]+=" "+t.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function ot(...i){i=qh(i);let e="THREE."+i.shift();if(Es)Es("warn",e,...i);else{let t=i[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...i)}}function rt(...i){i=qh(i);let e="THREE."+i.shift();if(Es)Es("error",e,...i);else{let t=i[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...i)}}function Qn(...i){let e=i.join(" ");e in Nc||(Nc[e]=!0,ot(...i))}function Yh(i,e,t){return new Promise(function(n,r){function s(){switch(i.clientWaitSync(e,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:r();break;case i.TIMEOUT_EXPIRED:setTimeout(s,t);break;default:n()}}setTimeout(s,t)})}function Us(){let i=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(an[i&255]+an[i>>8&255]+an[i>>16&255]+an[i>>24&255]+"-"+an[e&255]+an[e>>8&255]+"-"+an[e>>16&15|64]+an[e>>24&255]+"-"+an[t&63|128]+an[t>>8&255]+"-"+an[t>>16&255]+an[t>>24&255]+an[n&255]+an[n>>8&255]+an[n>>16&255]+an[n>>24&255]).toLowerCase()}function gt(i,e,t){return Math.max(e,Math.min(t,i))}function ju(i,e){return(i%e+e)%e}function rl(i,e,t){return(1-t)*i+t*e}function Zo(i){return Math.pow(2,Math.floor(Math.log2(i)))}function fc(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function Qu(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=fc(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/t,-1)}function ed(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=fc(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*t)}function td(){let i={enabled:!0,workingColorSpace:er,spaces:{},convert:function(r,s,a){return this.enabled===!1||s===a||!s||!a||(this.spaces[s].transfer===Rt&&(r.r=pi(r.r),r.g=pi(r.g),r.b=pi(r.b)),this.spaces[s].primaries!==this.spaces[a].primaries&&(r.applyMatrix3(this.spaces[s].toXYZ),r.applyMatrix3(this.spaces[a].fromXYZ)),this.spaces[a].transfer===Rt&&(r.r=ys(r.r),r.g=ys(r.g),r.b=ys(r.b))),r},workingToColorSpace:function(r,s){return this.convert(r,this.workingColorSpace,s)},colorSpaceToWorking:function(r,s){return this.convert(r,s,this.workingColorSpace)},getPrimaries:function(r){return this.spaces[r].primaries},getTransfer:function(r){return r===Yn?tr:this.spaces[r].transfer},getToneMappingMode:function(r){return this.spaces[r].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(r,s=this.workingColorSpace){return r.fromArray(this.spaces[s].luminanceCoefficients)},define:function(r){Object.assign(this.spaces,r)},_getMatrix:function(r,s,a){return r.copy(this.spaces[a].fromXYZ).multiply(this.spaces[s].toXYZ)},_getDrawingBufferColorSpace:function(r){return this.spaces[r].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(r=this.workingColorSpace){return this.spaces[r].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],n=[.3127,.329];return i.define({[er]:{primaries:e,whitePoint:n,transfer:tr,toXYZ:Uc,fromXYZ:Fc,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:Ot},outputColorSpaceConfig:{drawingBufferColorSpace:Ot}},[Ot]:{primaries:e,whitePoint:n,transfer:Rt,toXYZ:Uc,fromXYZ:Fc,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:Ot}}}),i}function pi(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function ys(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}function ll(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?Ua.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(ot("Texture: Unable to serialize Texture."),{})}function fl(i,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?i+(e-i)*6*t:t<1/2?e:t<2/3?i+(e-i)*6*(2/3-t):i}function Ml(i,e,t,n,r){for(let s=0,a=i.length-3;s<=a;s+=3){qi.fromArray(i,s);let o=r.x*Math.abs(qi.x)+r.y*Math.abs(qi.y)+r.z*Math.abs(qi.z),l=e.dot(qi),c=t.dot(qi),u=n.dot(qi);if(Math.max(-Math.max(l,c,u),Math.min(l,c,u))>o)return!1}return!0}function xd(i,e,t,n,r,s,a,o){let l;if(e.side===Qt?l=n.intersectTriangle(a,s,r,!0,o):l=n.intersectTriangle(r,s,a,e.side===Fi,o),l===null)return null;fa.copy(o),fa.applyMatrix4(i.matrixWorld);let c=t.ray.origin.distanceTo(fa);return c<t.near||c>t.far?null:{distance:c,point:fa.clone(),object:i}}function pa(i,e,t,n,r,s,a,o,l,c){i.getVertexAttribute("position",o,aa),i.getVertexAttribute("position",l,oa),i.getVertexAttribute("position",c,la);let u=xd(i,e,t,n,aa,oa,la,Kc);if(u){let h=new z;ar.getBarycoord(Kc,aa,oa,la,h),r&&(i.getVertexAttribute("uv",o,ca),i.getVertexAttribute("uv",l,ha),i.getVertexAttribute("uv",c,ua),u.uv=new Oe().addScaledVector(ca,h.x).addScaledVector(ha,h.y).addScaledVector(ua,h.z)),s&&(i.getVertexAttribute("uv1",o,ca),i.getVertexAttribute("uv1",l,ha),i.getVertexAttribute("uv1",c,ua),u.uv1=new Oe().addScaledVector(ca,h.x).addScaledVector(ha,h.y).addScaledVector(ua,h.z)),a&&(i.getVertexAttribute("normal",o,Yc),i.getVertexAttribute("normal",l,Zc),i.getVertexAttribute("normal",c,Jc),u.normal=new z().addScaledVector(Yc,h.x).addScaledVector(Zc,h.y).addScaledVector(Jc,h.z),u.normal.dot(n.direction)>0&&u.normal.multiplyScalar(-1));let d={a:o,b:l,c,normal:new z,materialIndex:0};ar.getNormal(aa,oa,la,d.normal),u.face=d,u.barycoord=h}return u}function pc(){let i=0,e=0,t=0,n=0;function r(s,a,o,l){i=s,e=o,t=-3*s+3*a-2*o-l,n=2*s-2*a+o+l}return{initCatmullRom:function(s,a,o,l,c){r(a,o,c*(o-s),c*(l-a))},initNonuniformCatmullRom:function(s,a,o,l,c,u,h){let d=(a-s)/c-(o-s)/(c+u)+(o-a)/u,f=(o-a)/u-(l-a)/(u+h)+(l-o)/h;d*=u,f*=u,r(a,o,d,f)},calc:function(s){let a=s*s,o=a*s;return i+e*s+t*a+n*o}}}function nh(i,e,t,n,r){let s=(n-e)*.5,a=(r-t)*.5,o=i*i,l=i*o;return(2*t-2*n+s+a)*l+(-3*t+3*n-2*s-a)*o+s*i+t}function Md(i,e){let t=1-i;return t*t*e}function Sd(i,e){return 2*(1-i)*i*e}function bd(i,e){return i*i*e}function $s(i,e,t,n){return Md(i,e)+Sd(i,t)+bd(i,n)}function Ed(i,e){let t=1-i;return t*t*t*e}function Td(i,e){let t=1-i;return 3*t*t*i*e}function wd(i,e){return 3*(1-i)*i*i*e}function Ad(i,e){return i*i*i*e}function js(i,e,t,n,r){return Ed(i,e)+Td(i,t)+wd(i,n)+Ad(i,r)}function Rd(i,e,t=2){let n=e&&e.length,r=n?e[0]*t:i.length,s=Kh(i,0,r,t,!0),a=[];if(!s||s.next===s.prev)return a;let o,l,c;if(n&&(s=Nd(i,e,s,t)),i.length>80*t){o=i[0],l=i[1];let u=o,h=l;for(let d=t;d<r;d+=t){let f=i[d],_=i[d+1];f<o&&(o=f),_<l&&(l=_),f>u&&(u=f),_>h&&(h=_)}c=Math.max(u-o,h-l),c=c!==0?32767/c:0}return yr(s,a,t,o,l,c,0),a}function Kh(i,e,t,n,r){let s;if(r===Wd(i,e,t,n)>0)for(let a=e;a<t;a+=n)s=ih(a/n|0,i[a],i[a+1],s);else for(let a=t-n;a>=e;a-=n)s=ih(a/n|0,i[a],i[a+1],s);return s&&Cs(s,s.next)&&(Sr(s),s=s.next),s}function ji(i,e){if(!i)return i;e||(e=i);let t=i,n;do if(n=!1,!t.steiner&&(Cs(t,t.next)||zt(t.prev,t,t.next)===0)){if(Sr(t),t=e=t.prev,t===t.next)break;n=!0}else t=t.next;while(n||t!==e);return e}function yr(i,e,t,n,r,s,a){if(!i)return;!a&&s&&Bd(i,n,r,s);let o=i;for(;i.prev!==i.next;){let l=i.prev,c=i.next;if(s?Id(i,n,r,s):Cd(i)){e.push(l.i,i.i,c.i),Sr(i),i=c.next,o=c.next;continue}if(i=c,i===o){a?a===1?(i=Pd(ji(i),e),yr(i,e,t,n,r,s,2)):a===2&&Ld(i,e,t,n,r,s):yr(ji(i),e,t,n,r,s,1);break}}}function Cd(i){let e=i.prev,t=i,n=i.next;if(zt(e,t,n)>=0)return!1;let r=e.x,s=t.x,a=n.x,o=e.y,l=t.y,c=n.y,u=Math.min(r,s,a),h=Math.min(o,l,c),d=Math.max(r,s,a),f=Math.max(o,l,c),_=n.next;for(;_!==e;){if(_.x>=u&&_.x<=d&&_.y>=h&&_.y<=f&&Ks(r,o,s,l,a,c,_.x,_.y)&&zt(_.prev,_,_.next)>=0)return!1;_=_.next}return!0}function Id(i,e,t,n){let r=i.prev,s=i,a=i.next;if(zt(r,s,a)>=0)return!1;let o=r.x,l=s.x,c=a.x,u=r.y,h=s.y,d=a.y,f=Math.min(o,l,c),_=Math.min(u,h,d),y=Math.max(o,l,c),g=Math.max(u,h,d),p=Ul(f,_,e,t,n),v=Ul(y,g,e,t,n),b=i.prevZ,S=i.nextZ;for(;b&&b.z>=p&&S&&S.z<=v;){if(b.x>=f&&b.x<=y&&b.y>=_&&b.y<=g&&b!==r&&b!==a&&Ks(o,u,l,h,c,d,b.x,b.y)&&zt(b.prev,b,b.next)>=0||(b=b.prevZ,S.x>=f&&S.x<=y&&S.y>=_&&S.y<=g&&S!==r&&S!==a&&Ks(o,u,l,h,c,d,S.x,S.y)&&zt(S.prev,S,S.next)>=0))return!1;S=S.nextZ}for(;b&&b.z>=p;){if(b.x>=f&&b.x<=y&&b.y>=_&&b.y<=g&&b!==r&&b!==a&&Ks(o,u,l,h,c,d,b.x,b.y)&&zt(b.prev,b,b.next)>=0)return!1;b=b.prevZ}for(;S&&S.z<=v;){if(S.x>=f&&S.x<=y&&S.y>=_&&S.y<=g&&S!==r&&S!==a&&Ks(o,u,l,h,c,d,S.x,S.y)&&zt(S.prev,S,S.next)>=0)return!1;S=S.nextZ}return!0}function Pd(i,e){let t=i;do{let n=t.prev,r=t.next.next;!Cs(n,r)&&jh(n,t,t.next,r)&&Mr(n,r)&&Mr(r,n)&&(e.push(n.i,t.i,r.i),Sr(t),Sr(t.next),t=i=r),t=t.next}while(t!==i);return ji(t)}function Ld(i,e,t,n,r,s){let a=i;do{let o=a.next.next;for(;o!==a.prev;){if(a.i!==o.i&&Gd(a,o)){let l=Qh(a,o);a=ji(a,a.next),l=ji(l,l.next),yr(a,e,t,n,r,s,0),yr(l,e,t,n,r,s,0);return}o=o.next}a=a.next}while(a!==i)}function Nd(i,e,t,n){let r=[];for(let s=0,a=e.length;s<a;s++){let o=e[s]*n,l=s<a-1?e[s+1]*n:i.length,c=Kh(i,o,l,n,!1);c===c.next&&(c.steiner=!0),r.push(kd(c))}r.sort(Dd);for(let s=0;s<r.length;s++)t=Ud(r[s],t);return t}function Dd(i,e){let t=i.x-e.x;if(t===0&&(t=i.y-e.y,t===0)){let n=(i.next.y-i.y)/(i.next.x-i.x),r=(e.next.y-e.y)/(e.next.x-e.x);t=n-r}return t}function Ud(i,e){let t=Fd(i,e);if(!t)return e;let n=Qh(t,i);return ji(n,n.next),ji(t,t.next)}function Fd(i,e){let t=e,n=i.x,r=i.y,s=-1/0,a;if(Cs(i,t))return t;do{if(Cs(i,t.next))return t.next;if(r<=t.y&&r>=t.next.y&&t.next.y!==t.y){let h=t.x+(r-t.y)*(t.next.x-t.x)/(t.next.y-t.y);if(h<=n&&h>s&&(s=h,a=t.x<t.next.x?t:t.next,h===n))return a}t=t.next}while(t!==e);if(!a)return null;let o=a,l=a.x,c=a.y,u=1/0;t=a;do{if(n>=t.x&&t.x>=l&&n!==t.x&&$h(r<c?n:s,r,l,c,r<c?s:n,r,t.x,t.y)){let h=Math.abs(r-t.y)/(n-t.x);Mr(t,i)&&(h<u||h===u&&(t.x>a.x||t.x===a.x&&Od(a,t)))&&(a=t,u=h)}t=t.next}while(t!==o);return a}function Od(i,e){return zt(i.prev,i,e.prev)<0&&zt(e.next,i,i.next)<0}function Bd(i,e,t,n){let r=i;do r.z===0&&(r.z=Ul(r.x,r.y,e,t,n)),r.prevZ=r.prev,r.nextZ=r.next,r=r.next;while(r!==i);r.prevZ.nextZ=null,r.prevZ=null,zd(r)}function zd(i){let e,t=1;do{let n=i,r;i=null;let s=null;for(e=0;n;){e++;let a=n,o=0;for(let c=0;c<t&&(o++,a=a.nextZ,!!a);c++);let l=t;for(;o>0||l>0&&a;)o!==0&&(l===0||!a||n.z<=a.z)?(r=n,n=n.nextZ,o--):(r=a,a=a.nextZ,l--),s?s.nextZ=r:i=r,r.prevZ=s,s=r;n=a}s.nextZ=null,t*=2}while(e>1);return i}function Ul(i,e,t,n,r){return i=(i-t)*r|0,e=(e-n)*r|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,e=(e|e<<8)&16711935,e=(e|e<<4)&252645135,e=(e|e<<2)&858993459,e=(e|e<<1)&1431655765,i|e<<1}function kd(i){let e=i,t=i;do(e.x<t.x||e.x===t.x&&e.y<t.y)&&(t=e),e=e.next;while(e!==i);return t}function $h(i,e,t,n,r,s,a,o){return(r-a)*(e-o)>=(i-a)*(s-o)&&(i-a)*(n-o)>=(t-a)*(e-o)&&(t-a)*(s-o)>=(r-a)*(n-o)}function Ks(i,e,t,n,r,s,a,o){return!(i===a&&e===o)&&$h(i,e,t,n,r,s,a,o)}function Gd(i,e){return i.next.i!==e.i&&i.prev.i!==e.i&&!Hd(i,e)&&(Mr(i,e)&&Mr(e,i)&&Vd(i,e)&&(zt(i.prev,i,e.prev)||zt(i,e.prev,e))||Cs(i,e)&&zt(i.prev,i,i.next)>0&&zt(e.prev,e,e.next)>0)}function zt(i,e,t){return(e.y-i.y)*(t.x-e.x)-(e.x-i.x)*(t.y-e.y)}function Cs(i,e){return i.x===e.x&&i.y===e.y}function jh(i,e,t,n){let r=xa(zt(i,e,t)),s=xa(zt(i,e,n)),a=xa(zt(t,n,i)),o=xa(zt(t,n,e));return!!(r!==s&&a!==o||r===0&&_a(i,t,e)||s===0&&_a(i,n,e)||a===0&&_a(t,i,n)||o===0&&_a(t,e,n))}function _a(i,e,t){return e.x<=Math.max(i.x,t.x)&&e.x>=Math.min(i.x,t.x)&&e.y<=Math.max(i.y,t.y)&&e.y>=Math.min(i.y,t.y)}function xa(i){return i>0?1:i<0?-1:0}function Hd(i,e){let t=i;do{if(t.i!==i.i&&t.next.i!==i.i&&t.i!==e.i&&t.next.i!==e.i&&jh(t,t.next,i,e))return!0;t=t.next}while(t!==i);return!1}function Mr(i,e){return zt(i.prev,i,i.next)<0?zt(i,e,i.next)>=0&&zt(i,i.prev,e)>=0:zt(i,e,i.prev)<0||zt(i,i.next,e)<0}function Vd(i,e){let t=i,n=!1,r=(i.x+e.x)/2,s=(i.y+e.y)/2;do t.y>s!=t.next.y>s&&t.next.y!==t.y&&r<(t.next.x-t.x)*(s-t.y)/(t.next.y-t.y)+t.x&&(n=!n),t=t.next;while(t!==i);return n}function Qh(i,e){let t=Fl(i.i,i.x,i.y),n=Fl(e.i,e.x,e.y),r=i.next,s=e.prev;return i.next=e,e.prev=i,t.next=r,r.prev=t,n.next=t,t.prev=n,s.next=n,n.prev=s,n}function ih(i,e,t,n){let r=Fl(i,e,t);return n?(r.next=n.next,r.prev=n,n.next.prev=r,n.next=r):(r.prev=r,r.next=r),r}function Sr(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function Fl(i,e,t){return{i,x:e,y:t,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function Wd(i,e,t,n){let r=0;for(let s=e,a=t-n;s<t;s+=n)r+=(i[a]-i[s])*(i[s+1]+i[a+1]),a=s;return r}function sh(i){let e=i.length;e>2&&i[e-1].equals(i[0])&&i.pop()}function rh(i,e){for(let t=0;t<e.length;t++)i.push(e[t].x),i.push(e[t].y)}function qd(i,e,t){if(t.shapes=[],Array.isArray(i))for(let n=0,r=i.length;n<r;n++){let s=i[n];t.shapes.push(s.uuid)}else t.shapes.push(i.uuid);return t.options=Object.assign({},e),e.extrudePath!==void 0&&(t.options.extrudePath=e.extrudePath.toJSON()),t}function ss(i){let e={};for(let t in i){e[t]={};for(let n in i[t]){let r=i[t][n];if(ah(r))r.isRenderTargetTexture?(ot("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][n]=null):e[t][n]=r.clone();else if(Array.isArray(r))if(ah(r[0])){let s=[];for(let a=0,o=r.length;a<o;a++)s[a]=r[a].clone();e[t][n]=s}else e[t][n]=r.slice();else e[t][n]=r}}return e}function hn(i){let e={};for(let t=0;t<i.length;t++){let n=ss(i[t]);for(let r in n)e[r]=n[r]}return e}function ah(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function Yd(i){let e=[];for(let t=0;t<i.length;t++)e.push(i[t].clone());return e}function mc(i){let e=i.getRenderTarget();return e===null?i.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:yt.workingColorSpace}function _s(i,e){return!i||i.constructor===e?i:typeof e.BYTES_PER_ELEMENT=="number"?new e(i):Array.prototype.slice.call(i)}function va(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}function tu(i,e,t,n,r){let s=1-i;return s*s*s*e+3*s*s*i*t+3*s*i*i*n+i*i*i*r}function Kd(i,e,t,n,r){let s=1-i;return 3*s*s*(t-e)+6*s*i*(n-t)+3*i*i*(r-n)}function $d(i,e,t,n,r){let s=(i-e)/(r-e);for(let a=0;a<8;a++){let o=tu(s,e,t,n,r)-i;if(Math.abs(o)<1e-10)break;let l=Kd(s,e,t,n,r);if(Math.abs(l)<1e-10)break;s=Math.max(0,Math.min(1,s-o/l))}return s}function oh(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]+=e}function lh(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]*=e}function xc(i,e,t,n){let r=of(n);switch(t){case rc:return i*e;case po:return i*e/r.components*r.byteLength;case mo:return i*e/r.components*r.byteLength;case Bi:return i*e*2/r.components*r.byteLength;case go:return i*e*2/r.components*r.byteLength;case ac:return i*e*3/r.components*r.byteLength;case qn:return i*e*4/r.components*r.byteLength;case _o:return i*e*4/r.components*r.byteLength;case Dr:case Ur:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case Fr:case Or:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case vo:case Mo:return Math.max(i,16)*Math.max(e,8)/4;case xo:case yo:return Math.max(i,8)*Math.max(e,8)/2;case So:case bo:case To:case wo:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case Eo:case Br:case Ao:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Ro:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Co:return Math.floor((i+4)/5)*Math.floor((e+3)/4)*16;case Io:return Math.floor((i+4)/5)*Math.floor((e+4)/5)*16;case Po:return Math.floor((i+5)/6)*Math.floor((e+4)/5)*16;case Lo:return Math.floor((i+5)/6)*Math.floor((e+5)/6)*16;case No:return Math.floor((i+7)/8)*Math.floor((e+4)/5)*16;case Do:return Math.floor((i+7)/8)*Math.floor((e+5)/6)*16;case Uo:return Math.floor((i+7)/8)*Math.floor((e+7)/8)*16;case Fo:return Math.floor((i+9)/10)*Math.floor((e+4)/5)*16;case Oo:return Math.floor((i+9)/10)*Math.floor((e+5)/6)*16;case Bo:return Math.floor((i+9)/10)*Math.floor((e+7)/8)*16;case zo:return Math.floor((i+9)/10)*Math.floor((e+9)/10)*16;case ko:return Math.floor((i+11)/12)*Math.floor((e+9)/10)*16;case Go:return Math.floor((i+11)/12)*Math.floor((e+11)/12)*16;case Ho:case Vo:case Wo:return Math.ceil(i/4)*Math.ceil(e/4)*16;case Xo:case qo:return Math.ceil(i/4)*Math.ceil(e/4)*8;case zr:case Yo:return Math.ceil(i/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function of(i){switch(i){case bn:case tc:return{byteLength:1,components:1};case Ds:case nc:case Xn:return{byteLength:2,components:1};case uo:case fo:return{byteLength:2,components:4};case Wn:case ho:case Pn:return{byteLength:4,components:1};case ic:case sc:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}var fh,Gl,ph,Ir,oo,Ls,Fi,Qt,si,ts,Ns,Hl,Vl,Wl,mh,ns,gh,_h,xh,vh,yh,Mh,Sh,bh,Xl,ql,Eh,Th,wh,Ah,Rh,Ch,Ih,Ph,Lh,Ta,wa,Aa,Ms,Ra,Ca,Ia,Pa,lo,Nh,Dh,ri,Yl,Zl,Jl,Kl,$l,jl,Pr,Ql,vi,Oi,Lr,Nr,Ss,jn,La,kt,co,ec,mn,Uh,yi,bn,tc,nc,Ds,ho,Wn,Pn,Xn,uo,fo,is,ic,sc,rc,ac,qn,ei,ai,po,mo,Bi,go,_o,Dr,Ur,Fr,Or,xo,vo,yo,Mo,So,bo,Eo,To,wo,Br,Ao,Ro,Co,Io,Po,Lo,No,Do,Uo,Fo,Oo,Bo,zo,ko,Go,Ho,Vo,Wo,Xo,qo,zr,Yo,Qs,Na,ba,Pl,Ll,Nl,Dl,Fh,kr,Oh,Yn,Ot,er,tr,Rt,Ea,Bh,zh,kh,Gh,oc,Hh,Vh,lc,cc,Wh,hc,uc,Dn,bs,Ku,Nc,Es,Zh,ti,an,sl,Da,Oe,ln,z,al,Dc,ht,ol,Uc,Fc,yt,as,Ua,nd,Ts,id,cl,en,It,Fa,An,ir,Oa,Tt,os,zn,sd,rd,Ei,Jr,Tn,Oc,Bc,Rn,sr,ad,zc,ls,ci,Kr,Ws,od,ld,kc,Gc,Hc,Vc,cd,cs,hl,ul,dl,yn,bt,hd,ws,Jh,kn,Wi,it,on,rr,Ki,Gn,hi,pl,ui,hs,us,Wc,ml,gl,_l,xl,vl,yl,ar,ni,di,Hn,$r,ds,fs,ps,Ti,wi,Xi,Xs,jr,Qr,qi,ud,Wt,ea,dd,pn,or,lr,St,fd,qs,Sl,Ri,pd,Nn,bl,ms,wn,Ys,Kn,ta,na,cn,El,md,gd,Vn,_d,mi,fi,Tl,ia,sa,Ba,gn,Xc,Yi,ra,qc,aa,oa,la,Yc,Zc,Jc,ca,ha,ua,wl,da,Kc,fa,et,cr,hr,gs,$c,ma,jc,vd,Zs,Js,gi,Zi,yd,ga,Ci,Qc,za,ur,Mn,_i,dr,fr,Ii,$i,Ht,As,ka,Cn,Rs,Ga,eh,th,Al,Rl,Cl,Pi,pr,Ha,mr,Va,gr,_r,xr,Wa,Xa,vr,ii,Ol,Ji,xi,Xd,br,jt,Er,tn,Li,Qi,eu,Zd,Jd,Sn,qa,Mt,es,Ya,Za,Ni,Ja,Ka,$a,ja,In,Di,Qa,eo,to,Tr,Ui,no,io,nu,so,wr,Ar,Il,ch,hh,ro,ya,Ma,$n,Rr,Ai,uh,dh,fn,Cr,Bl,Is,xs,vs,Ps,ao,gc,jd,_c,Qd,ef,tf,nf,sf,rf,af,Sa,zl,Ft,a_,kl,vc=Zr(()=>{fh=0,Gl=1,ph=2,Ir=1,oo=2,Ls=3,Fi=0,Qt=1,si=2,ts=0,Ns=1,Hl=2,Vl=3,Wl=4,mh=5,ns=100,gh=101,_h=102,xh=103,vh=104,yh=200,Mh=201,Sh=202,bh=203,Xl=204,ql=205,Eh=206,Th=207,wh=208,Ah=209,Rh=210,Ch=211,Ih=212,Ph=213,Lh=214,Ta=0,wa=1,Aa=2,Ms=3,Ra=4,Ca=5,Ia=6,Pa=7,lo=0,Nh=1,Dh=2,ri=0,Yl=1,Zl=2,Jl=3,Kl=4,$l=5,jl=6,Pr=7,Ql=300,vi=301,Oi=302,Lr=303,Nr=304,Ss=1e3,jn=1001,La=1002,kt=1003,co=1004,ec=1005,mn=1006,Uh=1007,yi=1008,bn=1009,tc=1010,nc=1011,Ds=1012,ho=1013,Wn=1014,Pn=1015,Xn=1016,uo=1017,fo=1018,is=1020,ic=35902,sc=35899,rc=1021,ac=1022,qn=1023,ei=1026,ai=1027,po=1028,mo=1029,Bi=1030,go=1031,_o=1033,Dr=33776,Ur=33777,Fr=33778,Or=33779,xo=35840,vo=35841,yo=35842,Mo=35843,So=36196,bo=37492,Eo=37496,To=37488,wo=37489,Br=37490,Ao=37491,Ro=37808,Co=37809,Io=37810,Po=37811,Lo=37812,No=37813,Do=37814,Uo=37815,Fo=37816,Oo=37817,Bo=37818,zo=37819,ko=37820,Go=37821,Ho=36492,Vo=36494,Wo=36495,Xo=36283,qo=36284,zr=36285,Yo=36286,Qs=2300,Na=2301,ba=2302,Pl=2303,Ll=2400,Nl=2401,Dl=2402,Fh=3200,kr=0,Oh=1,Yn="",Ot="srgb",er="srgb-linear",tr="linear",Rt="srgb",Ea=7680,Bh=519,zh=512,kh=513,Gh=514,oc=515,Hh=516,Vh=517,lc=518,cc=519,Wh=35044,hc=35048,uc="300 es",Dn=2e3,bs=2001;Ku={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(Ku.Float16Array=Float16Array);Nc={},Es=null;Zh={[Ta]:Ta,[Aa]:Ia,[Ra]:Ra,[Ms]:Ca,[wa]:wa,[Ia]:Aa,[Pa]:Pa,[Ca]:Ms},ti=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[e]===void 0&&(n[e]=[]),n[e].indexOf(t)===-1&&n[e].push(t)}hasEventListener(e,t){let n=this._listeners;return n===void 0?!1:n[e]!==void 0&&n[e].indexOf(t)!==-1}removeEventListener(e,t){let n=this._listeners;if(n===void 0)return;let r=n[e];if(r!==void 0){let s=r.indexOf(t);s!==-1&&r.splice(s,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let n=t[e.type];if(n!==void 0){e.target=this;let r=n.slice(0);for(let s=0,a=r.length;s<a;s++)r[s].call(this,e);e.target=null}}},an=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],sl=Math.PI/180,Da=180/Math.PI;Oe=class{static{this.prototype.isVector2=!0}constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,n=this.y,r=e.elements;return this.x=r[0]*t+r[3]*n+r[6],this.y=r[1]*t+r[4]*n+r[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=gt(this.x,e.x,t.x),this.y=gt(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=gt(this.x,e,t),this.y=gt(this.y,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(gt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(gt(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y;return t*t+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let n=Math.cos(t),r=Math.sin(t),s=this.x-e.x,a=this.y-e.y;return this.x=s*n-a*r+e.x,this.y=s*r+a*n+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},ln=class{constructor(e=0,t=0,n=0,r=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=n,this._w=r}static slerpFlat(e,t,n,r,s,a,o){let l=n[r+0],c=n[r+1],u=n[r+2],h=n[r+3],d=s[a+0],f=s[a+1],_=s[a+2],y=s[a+3];if(h!==y||l!==d||c!==f||u!==_){let g=l*d+c*f+u*_+h*y;g<0&&(d=-d,f=-f,_=-_,y=-y,g=-g);let p=1-o;if(g<.9995){let v=Math.acos(g),b=Math.sin(v);p=Math.sin(p*v)/b,o=Math.sin(o*v)/b,l=l*p+d*o,c=c*p+f*o,u=u*p+_*o,h=h*p+y*o}else{l=l*p+d*o,c=c*p+f*o,u=u*p+_*o,h=h*p+y*o;let v=1/Math.sqrt(l*l+c*c+u*u+h*h);l*=v,c*=v,u*=v,h*=v}}e[t]=l,e[t+1]=c,e[t+2]=u,e[t+3]=h}static multiplyQuaternionsFlat(e,t,n,r,s,a){let o=n[r],l=n[r+1],c=n[r+2],u=n[r+3],h=s[a],d=s[a+1],f=s[a+2],_=s[a+3];return e[t]=o*_+u*h+l*f-c*d,e[t+1]=l*_+u*d+c*h-o*f,e[t+2]=c*_+u*f+o*d-l*h,e[t+3]=u*_-o*h-l*d-c*f,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,n,r){return this._x=e,this._y=t,this._z=n,this._w=r,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let n=e._x,r=e._y,s=e._z,a=e._order,o=Math.cos,l=Math.sin,c=o(n/2),u=o(r/2),h=o(s/2),d=l(n/2),f=l(r/2),_=l(s/2);switch(a){case"XYZ":this._x=d*u*h+c*f*_,this._y=c*f*h-d*u*_,this._z=c*u*_+d*f*h,this._w=c*u*h-d*f*_;break;case"YXZ":this._x=d*u*h+c*f*_,this._y=c*f*h-d*u*_,this._z=c*u*_-d*f*h,this._w=c*u*h+d*f*_;break;case"ZXY":this._x=d*u*h-c*f*_,this._y=c*f*h+d*u*_,this._z=c*u*_+d*f*h,this._w=c*u*h-d*f*_;break;case"ZYX":this._x=d*u*h-c*f*_,this._y=c*f*h+d*u*_,this._z=c*u*_-d*f*h,this._w=c*u*h+d*f*_;break;case"YZX":this._x=d*u*h+c*f*_,this._y=c*f*h+d*u*_,this._z=c*u*_-d*f*h,this._w=c*u*h-d*f*_;break;case"XZY":this._x=d*u*h-c*f*_,this._y=c*f*h-d*u*_,this._z=c*u*_+d*f*h,this._w=c*u*h+d*f*_;break;default:ot("Quaternion: .setFromEuler() encountered an unknown order: "+a)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let n=t/2,r=Math.sin(n);return this._x=e.x*r,this._y=e.y*r,this._z=e.z*r,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,n=t[0],r=t[4],s=t[8],a=t[1],o=t[5],l=t[9],c=t[2],u=t[6],h=t[10],d=n+o+h;if(d>0){let f=.5/Math.sqrt(d+1);this._w=.25/f,this._x=(u-l)*f,this._y=(s-c)*f,this._z=(a-r)*f}else if(n>o&&n>h){let f=2*Math.sqrt(1+n-o-h);this._w=(u-l)/f,this._x=.25*f,this._y=(r+a)/f,this._z=(s+c)/f}else if(o>h){let f=2*Math.sqrt(1+o-n-h);this._w=(s-c)/f,this._x=(r+a)/f,this._y=.25*f,this._z=(l+u)/f}else{let f=2*Math.sqrt(1+h-n-o);this._w=(a-r)/f,this._x=(s+c)/f,this._y=(l+u)/f,this._z=.25*f}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let n=e.dot(t)+1;return n<1e-8?(n=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=n):(this._x=0,this._y=-e.z,this._z=e.y,this._w=n)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=n),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(gt(this.dot(e),-1,1)))}rotateTowards(e,t){let n=this.angleTo(e);if(n===0)return this;let r=Math.min(1,t/n);return this.slerp(e,r),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let n=e._x,r=e._y,s=e._z,a=e._w,o=t._x,l=t._y,c=t._z,u=t._w;return this._x=n*u+a*o+r*c-s*l,this._y=r*u+a*l+s*o-n*c,this._z=s*u+a*c+n*l-r*o,this._w=a*u-n*o-r*l-s*c,this._onChangeCallback(),this}slerp(e,t){let n=e._x,r=e._y,s=e._z,a=e._w,o=this.dot(e);o<0&&(n=-n,r=-r,s=-s,a=-a,o=-o);let l=1-t;if(o<.9995){let c=Math.acos(o),u=Math.sin(c);l=Math.sin(l*c)/u,t=Math.sin(t*c)/u,this._x=this._x*l+n*t,this._y=this._y*l+r*t,this._z=this._z*l+s*t,this._w=this._w*l+a*t,this._onChangeCallback()}else this._x=this._x*l+n*t,this._y=this._y*l+r*t,this._z=this._z*l+s*t,this._w=this._w*l+a*t,this.normalize();return this}slerpQuaternions(e,t,n){return this.copy(e).slerp(t,n)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),n=Math.random(),r=Math.sqrt(1-n),s=Math.sqrt(n);return this.set(r*Math.sin(e),r*Math.cos(e),s*Math.sin(t),s*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},z=class{static{this.prototype.isVector3=!0}constructor(e=0,t=0,n=0){this.x=e,this.y=t,this.z=n}set(e,t,n){return n===void 0&&(n=this.z),this.x=e,this.y=t,this.z=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(Dc.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(Dc.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,n=this.y,r=this.z,s=e.elements;return this.x=s[0]*t+s[3]*n+s[6]*r,this.y=s[1]*t+s[4]*n+s[7]*r,this.z=s[2]*t+s[5]*n+s[8]*r,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,n=this.y,r=this.z,s=e.elements,a=1/(s[3]*t+s[7]*n+s[11]*r+s[15]);return this.x=(s[0]*t+s[4]*n+s[8]*r+s[12])*a,this.y=(s[1]*t+s[5]*n+s[9]*r+s[13])*a,this.z=(s[2]*t+s[6]*n+s[10]*r+s[14])*a,this}applyQuaternion(e){let t=this.x,n=this.y,r=this.z,s=e.x,a=e.y,o=e.z,l=e.w,c=2*(a*r-o*n),u=2*(o*t-s*r),h=2*(s*n-a*t);return this.x=t+l*c+a*h-o*u,this.y=n+l*u+o*c-s*h,this.z=r+l*h+s*u-a*c,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,n=this.y,r=this.z,s=e.elements;return this.x=s[0]*t+s[4]*n+s[8]*r,this.y=s[1]*t+s[5]*n+s[9]*r,this.z=s[2]*t+s[6]*n+s[10]*r,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=gt(this.x,e.x,t.x),this.y=gt(this.y,e.y,t.y),this.z=gt(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=gt(this.x,e,t),this.y=gt(this.y,e,t),this.z=gt(this.z,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(gt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let n=e.x,r=e.y,s=e.z,a=t.x,o=t.y,l=t.z;return this.x=r*l-s*o,this.y=s*a-n*l,this.z=n*o-r*a,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let n=e.dot(this)/t;return this.copy(e).multiplyScalar(n)}projectOnPlane(e){return al.copy(this).projectOnVector(e),this.sub(al)}reflect(e){return this.sub(al.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(gt(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y,r=this.z-e.z;return t*t+n*n+r*r}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,n){let r=Math.sin(t)*e;return this.x=r*Math.sin(n),this.y=Math.cos(t)*e,this.z=r*Math.cos(n),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,n){return this.x=e*Math.sin(t),this.y=n,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),n=this.setFromMatrixColumn(e,1).length(),r=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=n,this.z=r,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,n=Math.sqrt(1-t*t);return this.x=n*Math.cos(e),this.y=t,this.z=n*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},al=new z,Dc=new ln,ht=class{static{this.prototype.isMatrix3=!0}constructor(e,t,n,r,s,a,o,l,c){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,n,r,s,a,o,l,c)}set(e,t,n,r,s,a,o,l,c){let u=this.elements;return u[0]=e,u[1]=r,u[2]=o,u[3]=t,u[4]=s,u[5]=l,u[6]=n,u[7]=a,u[8]=c,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],this}extractBasis(e,t,n){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,r=t.elements,s=this.elements,a=n[0],o=n[3],l=n[6],c=n[1],u=n[4],h=n[7],d=n[2],f=n[5],_=n[8],y=r[0],g=r[3],p=r[6],v=r[1],b=r[4],S=r[7],C=r[2],M=r[5],m=r[8];return s[0]=a*y+o*v+l*C,s[3]=a*g+o*b+l*M,s[6]=a*p+o*S+l*m,s[1]=c*y+u*v+h*C,s[4]=c*g+u*b+h*M,s[7]=c*p+u*S+h*m,s[2]=d*y+f*v+_*C,s[5]=d*g+f*b+_*M,s[8]=d*p+f*S+_*m,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[1],r=e[2],s=e[3],a=e[4],o=e[5],l=e[6],c=e[7],u=e[8];return t*a*u-t*o*c-n*s*u+n*o*l+r*s*c-r*a*l}invert(){let e=this.elements,t=e[0],n=e[1],r=e[2],s=e[3],a=e[4],o=e[5],l=e[6],c=e[7],u=e[8],h=u*a-o*c,d=o*l-u*s,f=c*s-a*l,_=t*h+n*d+r*f;if(_===0)return this.set(0,0,0,0,0,0,0,0,0);let y=1/_;return e[0]=h*y,e[1]=(r*c-u*n)*y,e[2]=(o*n-r*a)*y,e[3]=d*y,e[4]=(u*t-r*l)*y,e[5]=(r*s-o*t)*y,e[6]=f*y,e[7]=(n*l-c*t)*y,e[8]=(a*t-n*s)*y,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,n,r,s,a,o){let l=Math.cos(s),c=Math.sin(s);return this.set(n*l,n*c,-n*(l*a+c*o)+a+e,-r*c,r*l,-r*(-c*a+l*o)+o+t,0,0,1),this}scale(e,t){return Qn("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(ol.makeScale(e,t)),this}rotate(e){return Qn("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(ol.makeRotation(-e)),this}translate(e,t){return Qn("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(ol.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,n,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,n=e.elements;for(let r=0;r<9;r++)if(t[r]!==n[r])return!1;return!0}fromArray(e,t=0){for(let n=0;n<9;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e}clone(){return new this.constructor().fromArray(this.elements)}},ol=new ht,Uc=new ht().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Fc=new ht().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);yt=td();Ua=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let n;if(e instanceof HTMLCanvasElement)n=e;else{as===void 0&&(as=nr("canvas")),as.width=e.width,as.height=e.height;let r=as.getContext("2d");e instanceof ImageData?r.putImageData(e,0,0):r.drawImage(e,0,0,e.width,e.height),n=as}return n.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=nr("canvas");t.width=e.width,t.height=e.height;let n=t.getContext("2d");n.drawImage(e,0,0,e.width,e.height);let r=n.getImageData(0,0,e.width,e.height),s=r.data;for(let a=0;a<s.length;a++)s[a]=pi(s[a]/255)*255;return n.putImageData(r,0,0),t}else if(e.data){let t=e.data.slice(0);for(let n=0;n<t.length;n++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[n]=Math.floor(pi(t[n]/255)*255):t[n]=pi(t[n]);return{data:t,width:e.width,height:e.height}}else return ot("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},nd=0,Ts=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:nd++}),this.uuid=Us(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let n={uuid:this.uuid,url:""},r=this.data;if(r!==null){let s;if(Array.isArray(r)){s=[];for(let a=0,o=r.length;a<o;a++)r[a].isDataTexture?s.push(ll(r[a].image)):s.push(ll(r[a]))}else s=ll(r);n.url=s}return t||(e.images[this.uuid]=n),n}};id=0,cl=new z,en=class i extends ti{constructor(e=i.DEFAULT_IMAGE,t=i.DEFAULT_MAPPING,n=jn,r=jn,s=mn,a=yi,o=qn,l=bn,c=i.DEFAULT_ANISOTROPY,u=Yn){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:id++}),this.uuid=Us(),this.name="",this.source=new Ts(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=n,this.wrapT=r,this.magFilter=s,this.minFilter=a,this.anisotropy=c,this.format=o,this.internalFormat=null,this.type=l,this.offset=new Oe(0,0),this.repeat=new Oe(1,1),this.center=new Oe(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new ht,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=u,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(cl).x}get height(){return this.source.getSize(cl).y}get depth(){return this.source.getSize(cl).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let n=e[t];if(n===void 0){ot(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let r=this[t];if(r===void 0){ot(`Texture.setValues(): property '${t}' does not exist.`);continue}r&&n&&r.isVector2&&n.isVector2||r&&n&&r.isVector3&&n.isVector3||r&&n&&r.isMatrix3&&n.isMatrix3?r.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),t||(e.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==Ql)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case Ss:e.x=e.x-Math.floor(e.x);break;case jn:e.x=e.x<0?0:1;break;case La:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case Ss:e.y=e.y-Math.floor(e.y);break;case jn:e.y=e.y<0?0:1;break;case La:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};en.DEFAULT_IMAGE=null;en.DEFAULT_MAPPING=Ql;en.DEFAULT_ANISOTROPY=1;It=class{static{this.prototype.isVector4=!0}constructor(e=0,t=0,n=0,r=1){this.x=e,this.y=t,this.z=n,this.w=r}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,n,r){return this.x=e,this.y=t,this.z=n,this.w=r,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,n=this.y,r=this.z,s=this.w,a=e.elements;return this.x=a[0]*t+a[4]*n+a[8]*r+a[12]*s,this.y=a[1]*t+a[5]*n+a[9]*r+a[13]*s,this.z=a[2]*t+a[6]*n+a[10]*r+a[14]*s,this.w=a[3]*t+a[7]*n+a[11]*r+a[15]*s,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){let t=gt(e.w,-1,1);this.w=2*Math.acos(t);let n=Math.sqrt(1-t*t);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/n,this.y=e.y/n,this.z=e.z/n),this}setAxisAngleFromRotationMatrix(e){let t,n,r,s,l=e.elements,c=l[0],u=l[4],h=l[8],d=l[1],f=l[5],_=l[9],y=l[2],g=l[6],p=l[10];if(Math.abs(u-d)<.01&&Math.abs(h-y)<.01&&Math.abs(_-g)<.01){if(Math.abs(u+d)<.1&&Math.abs(h+y)<.1&&Math.abs(_+g)<.1&&Math.abs(c+f+p-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let b=(c+1)/2,S=(f+1)/2,C=(p+1)/2,M=(u+d)/4,m=(h+y)/4,E=(_+g)/4;return b>S&&b>C?b<.01?(n=0,r=.707106781,s=.707106781):(n=Math.sqrt(b),r=M/n,s=m/n):S>C?S<.01?(n=.707106781,r=0,s=.707106781):(r=Math.sqrt(S),n=M/r,s=E/r):C<.01?(n=.707106781,r=.707106781,s=0):(s=Math.sqrt(C),n=m/s,r=E/s),this.set(n,r,s,t),this}let v=Math.sqrt((g-_)*(g-_)+(h-y)*(h-y)+(d-u)*(d-u));return Math.abs(v)<.001&&(v=1),this.x=(g-_)/v,this.y=(h-y)/v,this.z=(d-u)/v,this.w=Math.acos((c+f+p-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=gt(this.x,e.x,t.x),this.y=gt(this.y,e.y,t.y),this.z=gt(this.z,e.z,t.z),this.w=gt(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=gt(this.x,e,t),this.y=gt(this.y,e,t),this.z=gt(this.z,e,t),this.w=gt(this.w,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(gt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this.w=e.w+(t.w-e.w)*n,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},Fa=class extends ti{constructor(e=1,t=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:mn,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=n.depth,this.scissor=new It(0,0,e,t),this.scissorTest=!1,this.viewport=new It(0,0,e,t),this.textures=[];let r=n.count;for(let s=0;s<r;s++)this.textures[s]=new en({width:e,height:t,depth:n.depth}),this.textures[s].isRenderTargetTexture=!0,this.textures[s].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:mn,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,n=1){if(this.width!==e||this.height!==t||this.depth!==n){this.width=e,this.height=t,this.depth=n;for(let s=0,a=this.textures.length;s<a;s++){let o=this.textures[s],l=o.images?o.images[0]:o.image;l.width=e,l.height=t,l.depth=n,o.isData3DTexture!==!0&&(o.isArrayTexture=l.depth>1)}let r=this._depthTexture;this.textures.length===0&&r!==null&&r.renderTarget===this&&(r.image.width=e,r.image.height=t,r.image.depth=n),this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,n=e.textures.length;t<n;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let r=Object.assign({},e.textures[t].image);this.textures[t].source=new Ts(r)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},An=class extends Fa{constructor(e=1,t=1,n={}){super(e,t,n),this.isWebGLRenderTarget=!0}},ir=class extends en{constructor(e=null,t=1,n=1,r=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:n,depth:r},this.magFilter=kt,this.minFilter=kt,this.wrapR=jn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}},Oa=class extends en{constructor(e=null,t=1,n=1,r=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:n,depth:r},this.magFilter=kt,this.minFilter=kt,this.wrapR=jn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}},Tt=class i{static{this.prototype.isMatrix4=!0}constructor(e,t,n,r,s,a,o,l,c,u,h,d,f,_,y,g){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,n,r,s,a,o,l,c,u,h,d,f,_,y,g)}set(e,t,n,r,s,a,o,l,c,u,h,d,f,_,y,g){let p=this.elements;return p[0]=e,p[4]=t,p[8]=n,p[12]=r,p[1]=s,p[5]=a,p[9]=o,p[13]=l,p[2]=c,p[6]=u,p[10]=h,p[14]=d,p[3]=f,p[7]=_,p[11]=y,p[15]=g,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],t[9]=n[9],t[10]=n[10],t[11]=n[11],t[12]=n[12],t[13]=n[13],t[14]=n[14],t[15]=n[15],this}copyPosition(e){let t=this.elements,n=e.elements;return t[12]=n[12],t[13]=n[13],t[14]=n[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,n){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),n.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(e,t,n){return this.set(e.x,t.x,n.x,0,e.y,t.y,n.y,0,e.z,t.z,n.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,n=e.elements,r=1/os.setFromMatrixColumn(e,0).length(),s=1/os.setFromMatrixColumn(e,1).length(),a=1/os.setFromMatrixColumn(e,2).length();return t[0]=n[0]*r,t[1]=n[1]*r,t[2]=n[2]*r,t[3]=0,t[4]=n[4]*s,t[5]=n[5]*s,t[6]=n[6]*s,t[7]=0,t[8]=n[8]*a,t[9]=n[9]*a,t[10]=n[10]*a,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,n=e.x,r=e.y,s=e.z,a=Math.cos(n),o=Math.sin(n),l=Math.cos(r),c=Math.sin(r),u=Math.cos(s),h=Math.sin(s);if(e.order==="XYZ"){let d=a*u,f=a*h,_=o*u,y=o*h;t[0]=l*u,t[4]=-l*h,t[8]=c,t[1]=f+_*c,t[5]=d-y*c,t[9]=-o*l,t[2]=y-d*c,t[6]=_+f*c,t[10]=a*l}else if(e.order==="YXZ"){let d=l*u,f=l*h,_=c*u,y=c*h;t[0]=d+y*o,t[4]=_*o-f,t[8]=a*c,t[1]=a*h,t[5]=a*u,t[9]=-o,t[2]=f*o-_,t[6]=y+d*o,t[10]=a*l}else if(e.order==="ZXY"){let d=l*u,f=l*h,_=c*u,y=c*h;t[0]=d-y*o,t[4]=-a*h,t[8]=_+f*o,t[1]=f+_*o,t[5]=a*u,t[9]=y-d*o,t[2]=-a*c,t[6]=o,t[10]=a*l}else if(e.order==="ZYX"){let d=a*u,f=a*h,_=o*u,y=o*h;t[0]=l*u,t[4]=_*c-f,t[8]=d*c+y,t[1]=l*h,t[5]=y*c+d,t[9]=f*c-_,t[2]=-c,t[6]=o*l,t[10]=a*l}else if(e.order==="YZX"){let d=a*l,f=a*c,_=o*l,y=o*c;t[0]=l*u,t[4]=y-d*h,t[8]=_*h+f,t[1]=h,t[5]=a*u,t[9]=-o*u,t[2]=-c*u,t[6]=f*h+_,t[10]=d-y*h}else if(e.order==="XZY"){let d=a*l,f=a*c,_=o*l,y=o*c;t[0]=l*u,t[4]=-h,t[8]=c*u,t[1]=d*h+y,t[5]=a*u,t[9]=f*h-_,t[2]=_*h-f,t[6]=o*u,t[10]=y*h+d}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(sd,e,rd)}lookAt(e,t,n){let r=this.elements;return Tn.subVectors(e,t),Tn.lengthSq()===0&&(Tn.z=1),Tn.normalize(),Ei.crossVectors(n,Tn),Ei.lengthSq()===0&&(Math.abs(n.z)===1?Tn.x+=1e-4:Tn.z+=1e-4,Tn.normalize(),Ei.crossVectors(n,Tn)),Ei.normalize(),Jr.crossVectors(Tn,Ei),r[0]=Ei.x,r[4]=Jr.x,r[8]=Tn.x,r[1]=Ei.y,r[5]=Jr.y,r[9]=Tn.y,r[2]=Ei.z,r[6]=Jr.z,r[10]=Tn.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,r=t.elements,s=this.elements,a=n[0],o=n[4],l=n[8],c=n[12],u=n[1],h=n[5],d=n[9],f=n[13],_=n[2],y=n[6],g=n[10],p=n[14],v=n[3],b=n[7],S=n[11],C=n[15],M=r[0],m=r[4],E=r[8],w=r[12],R=r[1],D=r[5],k=r[9],N=r[13],H=r[2],L=r[6],K=r[10],O=r[14],X=r[3],J=r[7],pe=r[11],he=r[15];return s[0]=a*M+o*R+l*H+c*X,s[4]=a*m+o*D+l*L+c*J,s[8]=a*E+o*k+l*K+c*pe,s[12]=a*w+o*N+l*O+c*he,s[1]=u*M+h*R+d*H+f*X,s[5]=u*m+h*D+d*L+f*J,s[9]=u*E+h*k+d*K+f*pe,s[13]=u*w+h*N+d*O+f*he,s[2]=_*M+y*R+g*H+p*X,s[6]=_*m+y*D+g*L+p*J,s[10]=_*E+y*k+g*K+p*pe,s[14]=_*w+y*N+g*O+p*he,s[3]=v*M+b*R+S*H+C*X,s[7]=v*m+b*D+S*L+C*J,s[11]=v*E+b*k+S*K+C*pe,s[15]=v*w+b*N+S*O+C*he,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[4],r=e[8],s=e[12],a=e[1],o=e[5],l=e[9],c=e[13],u=e[2],h=e[6],d=e[10],f=e[14],_=e[3],y=e[7],g=e[11],p=e[15],v=l*f-c*d,b=o*f-c*h,S=o*d-l*h,C=a*f-c*u,M=a*d-l*u,m=a*h-o*u;return t*(y*v-g*b+p*S)-n*(_*v-g*C+p*M)+r*(_*b-y*C+p*m)-s*(_*S-y*M+g*m)}determinantAffine(){let e=this.elements,t=e[0],n=e[4],r=e[8],s=e[1],a=e[5],o=e[9],l=e[2],c=e[6],u=e[10];return t*(a*u-o*c)-n*(s*u-o*l)+r*(s*c-a*l)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,n){let r=this.elements;return e.isVector3?(r[12]=e.x,r[13]=e.y,r[14]=e.z):(r[12]=e,r[13]=t,r[14]=n),this}invert(){let e=this.elements,t=e[0],n=e[1],r=e[2],s=e[3],a=e[4],o=e[5],l=e[6],c=e[7],u=e[8],h=e[9],d=e[10],f=e[11],_=e[12],y=e[13],g=e[14],p=e[15],v=t*o-n*a,b=t*l-r*a,S=t*c-s*a,C=n*l-r*o,M=n*c-s*o,m=r*c-s*l,E=u*y-h*_,w=u*g-d*_,R=u*p-f*_,D=h*g-d*y,k=h*p-f*y,N=d*p-f*g,H=v*N-b*k+S*D+C*R-M*w+m*E;if(H===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let L=1/H;return e[0]=(o*N-l*k+c*D)*L,e[1]=(r*k-n*N-s*D)*L,e[2]=(y*m-g*M+p*C)*L,e[3]=(d*M-h*m-f*C)*L,e[4]=(l*R-a*N-c*w)*L,e[5]=(t*N-r*R+s*w)*L,e[6]=(g*S-_*m-p*b)*L,e[7]=(u*m-d*S+f*b)*L,e[8]=(a*k-o*R+c*E)*L,e[9]=(n*R-t*k-s*E)*L,e[10]=(_*M-y*S+p*v)*L,e[11]=(h*S-u*M-f*v)*L,e[12]=(o*w-a*D-l*E)*L,e[13]=(t*D-n*w+r*E)*L,e[14]=(y*b-_*C-g*v)*L,e[15]=(u*C-h*b+d*v)*L,this}scale(e){let t=this.elements,n=e.x,r=e.y,s=e.z;return t[0]*=n,t[4]*=r,t[8]*=s,t[1]*=n,t[5]*=r,t[9]*=s,t[2]*=n,t[6]*=r,t[10]*=s,t[3]*=n,t[7]*=r,t[11]*=s,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],n=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],r=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,n,r))}makeTranslation(e,t,n){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,n,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),n=Math.sin(e);return this.set(1,0,0,0,0,t,-n,0,0,n,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,0,n,0,0,1,0,0,-n,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,0,n,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let n=Math.cos(t),r=Math.sin(t),s=1-n,a=e.x,o=e.y,l=e.z,c=s*a,u=s*o;return this.set(c*a+n,c*o-r*l,c*l+r*o,0,c*o+r*l,u*o+n,u*l-r*a,0,c*l-r*o,u*l+r*a,s*l*l+n,0,0,0,0,1),this}makeScale(e,t,n){return this.set(e,0,0,0,0,t,0,0,0,0,n,0,0,0,0,1),this}makeShear(e,t,n,r,s,a){return this.set(1,n,s,0,e,1,a,0,t,r,1,0,0,0,0,1),this}compose(e,t,n){let r=this.elements,s=t._x,a=t._y,o=t._z,l=t._w,c=s+s,u=a+a,h=o+o,d=s*c,f=s*u,_=s*h,y=a*u,g=a*h,p=o*h,v=l*c,b=l*u,S=l*h,C=n.x,M=n.y,m=n.z;return r[0]=(1-(y+p))*C,r[1]=(f+S)*C,r[2]=(_-b)*C,r[3]=0,r[4]=(f-S)*M,r[5]=(1-(d+p))*M,r[6]=(g+v)*M,r[7]=0,r[8]=(_+b)*m,r[9]=(g-v)*m,r[10]=(1-(d+y))*m,r[11]=0,r[12]=e.x,r[13]=e.y,r[14]=e.z,r[15]=1,this}decompose(e,t,n){let r=this.elements;e.x=r[12],e.y=r[13],e.z=r[14];let s=this.determinantAffine();if(s===0)return n.set(1,1,1),t.identity(),this;let a=os.set(r[0],r[1],r[2]).length(),o=os.set(r[4],r[5],r[6]).length(),l=os.set(r[8],r[9],r[10]).length();s<0&&(a=-a),zn.copy(this);let c=1/a,u=1/o,h=1/l;return zn.elements[0]*=c,zn.elements[1]*=c,zn.elements[2]*=c,zn.elements[4]*=u,zn.elements[5]*=u,zn.elements[6]*=u,zn.elements[8]*=h,zn.elements[9]*=h,zn.elements[10]*=h,t.setFromRotationMatrix(zn),n.x=a,n.y=o,n.z=l,this}makePerspective(e,t,n,r,s,a,o=Dn,l=!1){let c=this.elements,u=2*s/(t-e),h=2*s/(n-r),d=(t+e)/(t-e),f=(n+r)/(n-r),_,y;if(l)_=s/(a-s),y=a*s/(a-s);else if(o===Dn)_=-(a+s)/(a-s),y=-2*a*s/(a-s);else if(o===bs)_=-a/(a-s),y=-a*s/(a-s);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return c[0]=u,c[4]=0,c[8]=d,c[12]=0,c[1]=0,c[5]=h,c[9]=f,c[13]=0,c[2]=0,c[6]=0,c[10]=_,c[14]=y,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(e,t,n,r,s,a,o=Dn,l=!1){let c=this.elements,u=2/(t-e),h=2/(n-r),d=-(t+e)/(t-e),f=-(n+r)/(n-r),_,y;if(l)_=1/(a-s),y=a/(a-s);else if(o===Dn)_=-2/(a-s),y=-(a+s)/(a-s);else if(o===bs)_=-1/(a-s),y=-s/(a-s);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return c[0]=u,c[4]=0,c[8]=0,c[12]=d,c[1]=0,c[5]=h,c[9]=0,c[13]=f,c[2]=0,c[6]=0,c[10]=_,c[14]=y,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(e){let t=this.elements,n=e.elements;for(let r=0;r<16;r++)if(t[r]!==n[r])return!1;return!0}fromArray(e,t=0){for(let n=0;n<16;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e[t+9]=n[9],e[t+10]=n[10],e[t+11]=n[11],e[t+12]=n[12],e[t+13]=n[13],e[t+14]=n[14],e[t+15]=n[15],e}},os=new z,zn=new Tt,sd=new z(0,0,0),rd=new z(1,1,1),Ei=new z,Jr=new z,Tn=new z,Oc=new Tt,Bc=new ln,Rn=class i{constructor(e=0,t=0,n=0,r=i.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=n,this._order=r}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,n,r=this._order){return this._x=e,this._y=t,this._z=n,this._order=r,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,n=!0){let r=e.elements,s=r[0],a=r[4],o=r[8],l=r[1],c=r[5],u=r[9],h=r[2],d=r[6],f=r[10];switch(t){case"XYZ":this._y=Math.asin(gt(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-u,f),this._z=Math.atan2(-a,s)):(this._x=Math.atan2(d,c),this._z=0);break;case"YXZ":this._x=Math.asin(-gt(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(o,f),this._z=Math.atan2(l,c)):(this._y=Math.atan2(-h,s),this._z=0);break;case"ZXY":this._x=Math.asin(gt(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(-h,f),this._z=Math.atan2(-a,c)):(this._y=0,this._z=Math.atan2(l,s));break;case"ZYX":this._y=Math.asin(-gt(h,-1,1)),Math.abs(h)<.9999999?(this._x=Math.atan2(d,f),this._z=Math.atan2(l,s)):(this._x=0,this._z=Math.atan2(-a,c));break;case"YZX":this._z=Math.asin(gt(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-u,c),this._y=Math.atan2(-h,s)):(this._x=0,this._y=Math.atan2(o,f));break;case"XZY":this._z=Math.asin(-gt(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(d,c),this._y=Math.atan2(o,s)):(this._x=Math.atan2(-u,f),this._y=0);break;default:ot("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,n===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,n){return Oc.makeRotationFromQuaternion(e),this.setFromRotationMatrix(Oc,t,n)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return Bc.setFromEuler(this),this.setFromQuaternion(Bc,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};Rn.DEFAULT_ORDER="XYZ";sr=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},ad=0,zc=new z,ls=new ln,ci=new Tt,Kr=new z,Ws=new z,od=new z,ld=new ln,kc=new z(1,0,0),Gc=new z(0,1,0),Hc=new z(0,0,1),Vc={type:"added"},cd={type:"removed"},cs={type:"childadded",child:null},hl={type:"childremoved",child:null},ul=!0,dl=!0,yn=class i extends ti{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:ad++}),this.uuid=Us(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let e=new z,t=new Rn,n=new ln,r=new z(1,1,1);function s(){n.setFromEuler(t,!1)}function a(){t.setFromQuaternion(n,void 0,!1)}t._onChange(s),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:r},modelViewMatrix:{value:new Tt},normalMatrix:{value:new ht}}),this.matrix=new Tt,this.matrixWorld=new Tt,this.matrixAutoUpdate=ul,this.matrixWorldAutoUpdate=dl,this.matrixWorldNeedsUpdate=!1,this.layers=new sr,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return ls.setFromAxisAngle(e,t),this.quaternion.multiply(ls),this}rotateOnWorldAxis(e,t){return ls.setFromAxisAngle(e,t),this.quaternion.premultiply(ls),this}rotateX(e){return this.rotateOnAxis(kc,e)}rotateY(e){return this.rotateOnAxis(Gc,e)}rotateZ(e){return this.rotateOnAxis(Hc,e)}translateOnAxis(e,t){return zc.copy(e).applyQuaternion(this.quaternion),this.position.add(zc.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(kc,e)}translateY(e){return this.translateOnAxis(Gc,e)}translateZ(e){return this.translateOnAxis(Hc,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(ci.copy(this.matrixWorld).invert())}lookAt(e,t,n){e.isVector3?Kr.copy(e):Kr.set(e,t,n);let r=this.parent;this.updateWorldMatrix(!0,!1),Ws.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?ci.lookAt(Ws,Kr,this.up):ci.lookAt(Kr,Ws,this.up),this.quaternion.setFromRotationMatrix(ci),r&&(ci.extractRotation(r.matrixWorld),ls.setFromRotationMatrix(ci),this.quaternion.premultiply(ls.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(rt("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent(Vc),cs.child=e,this.dispatchEvent(cs),cs.child=null):rt("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(cd),hl.child=e,this.dispatchEvent(hl),hl.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),ci.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),ci.multiply(e.parent.matrixWorld)),e.applyMatrix4(ci),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent(Vc),cs.child=e,this.dispatchEvent(cs),cs.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let n=0,r=this.children.length;n<r;n++){let a=this.children[n].getObjectByProperty(e,t);if(a!==void 0)return a}}getObjectsByProperty(e,t,n=[]){this[e]===t&&n.push(this);let r=this.children;for(let s=0,a=r.length;s<a;s++)r[s].getObjectsByProperty(e,t,n);return n}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ws,e,od),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ws,ld,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let n=0,r=t.length;n<r;n++)t[n].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let n=0,r=t.length;n<r;n++)t[n].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,n=e.y,r=e.z,s=this.matrix.elements;s[12]+=t-s[0]*t-s[4]*n-s[8]*r,s[13]+=n-s[1]*t-s[5]*n-s[9]*r,s[14]+=r-s[2]*t-s[6]*n-s[10]*r}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let n=0,r=t.length;n<r;n++)t[n].updateMatrixWorld(e)}updateWorldMatrix(e,t,n=!1){let r=this.parent;if(e===!0&&r!==null&&r.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),t===!0){let s=this.children;for(let a=0,o=s.length;a<o;a++)s[a].updateWorldMatrix(!1,!0,n)}return n}toJSON(e){let t=e===void 0||typeof e=="string",n={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let r={};r.uuid=this.uuid,r.type=this.type,r.name=this.name,r.castShadow=this.castShadow,r.receiveShadow=this.receiveShadow,r.visible=this.visible,r.frustumCulled=this.frustumCulled,r.renderOrder=this.renderOrder,r.static=this.static,r.matrixAutoUpdate=this.matrixAutoUpdate,r.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(r.userData=this.userData),r.layers=this.layers.mask,r.matrix=this.matrix.toArray(),r.up=this.up.toArray(),this.pivot!==null&&(r.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(r.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(r.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(r.count=this.count),this.isInstancedMesh&&(r.type="InstancedMesh",r.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(r.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(r.morphTexture=this.morphTexture.toJSON(e))),this.isBatchedMesh&&(r.type="BatchedMesh",r.perObjectFrustumCulled=this.perObjectFrustumCulled,r.sortObjects=this.sortObjects,r.drawRanges=this._drawRanges,r.reservedRanges=this._reservedRanges,r.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),r.instanceInfo=this._instanceInfo.map(o=>({...o})),r.availableInstanceIds=this._availableInstanceIds.slice(),r.availableGeometryIds=this._availableGeometryIds.slice(),r.nextIndexStart=this._nextIndexStart,r.nextVertexStart=this._nextVertexStart,r.geometryCount=this._geometryCount,r.maxInstanceCount=this._maxInstanceCount,r.maxVertexCount=this._maxVertexCount,r.maxIndexCount=this._maxIndexCount,r.geometryInitialized=this._geometryInitialized,r.matricesTexture=this._matricesTexture.toJSON(e),r.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(r.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(r.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(r.boundingBox=this.boundingBox.toJSON()));function s(o,l){return o[l.uuid]===void 0&&(o[l.uuid]=l.toJSON(e)),l.uuid}if(this.isScene)this.background&&(this.background.isColor?r.background=this.background.toJSON():this.background.isTexture&&(r.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(r.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){r.geometry=s(e.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let l=o.shapes;if(Array.isArray(l))for(let c=0,u=l.length;c<u;c++){let h=l[c];s(e.shapes,h)}else s(e.shapes,l)}}if(this.isSkinnedMesh&&(r.bindMode=this.bindMode,r.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(s(e.skeletons,this.skeleton),r.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let l=0,c=this.material.length;l<c;l++)o.push(s(e.materials,this.material[l]));r.material=o}else r.material=s(e.materials,this.material);if(this.children.length>0){r.children=[];for(let o=0;o<this.children.length;o++)r.children.push(this.children[o].toJSON(e).object)}if(this.animations.length>0){r.animations=[];for(let o=0;o<this.animations.length;o++){let l=this.animations[o];r.animations.push(s(e.animations,l))}}if(t){let o=a(e.geometries),l=a(e.materials),c=a(e.textures),u=a(e.images),h=a(e.shapes),d=a(e.skeletons),f=a(e.animations),_=a(e.nodes);o.length>0&&(n.geometries=o),l.length>0&&(n.materials=l),c.length>0&&(n.textures=c),u.length>0&&(n.images=u),h.length>0&&(n.shapes=h),d.length>0&&(n.skeletons=d),f.length>0&&(n.animations=f),_.length>0&&(n.nodes=_)}return n.object=r,n;function a(o){let l=[];for(let c in o){let u=o[c];delete u.metadata,l.push(u)}return l}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let n=0;n<e.children.length;n++){let r=e.children[n];this.add(r.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return Qn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),ul}static set DEFAULT_MATRIX_AUTO_UPDATE(e){Qn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),ul=e}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return Qn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),dl}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(e){Qn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),dl=e}};yn.DEFAULT_UP=new z(0,1,0);bt=class extends yn{constructor(){super(),this.isGroup=!0,this.type="Group"}},hd={type:"move"},ws=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new bt,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new bt,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new z,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new z),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new bt,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new z,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new z,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let n of e.hand.values())this._getHandJoint(t,n)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,n){let r=null,s=null,a=null,o=this._targetRay,l=this._grip,c=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(c&&e.hand){a=!0;for(let y of e.hand.values()){let g=t.getJointPose(y,n),p=this._getHandJoint(c,y);g!==null&&(p.matrix.fromArray(g.transform.matrix),p.matrix.decompose(p.position,p.quaternion,p.scale),p.matrixWorldNeedsUpdate=!0,p.jointRadius=g.radius),p.visible=g!==null}let u=c.joints["index-finger-tip"],h=c.joints["thumb-tip"],d=u.position.distanceTo(h.position),f=.02,_=.005;c.inputState.pinching&&d>f+_?(c.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!c.inputState.pinching&&d<=f-_&&(c.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else l!==null&&e.gripSpace&&(s=t.getPose(e.gripSpace,n),s!==null&&(l.matrix.fromArray(s.transform.matrix),l.matrix.decompose(l.position,l.quaternion,l.scale),l.matrixWorldNeedsUpdate=!0,s.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(s.linearVelocity)):l.hasLinearVelocity=!1,s.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(s.angularVelocity)):l.hasAngularVelocity=!1,l.eventsEnabled&&l.dispatchEvent({type:"gripUpdated",data:e,target:this})));o!==null&&(r=t.getPose(e.targetRaySpace,n),r===null&&s!==null&&(r=s),r!==null&&(o.matrix.fromArray(r.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,r.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(r.linearVelocity)):o.hasLinearVelocity=!1,r.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(r.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(hd)))}return o!==null&&(o.visible=r!==null),l!==null&&(l.visible=s!==null),c!==null&&(c.visible=a!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let n=new bt;n.matrixAutoUpdate=!1,n.visible=!1,e.joints[t.jointName]=n,e.add(n)}return e.joints[t.jointName]}},Jh={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},kn={h:0,s:0,l:0},Wi={h:0,s:0,l:0};it=class{constructor(e,t,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,n)}set(e,t,n){if(t===void 0&&n===void 0){let r=e;r&&r.isColor?this.copy(r):typeof r=="number"?this.setHex(r):typeof r=="string"&&this.setStyle(r)}else this.setRGB(e,t,n);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=Ot){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,yt.colorSpaceToWorking(this,t),this}setRGB(e,t,n,r=yt.workingColorSpace){return this.r=e,this.g=t,this.b=n,yt.colorSpaceToWorking(this,r),this}setHSL(e,t,n,r=yt.workingColorSpace){if(e=ju(e,1),t=gt(t,0,1),n=gt(n,0,1),t===0)this.r=this.g=this.b=n;else{let s=n<=.5?n*(1+t):n+t-n*t,a=2*n-s;this.r=fl(a,s,e+1/3),this.g=fl(a,s,e),this.b=fl(a,s,e-1/3)}return yt.colorSpaceToWorking(this,r),this}setStyle(e,t=Ot){function n(s){s!==void 0&&parseFloat(s)<1&&ot("Color: Alpha component of "+e+" will be ignored.")}let r;if(r=/^(\w+)\(([^\)]*)\)/.exec(e)){let s,a=r[1],o=r[2];switch(a){case"rgb":case"rgba":if(s=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(s[4]),this.setRGB(Math.min(255,parseInt(s[1],10))/255,Math.min(255,parseInt(s[2],10))/255,Math.min(255,parseInt(s[3],10))/255,t);if(s=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(s[4]),this.setRGB(Math.min(100,parseFloat(s[1]))/100,Math.min(100,parseFloat(s[2]))/100,Math.min(100,parseFloat(s[3]))/100,t);break;case"hsl":case"hsla":if(s=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(s[4]),this.setHSL(parseFloat(s[1])/360,parseFloat(s[2])/100,parseFloat(s[3])/100,t);break;default:ot("Color: Unknown color model "+e)}}else if(r=/^\#([A-Fa-f\d]+)$/.exec(e)){let s=r[1],a=s.length;if(a===3)return this.setRGB(parseInt(s.charAt(0),16)/15,parseInt(s.charAt(1),16)/15,parseInt(s.charAt(2),16)/15,t);if(a===6)return this.setHex(parseInt(s,16),t);ot("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=Ot){let n=Jh[e.toLowerCase()];return n!==void 0?this.setHex(n,t):ot("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=pi(e.r),this.g=pi(e.g),this.b=pi(e.b),this}copyLinearToSRGB(e){return this.r=ys(e.r),this.g=ys(e.g),this.b=ys(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=Ot){return yt.workingToColorSpace(on.copy(this),e),Math.round(gt(on.r*255,0,255))*65536+Math.round(gt(on.g*255,0,255))*256+Math.round(gt(on.b*255,0,255))}getHexString(e=Ot){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=yt.workingColorSpace){yt.workingToColorSpace(on.copy(this),t);let n=on.r,r=on.g,s=on.b,a=Math.max(n,r,s),o=Math.min(n,r,s),l,c,u=(o+a)/2;if(o===a)l=0,c=0;else{let h=a-o;switch(c=u<=.5?h/(a+o):h/(2-a-o),a){case n:l=(r-s)/h+(r<s?6:0);break;case r:l=(s-n)/h+2;break;case s:l=(n-r)/h+4;break}l/=6}return e.h=l,e.s=c,e.l=u,e}getRGB(e,t=yt.workingColorSpace){return yt.workingToColorSpace(on.copy(this),t),e.r=on.r,e.g=on.g,e.b=on.b,e}getStyle(e=Ot){yt.workingToColorSpace(on.copy(this),e);let t=on.r,n=on.g,r=on.b;return e!==Ot?`color(${e} ${t.toFixed(3)} ${n.toFixed(3)} ${r.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(n*255)},${Math.round(r*255)})`}offsetHSL(e,t,n){return this.getHSL(kn),this.setHSL(kn.h+e,kn.s+t,kn.l+n)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,n){return this.r=e.r+(t.r-e.r)*n,this.g=e.g+(t.g-e.g)*n,this.b=e.b+(t.b-e.b)*n,this}lerpHSL(e,t){this.getHSL(kn),e.getHSL(Wi),kn.s===0&&(kn.h=Wi.h),Wi.s===0&&(Wi.h=kn.h);let n=rl(kn.h,Wi.h,t),r=rl(kn.s,Wi.s,t),s=rl(kn.l,Wi.l,t);return this.setHSL(n,r,s),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,n=this.g,r=this.b,s=e.elements;return this.r=s[0]*t+s[3]*n+s[6]*r,this.g=s[1]*t+s[4]*n+s[7]*r,this.b=s[2]*t+s[5]*n+s[8]*r,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},on=new it;it.NAMES=Jh;rr=class i{constructor(e,t=1,n=1e3){this.isFog=!0,this.name="",this.color=new it(e),this.near=t,this.far=n}clone(){return new i(this.color,this.near,this.far)}toJSON(){return{type:"Fog",name:this.name,color:this.color.getHex(),near:this.near,far:this.far}}},Ki=class extends yn{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new Rn,this.environmentIntensity=1,this.environmentRotation=new Rn,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},Gn=new z,hi=new z,pl=new z,ui=new z,hs=new z,us=new z,Wc=new z,ml=new z,gl=new z,_l=new z,xl=new It,vl=new It,yl=new It,ar=class i{constructor(e=new z,t=new z,n=new z){this.a=e,this.b=t,this.c=n}static getNormal(e,t,n,r){r.subVectors(n,t),Gn.subVectors(e,t),r.cross(Gn);let s=r.lengthSq();return s>0?r.multiplyScalar(1/Math.sqrt(s)):r.set(0,0,0)}static getBarycoord(e,t,n,r,s){Gn.subVectors(r,t),hi.subVectors(n,t),pl.subVectors(e,t);let a=Gn.dot(Gn),o=Gn.dot(hi),l=Gn.dot(pl),c=hi.dot(hi),u=hi.dot(pl),h=a*c-o*o;if(h===0)return s.set(0,0,0),null;let d=1/h,f=(c*l-o*u)*d,_=(a*u-o*l)*d;return s.set(1-f-_,_,f)}static containsPoint(e,t,n,r){return this.getBarycoord(e,t,n,r,ui)===null?!1:ui.x>=0&&ui.y>=0&&ui.x+ui.y<=1}static getInterpolation(e,t,n,r,s,a,o,l){return this.getBarycoord(e,t,n,r,ui)===null?(l.x=0,l.y=0,"z"in l&&(l.z=0),"w"in l&&(l.w=0),null):(l.setScalar(0),l.addScaledVector(s,ui.x),l.addScaledVector(a,ui.y),l.addScaledVector(o,ui.z),l)}static getInterpolatedAttribute(e,t,n,r,s,a){return xl.setScalar(0),vl.setScalar(0),yl.setScalar(0),xl.fromBufferAttribute(e,t),vl.fromBufferAttribute(e,n),yl.fromBufferAttribute(e,r),a.setScalar(0),a.addScaledVector(xl,s.x),a.addScaledVector(vl,s.y),a.addScaledVector(yl,s.z),a}static isFrontFacing(e,t,n,r){return Gn.subVectors(n,t),hi.subVectors(e,t),Gn.cross(hi).dot(r)<0}set(e,t,n){return this.a.copy(e),this.b.copy(t),this.c.copy(n),this}setFromPointsAndIndices(e,t,n,r){return this.a.copy(e[t]),this.b.copy(e[n]),this.c.copy(e[r]),this}setFromAttributeAndIndices(e,t,n,r){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,n),this.c.fromBufferAttribute(e,r),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return Gn.subVectors(this.c,this.b),hi.subVectors(this.a,this.b),Gn.cross(hi).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return i.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return i.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,n,r,s){return i.getInterpolation(e,this.a,this.b,this.c,t,n,r,s)}containsPoint(e){return i.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return i.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let n=this.a,r=this.b,s=this.c,a,o;hs.subVectors(r,n),us.subVectors(s,n),ml.subVectors(e,n);let l=hs.dot(ml),c=us.dot(ml);if(l<=0&&c<=0)return t.copy(n);gl.subVectors(e,r);let u=hs.dot(gl),h=us.dot(gl);if(u>=0&&h<=u)return t.copy(r);let d=l*h-u*c;if(d<=0&&l>=0&&u<=0&&l-u>0)return a=l/(l-u),t.copy(n).addScaledVector(hs,a);_l.subVectors(e,s);let f=hs.dot(_l),_=us.dot(_l);if(_>=0&&f<=_)return t.copy(s);let y=f*c-l*_;if(y<=0&&c>=0&&_<=0)return o=c/(c-_),t.copy(n).addScaledVector(us,o);let g=u*_-f*h;if(g<=0&&h-u>=0&&f-_>=0)return Wc.subVectors(s,r),o=(h-u)/(h-u+(f-_)),t.copy(r).addScaledVector(Wc,o);let p=1/(g+y+d);return a=y*p,o=d*p,t.copy(n).addScaledVector(hs,a).addScaledVector(us,o)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},ni=class{constructor(e=new z(1/0,1/0,1/0),t=new z(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t+=3)this.expandByPoint(Hn.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,n=e.count;t<n;t++)this.expandByPoint(Hn.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let n=Hn.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(n),this.max.copy(e).add(n),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let n=e.geometry;if(n!==void 0){let s=n.getAttribute("position");if(t===!0&&s!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let a=0,o=s.count;a<o;a++)e.isMesh===!0?e.getVertexPosition(a,Hn):Hn.fromBufferAttribute(s,a),Hn.applyMatrix4(e.matrixWorld),this.expandByPoint(Hn);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),$r.copy(e.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),$r.copy(n.boundingBox)),$r.applyMatrix4(e.matrixWorld),this.union($r)}let r=e.children;for(let s=0,a=r.length;s<a;s++)this.expandByObject(r[s],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return e.isEmpty()?!1:(this.clampPoint(e.center,Hn),Hn.distanceToSquared(e.center)<=e.radius*e.radius)}intersectsPlane(e){let t,n;return e.normal.x>0?(t=e.normal.x*this.min.x,n=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,n=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,n+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,n+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,n+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,n+=e.normal.z*this.min.z),t<=-e.constant&&n>=-e.constant}intersectsTriangle(e){if(this.isEmpty()||(this.getCenter(Xs),jr.subVectors(this.max,Xs),ds.subVectors(e.a,Xs),fs.subVectors(e.b,Xs),ps.subVectors(e.c,Xs),!Ml(ud,ds,fs,ps,jr)))return!1;Ti.subVectors(fs,ds),wi.subVectors(ps,fs),Xi.subVectors(ds,ps);let t=[0,-Ti.z,Ti.y,0,-wi.z,wi.y,0,-Xi.z,Xi.y,Ti.z,0,-Ti.x,wi.z,0,-wi.x,Xi.z,0,-Xi.x,-Ti.y,Ti.x,0,-wi.y,wi.x,0,-Xi.y,Xi.x,0];return Ml(t,ds,fs,ps,jr)?(Qr.crossVectors(Ti,wi),t=[Qr.x,Qr.y,Qr.z],Ml(t,ds,fs,ps,jr)):!1}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,Hn).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(Hn).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(di[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),di[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),di[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),di[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),di[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),di[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),di[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),di[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(di),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},di=[new z,new z,new z,new z,new z,new z,new z,new z],Hn=new z,$r=new ni,ds=new z,fs=new z,ps=new z,Ti=new z,wi=new z,Xi=new z,Xs=new z,jr=new z,Qr=new z,qi=new z,ud=[1,0,0,0,1,0,0,0,1];Wt=new z,ea=new Oe,dd=0,pn=class extends ti{constructor(e,t,n=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:dd++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=n,this.usage=Wh,this.updateRanges=[],this.gpuType=Pn,this.version=0,this._normalizationScale=e!==void 0?fc(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,n){e*=this.itemSize,n*=t.itemSize;for(let r=0,s=this.itemSize;r<s;r++)this.array[e+r]=t.array[n+r];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,n=this.count;t<n;t++)ea.fromBufferAttribute(this,t),ea.applyMatrix3(e),this.setXY(t,ea.x,ea.y);else if(this.itemSize===3)for(let t=0,n=this.count;t<n;t++)Wt.fromBufferAttribute(this,t),Wt.applyMatrix3(e),this.setXYZ(t,Wt.x,Wt.y,Wt.z);return this}applyMatrix4(e){for(let t=0,n=this.count;t<n;t++)Wt.fromBufferAttribute(this,t),Wt.applyMatrix4(e),this.setXYZ(t,Wt.x,Wt.y,Wt.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)Wt.fromBufferAttribute(this,t),Wt.applyNormalMatrix(e),this.setXYZ(t,Wt.x,Wt.y,Wt.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)Wt.fromBufferAttribute(this,t),Wt.transformDirection(e),this.setXYZ(t,Wt.x,Wt.y,Wt.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let n=this.array[e*this.itemSize+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.array[e*this.itemSize+t]=n,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=n,this}setXYZ(e,t,n,r){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),r=this._normalize(r)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=r,this}setXYZW(e,t,n,r,s){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),r=this._normalize(r),s=this._normalize(s)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=r,this.array[e+3]=s,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):Qu(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):ed(e,this.array)}},or=class extends pn{constructor(e,t,n){super(new Uint16Array(e),t,n)}},lr=class extends pn{constructor(e,t,n){super(new Uint32Array(e),t,n)}},St=class extends pn{constructor(e,t,n){super(new Float32Array(e),t,n)}},fd=new ni,qs=new z,Sl=new z,Ri=class{constructor(e=new z,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let n=this.center;t!==void 0?n.copy(t):fd.setFromPoints(e).getCenter(n);let r=0;for(let s=0,a=e.length;s<a;s++)r=Math.max(r,n.distanceToSquared(e[s]));return this.radius=Math.sqrt(r),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return this.radius>=0&&e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){if(this.isEmpty()||e.isEmpty())return!1;let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let n=this.center.distanceToSquared(e);return t.copy(e),n>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;qs.subVectors(e,this.center);let t=qs.lengthSq();if(t>this.radius*this.radius){let n=Math.sqrt(t),r=(n-this.radius)*.5;this.center.addScaledVector(qs,r/n),this.radius+=r}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Sl.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(qs.copy(e.center).add(Sl)),this.expandByPoint(qs.copy(e.center).sub(Sl))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},pd=0,Nn=new Tt,bl=new yn,ms=new z,wn=new ni,Ys=new ni,Kn=new z,ta=new z,na=new z,cn=class i extends ti{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:pd++}),this.uuid=Us(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(Ju(e)?lr:or)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,n=0){this.groups.push({start:e,count:t,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let s=new ht().getNormalMatrix(e);n.applyNormalMatrix(s),n.needsUpdate=!0}let r=this.attributes.tangent;return r!==void 0&&(r.transformDirection(e),r.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return Nn.makeRotationFromQuaternion(e),this.applyMatrix4(Nn),this}rotateX(e){return Nn.makeRotationX(e),this.applyMatrix4(Nn),this}rotateY(e){return Nn.makeRotationY(e),this.applyMatrix4(Nn),this}rotateZ(e){return Nn.makeRotationZ(e),this.applyMatrix4(Nn),this}translate(e,t,n){return Nn.makeTranslation(e,t,n),this.applyMatrix4(Nn),this}scale(e,t,n){return Nn.makeScale(e,t,n),this.applyMatrix4(Nn),this}lookAt(e){return bl.lookAt(e),bl.updateMatrix(),this.applyMatrix4(bl.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(ms).negate(),this.translate(ms.x,ms.y,ms.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let n=[];for(let r=0,s=e.length;r<s;r++){let a=e[r];n.push(a.x,a.y,a.z||0)}this.setAttribute("position",new St(n,3))}else{let n=Math.min(e.length,t.count);for(let r=0;r<n;r++){let s=e[r];t.setXYZ(r,s.x,s.y,s.z||0)}e.length>t.count&&ot("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new ni);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){rt("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new z(-1/0,-1/0,-1/0),new z(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let n=0,r=t.length;n<r;n++){let s=t[n];wn.setFromBufferAttribute(s),this.morphTargetsRelative?(ta.addVectors(this.boundingBox.min,wn.min),na.addVectors(this.boundingBox.max,wn.max),this.boundingBox.expandByPoint(ta),this.boundingBox.expandByPoint(na)):(this.boundingBox.expandByPoint(wn.min),this.boundingBox.expandByPoint(wn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&rt('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new Ri);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){rt("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new z,1/0);return}if(e){let n=this.boundingSphere.center;if(wn.setFromBufferAttribute(e),t)for(let s=0,a=t.length;s<a;s++){let o=t[s];Ys.setFromBufferAttribute(o),this.morphTargetsRelative?(ta.addVectors(wn.min,Ys.min),na.addVectors(wn.max,Ys.max),wn.expandByPoint(ta),wn.expandByPoint(na)):(wn.expandByPoint(Ys.min),wn.expandByPoint(Ys.max))}wn.getCenter(n);let r=0;for(let s=0,a=e.count;s<a;s++)Kn.fromBufferAttribute(e,s),r=Math.max(r,n.distanceToSquared(Kn));if(t)for(let s=0,a=t.length;s<a;s++){let o=t[s],l=this.morphTargetsRelative;for(let c=0,u=o.count;c<u;c++)Kn.fromBufferAttribute(o,c),l&&(ms.fromBufferAttribute(e,c),Kn.add(ms)),r=Math.max(r,n.distanceToSquared(Kn))}this.boundingSphere.radius=Math.sqrt(r),isNaN(this.boundingSphere.radius)&&rt('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){rt("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.position,r=t.normal,s=t.uv,a=this.getAttribute("tangent");(a===void 0||a.count!==n.count)&&(a=new pn(new Float32Array(4*n.count),4),this.setAttribute("tangent",a));let o=[],l=[],c=new Uint8Array(n.count);for(let w=0;w<n.count;w++)o[w]=new z,l[w]=new z;let u=new z,h=new z,d=new z,f=new Oe,_=new Oe,y=new Oe,g=new z,p=new z;function v(w,R,D){c[w]=c[R]=c[D]=1,u.fromBufferAttribute(n,w),h.fromBufferAttribute(n,R),d.fromBufferAttribute(n,D),f.fromBufferAttribute(s,w),_.fromBufferAttribute(s,R),y.fromBufferAttribute(s,D),h.sub(u),d.sub(u),_.sub(f),y.sub(f);let k=1/(_.x*y.y-y.x*_.y);isFinite(k)&&(g.copy(h).multiplyScalar(y.y).addScaledVector(d,-_.y).multiplyScalar(k),p.copy(d).multiplyScalar(_.x).addScaledVector(h,-y.x).multiplyScalar(k),o[w].add(g),o[R].add(g),o[D].add(g),l[w].add(p),l[R].add(p),l[D].add(p))}let b=this.groups;b.length===0&&(b=[{start:0,count:e.count}]);for(let w=0,R=b.length;w<R;++w){let D=b[w],k=D.start,N=D.count;for(let H=k,L=Math.min(e.count,k+N);H<L;H+=3)v(e.getX(H+0),e.getX(H+1),e.getX(H+2))}let S=new z,C=new z,M=new z,m=new z;function E(w){M.fromBufferAttribute(r,w),m.copy(M);let R=o[w];S.copy(R),S.sub(M.multiplyScalar(M.dot(R))).normalize(),S.lengthSq()===0&&(Math.abs(m.x)<.9?S.set(1,0,0):S.set(0,1,0),S.crossVectors(m,S).normalize()),C.crossVectors(m,R);let k=C.dot(l[w])<0?-1:1;a.setXYZW(w,S.x,S.y,S.z,k)}for(let w=0,R=n.count;w<R;++w)c[w]&&E(w);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==t.count)n=new pn(new Float32Array(t.count*3),3),this.setAttribute("normal",n);else for(let d=0,f=n.count;d<f;d++)n.setXYZ(d,0,0,0);let r=new z,s=new z,a=new z,o=new z,l=new z,c=new z,u=new z,h=new z;if(e)for(let d=0,f=e.count;d<f;d+=3){let _=e.getX(d+0),y=e.getX(d+1),g=e.getX(d+2);r.fromBufferAttribute(t,_),s.fromBufferAttribute(t,y),a.fromBufferAttribute(t,g),u.subVectors(a,s),h.subVectors(r,s),u.cross(h),o.fromBufferAttribute(n,_),l.fromBufferAttribute(n,y),c.fromBufferAttribute(n,g),o.add(u),l.add(u),c.add(u),n.setXYZ(_,o.x,o.y,o.z),n.setXYZ(y,l.x,l.y,l.z),n.setXYZ(g,c.x,c.y,c.z)}else for(let d=0,f=t.count;d<f;d+=3)r.fromBufferAttribute(t,d+0),s.fromBufferAttribute(t,d+1),a.fromBufferAttribute(t,d+2),u.subVectors(a,s),h.subVectors(r,s),u.cross(h),n.setXYZ(d+0,u.x,u.y,u.z),n.setXYZ(d+1,u.x,u.y,u.z),n.setXYZ(d+2,u.x,u.y,u.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,n=e.count;t<n;t++)Kn.fromBufferAttribute(e,t),Kn.normalize(),e.setXYZ(t,Kn.x,Kn.y,Kn.z)}toNonIndexed(){function e(o,l){let c=o.array,u=o.itemSize,h=o.normalized,d=new c.constructor(l.length*u),f=0,_=0;for(let y=0,g=l.length;y<g;y++){o.isInterleavedBufferAttribute?f=l[y]*o.data.stride+o.offset:f=l[y]*u;for(let p=0;p<u;p++)d[_++]=c[f++]}return new pn(d,u,h)}if(this.index===null)return ot("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new i,n=this.index.array,r=this.attributes;for(let o in r){let l=r[o],c=e(l,n);t.setAttribute(o,c)}let s=this.morphAttributes;for(let o in s){let l=[],c=s[o];for(let u=0,h=c.length;u<h;u++){let d=c[u],f=e(d,n);l.push(f)}t.morphAttributes[o]=l}t.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,l=a.length;o<l;o++){let c=a[o];t.addGroup(c.start,c.count,c.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let l=this.parameters;for(let c in l)l[c]!==void 0&&(e[c]=l[c]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let n=this.attributes;for(let l in n){let c=n[l];e.data.attributes[l]=c.toJSON(e.data)}let r={},s=!1;for(let l in this.morphAttributes){let c=this.morphAttributes[l],u=[];for(let h=0,d=c.length;h<d;h++){let f=c[h];u.push(f.toJSON(e.data))}u.length>0&&(r[l]=u,s=!0)}s&&(e.data.morphAttributes=r,e.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(e.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(e.data.boundingSphere=o.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let n=e.index;n!==null&&this.setIndex(n.clone());let r=e.attributes;for(let c in r){let u=r[c];this.setAttribute(c,u.clone(t))}let s=e.morphAttributes;for(let c in s){let u=[],h=s[c];for(let d=0,f=h.length;d<f;d++)u.push(h[d].clone(t));this.morphAttributes[c]=u}this.morphTargetsRelative=e.morphTargetsRelative;let a=e.groups;for(let c=0,u=a.length;c<u;c++){let h=a[c];this.addGroup(h.start,h.count,h.materialIndex)}let o=e.boundingBox;o!==null&&(this.boundingBox=o.clone());let l=e.boundingSphere;return l!==null&&(this.boundingSphere=l.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}},El=new z,md=new z,gd=new ht,Vn=class{constructor(e=new z(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,n,r){return this.normal.set(e,t,n),this.constant=r,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,n){let r=El.subVectors(n,t).cross(md.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(r,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,n=!0){let r=e.delta(El),s=this.normal.dot(r);if(s===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let a=-(e.start.dot(this.normal)+this.constant)/s;return n===!0&&(a<0||a>1)?null:t.copy(e.start).addScaledVector(r,a)}intersectsLine(e){let t=this.distanceToPoint(e.start),n=this.distanceToPoint(e.end);return t<0&&n>0||n<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let n=t||gd.getNormalMatrix(e),r=this.coplanarPoint(El).applyMatrix4(e),s=this.normal.applyMatrix3(n).normalize();return this.constant=-r.dot(s),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},_d=0,mi=class extends ti{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:_d++}),this.uuid=Us(),this.name="",this.type="Material",this.blending=Ns,this.side=Fi,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=Xl,this.blendDst=ql,this.blendEquation=ns,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new it(0,0,0),this.blendAlpha=0,this.depthFunc=Ms,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Bh,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=Ea,this.stencilZFail=Ea,this.stencilZPass=Ea,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let n=e[t];if(n===void 0){ot(`Material: parameter '${t}' has value of undefined.`);continue}let r=this[t];if(r===void 0){ot(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}r&&r.isColor?r.set(n):r&&r.isVector2&&n&&n.isVector2||r&&r.isEuler&&n&&n.isEuler||r&&r.isVector3&&n&&n.isVector3?r.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(e).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(e).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(e).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(e).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(e).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(s=>s.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function r(s){let a=[];for(let o in s){let l=s[o];delete l.metadata,a.push(l)}return a}if(t){let s=r(e.textures),a=r(e.images);s.length>0&&(n.textures=s),a.length>0&&(n.images=a)}return n}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new it().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance===null?1/0:e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(n=>new Vn().fromJSON(n))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let n=e.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new Oe().fromArray(n)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new Oe().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,n=null;if(t!==null){let r=t.length;n=new Array(r);for(let s=0;s!==r;++s)n[s]=t[s].clone()}return this.clippingPlanes=n,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}},fi=new z,Tl=new z,ia=new z,sa=new z,Ba=class{constructor(e=new z,t=new z(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,fi)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let n=t.dot(this.direction);return n<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=fi.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(fi.copy(this.origin).addScaledVector(this.direction,t),fi.distanceToSquared(e))}distanceSqToSegment(e,t,n,r){Tl.copy(e).add(t).multiplyScalar(.5),ia.copy(t).sub(e).normalize(),sa.copy(this.origin).sub(Tl);let s=e.distanceTo(t)*.5,a=-this.direction.dot(ia),o=sa.dot(this.direction),l=-sa.dot(ia),c=sa.lengthSq(),u=Math.abs(1-a*a),h,d,f,_;if(u>0)if(h=a*l-o,d=a*o-l,_=s*u,h>=0)if(d>=-_)if(d<=_){let y=1/u;h*=y,d*=y,f=h*(h+a*d+2*o)+d*(a*h+d+2*l)+c}else d=s,h=Math.max(0,-(a*d+o)),f=-h*h+d*(d+2*l)+c;else d=-s,h=Math.max(0,-(a*d+o)),f=-h*h+d*(d+2*l)+c;else d<=-_?(h=Math.max(0,-(-a*s+o)),d=h>0?-s:Math.min(Math.max(-s,-l),s),f=-h*h+d*(d+2*l)+c):d<=_?(h=0,d=Math.min(Math.max(-s,-l),s),f=d*(d+2*l)+c):(h=Math.max(0,-(a*s+o)),d=h>0?s:Math.min(Math.max(-s,-l),s),f=-h*h+d*(d+2*l)+c);else d=a>0?-s:s,h=Math.max(0,-(a*d+o)),f=-h*h+d*(d+2*l)+c;return n&&n.copy(this.origin).addScaledVector(this.direction,h),r&&r.copy(Tl).addScaledVector(ia,d),f}intersectSphere(e,t){if(e.radius<0)return null;fi.subVectors(e.center,this.origin);let n=fi.dot(this.direction),r=fi.dot(fi)-n*n,s=e.radius*e.radius;if(r>s)return null;let a=Math.sqrt(s-r),o=n-a,l=n+a;return l<0?null:o<0?this.at(l,t):this.at(o,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(e.normal)+e.constant)/t;return n>=0?n:null}intersectPlane(e,t){let n=this.distanceToPlane(e);return n===null?null:this.at(n,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let n,r,s,a,o,l,c=1/this.direction.x,u=1/this.direction.y,h=1/this.direction.z,d=this.origin;return c>=0?(n=(e.min.x-d.x)*c,r=(e.max.x-d.x)*c):(n=(e.max.x-d.x)*c,r=(e.min.x-d.x)*c),u>=0?(s=(e.min.y-d.y)*u,a=(e.max.y-d.y)*u):(s=(e.max.y-d.y)*u,a=(e.min.y-d.y)*u),n>a||s>r||((s>n||isNaN(n))&&(n=s),(a<r||isNaN(r))&&(r=a),h>=0?(o=(e.min.z-d.z)*h,l=(e.max.z-d.z)*h):(o=(e.max.z-d.z)*h,l=(e.min.z-d.z)*h),n>l||o>r)||((o>n||n!==n)&&(n=o),(l<r||r!==r)&&(r=l),r<0)?null:this.at(n>=0?n:r,t)}intersectsBox(e){return this.intersectBox(e,fi)!==null}intersectTriangle(e,t,n,r,s){let a=this.origin,o=this.direction,l=o.x,c=o.y,u=o.z,h=e.x-a.x,d=e.y-a.y,f=e.z-a.z,_=t.x-a.x,y=t.y-a.y,g=t.z-a.z,p=n.x-a.x,v=n.y-a.y,b=n.z-a.z,S=Math.abs(l),C=Math.abs(c),M=Math.abs(u),m,E,w,R,D,k,N,H,L,K,O,X;if(S>=C&&S>=M?(w=l,k=h,L=_,X=p,l>=0?(m=c,E=u,R=d,D=f,N=y,H=g,K=v,O=b):(m=u,E=c,R=f,D=d,N=g,H=y,K=b,O=v)):C>=M?(w=c,k=d,L=y,X=v,c>=0?(m=u,E=l,R=f,D=h,N=g,H=_,K=b,O=p):(m=l,E=u,R=h,D=f,N=_,H=g,K=p,O=b)):(w=u,k=f,L=g,X=b,u>=0?(m=l,E=c,R=h,D=d,N=_,H=y,K=p,O=v):(m=c,E=l,R=d,D=h,N=y,H=_,K=v,O=p)),w===0)return null;let J=m/w,pe=E/w,he=1/w,Ie=R-J*k,Le=D-pe*k,$=N-J*L,xe=H-pe*L,me=K-J*X,ke=O-pe*X,W=me*xe-ke*$,Ze=Ie*ke-Le*me,re=$*Le-xe*Ie;if(r){if(W<0||Ze<0||re<0)return null}else if((W<0||Ze<0||re<0)&&(W>0||Ze>0||re>0))return null;let Q=W+Ze+re;if(Q===0)return null;let Pe=he*(W*k+Ze*L+re*X);return(Q>0?Pe<0:Pe>0)?null:this.at(Pe/Q,s)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},gn=class extends mi{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new it(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Rn,this.combine=lo,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},Xc=new Tt,Yi=new Ba,ra=new Ri,qc=new z,aa=new z,oa=new z,la=new z,Yc=new z,Zc=new z,Jc=new z,ca=new Oe,ha=new Oe,ua=new Oe,wl=new It,da=new It,Kc=new z,fa=new z,et=class extends yn{constructor(e=new cn,t=new gn){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this.count=e.count,this}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let r=t[n[0]];if(r!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let s=0,a=r.length;s<a;s++){let o=r[s].name||String(s);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=s}}}}getVertexPosition(e,t){return this.getVertexAttribute("position",e,t)}getVertexAttribute(e,t,n){let r=this.geometry,s=r.attributes[e],a=r.morphAttributes[e],o=r.morphTargetsRelative;n.fromBufferAttribute(s,t);let l=this.morphTargetInfluences;if(a&&l){da.setScalar(0);for(let c=0,u=a.length;c<u;c++){let h=l[c];h!==0&&(wl.fromBufferAttribute(a[c],t),o?da.addScaledVector(wl,h):da.addScaledVector(wl.sub(n),h))}n.add(da)}return n}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,r=this.material,s=this.matrixWorld;r!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),ra.copy(n.boundingSphere),ra.applyMatrix4(s),Yi.copy(e.ray).recast(e.near),!(ra.containsPoint(Yi.origin)===!1&&(Yi.intersectSphere(ra,qc)===null||Yi.origin.distanceToSquared(qc)>(e.far-e.near)**2))&&(Xc.copy(s).invert(),Yi.copy(e.ray).applyMatrix4(Xc),!(n.boundingBox!==null&&Yi.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(e,t,Yi)))}_computeIntersections(e,t,n){let r,s=this.geometry,a=this.material,o=s.index,l=s.attributes.position,c=s.attributes.uv,u=s.attributes.uv1,h=s.attributes.normal,d=s.groups,f=s.drawRange;if(o!==null)if(Array.isArray(a))for(let _=0,y=d.length;_<y;_++){let g=d[_],p=a[g.materialIndex],v=Math.max(g.start,f.start),b=Math.min(o.count,Math.min(g.start+g.count,f.start+f.count));for(let S=v,C=b;S<C;S+=3){let M=o.getX(S),m=o.getX(S+1),E=o.getX(S+2);r=pa(this,p,e,n,c,u,h,M,m,E),r&&(r.faceIndex=Math.floor(S/3),r.face.materialIndex=g.materialIndex,t.push(r))}}else{let _=Math.max(0,f.start),y=Math.min(o.count,f.start+f.count);for(let g=_,p=y;g<p;g+=3){let v=o.getX(g),b=o.getX(g+1),S=o.getX(g+2);r=pa(this,a,e,n,c,u,h,v,b,S),r&&(r.faceIndex=Math.floor(g/3),t.push(r))}}else if(l!==void 0)if(Array.isArray(a))for(let _=0,y=d.length;_<y;_++){let g=d[_],p=a[g.materialIndex],v=Math.max(g.start,f.start),b=Math.min(l.count,Math.min(g.start+g.count,f.start+f.count));for(let S=v,C=b;S<C;S+=3){let M=S,m=S+1,E=S+2;r=pa(this,p,e,n,c,u,h,M,m,E),r&&(r.faceIndex=Math.floor(S/3),r.face.materialIndex=g.materialIndex,t.push(r))}}else{let _=Math.max(0,f.start),y=Math.min(l.count,f.start+f.count);for(let g=_,p=y;g<p;g+=3){let v=g,b=g+1,S=g+2;r=pa(this,a,e,n,c,u,h,v,b,S),r&&(r.faceIndex=Math.floor(g/3),t.push(r))}}}};cr=class extends en{constructor(e=null,t=1,n=1,r,s,a,o,l,c=kt,u=kt,h,d){super(null,a,o,l,c,u,r,s,h,d),this.isDataTexture=!0,this.image={data:e,width:t,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}},hr=class extends pn{constructor(e,t,n,r=1){super(e,t,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=r}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}toJSON(){let e=super.toJSON();return e.meshPerAttribute=this.meshPerAttribute,e.isInstancedBufferAttribute=!0,e}},gs=new Tt,$c=new Tt,ma=[],jc=new ni,vd=new Tt,Zs=new et,Js=new Ri,gi=class extends et{constructor(e,t,n){super(e,t),this.isInstancedMesh=!0,this.instanceMatrix=new hr(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.previousMorphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let r=0;r<n;r++)this.setMatrixAt(r,vd)}computeBoundingBox(){let e=this.geometry,t=this.count;this.boundingBox===null&&(this.boundingBox=new ni),e.boundingBox===null&&e.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,gs),jc.copy(e.boundingBox).applyMatrix4(gs),this.boundingBox.union(jc)}computeBoundingSphere(){let e=this.geometry,t=this.count;this.boundingSphere===null&&(this.boundingSphere=new Ri),e.boundingSphere===null&&e.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,gs),Js.copy(e.boundingSphere).applyMatrix4(gs),this.boundingSphere.union(Js)}copy(e,t){return super.copy(e,t),this.instanceMatrix.copy(e.instanceMatrix),this.morphTexture=e.morphTexture!==null?e.morphTexture.clone():null,this.instanceColor=e.instanceColor!==null?e.instanceColor.clone():null,this.count=e.count,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}getColorAt(e,t){return this.instanceColor===null?t.setRGB(1,1,1):t.fromArray(this.instanceColor.array,e*3)}getMatrixAt(e,t){return t.fromArray(this.instanceMatrix.array,e*16)}getMorphAt(e,t){let n=t.morphTargetInfluences,r=this.morphTexture.source.data.data,s=n.length+1,a=e*s+1;for(let o=0;o<n.length;o++)n[o]=r[a+o]}raycast(e,t){let n=this.matrixWorld,r=this.count;if(Zs.geometry=this.geometry,Zs.material=this.material,Zs.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Js.copy(this.boundingSphere),Js.applyMatrix4(n),e.ray.intersectsSphere(Js)!==!1))for(let s=0;s<r;s++){this.getMatrixAt(s,gs),$c.multiplyMatrices(n,gs),Zs.matrixWorld=$c,Zs.raycast(e,ma);for(let a=0,o=ma.length;a<o;a++){let l=ma[a];l.instanceId=s,l.object=this,t.push(l)}ma.length=0}}setColorAt(e,t){return this.instanceColor===null&&(this.instanceColor=new hr(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),t.toArray(this.instanceColor.array,e*3),this}setMatrixAt(e,t){return t.toArray(this.instanceMatrix.array,e*16),this}setMorphAt(e,t){let n=t.morphTargetInfluences,r=n.length+1;this.morphTexture===null&&(this.morphTexture=new cr(new Float32Array(r*this.count),r,this.count,po,Pn));let s=this.morphTexture.source.data.data,a=0;for(let c=0;c<n.length;c++)a+=n[c];let o=this.geometry.morphTargetsRelative?1:1-a,l=r*e;return s[l]=o,s.set(n,l+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this.previousMorphTexture!==null&&(this.previousMorphTexture.dispose(),this.previousMorphTexture=null)}},Zi=new Ri,yd=new Oe(.5,.5),ga=new z,Ci=class{constructor(e=new Vn,t=new Vn,n=new Vn,r=new Vn,s=new Vn,a=new Vn){this.planes=[e,t,n,r,s,a]}set(e,t,n,r,s,a){let o=this.planes;return o[0].copy(e),o[1].copy(t),o[2].copy(n),o[3].copy(r),o[4].copy(s),o[5].copy(a),this}copy(e){let t=this.planes;for(let n=0;n<6;n++)t[n].copy(e.planes[n]);return this}setFromProjectionMatrix(e,t=Dn,n=!1){let r=this.planes,s=e.elements,a=s[0],o=s[1],l=s[2],c=s[3],u=s[4],h=s[5],d=s[6],f=s[7],_=s[8],y=s[9],g=s[10],p=s[11],v=s[12],b=s[13],S=s[14],C=s[15];if(r[0].setComponents(c-a,f-u,p-_,C-v).normalize(),r[1].setComponents(c+a,f+u,p+_,C+v).normalize(),r[2].setComponents(c+o,f+h,p+y,C+b).normalize(),r[3].setComponents(c-o,f-h,p-y,C-b).normalize(),n)r[4].setComponents(l,d,g,S).normalize(),r[5].setComponents(c-l,f-d,p-g,C-S).normalize();else if(r[4].setComponents(c-l,f-d,p-g,C-S).normalize(),t===Dn)r[5].setComponents(c+l,f+d,p+g,C+S).normalize();else if(t===bs)r[5].setComponents(l,d,g,S).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),Zi.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),Zi.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(Zi)}intersectsSprite(e){Zi.center.set(0,0,0);let t=yd.distanceTo(e.center);return Zi.radius=.7071067811865476+t,Zi.applyMatrix4(e.matrixWorld),this.intersectsSphere(Zi)}intersectsSphere(e){let t=this.planes,n=e.center,r=-e.radius;for(let s=0;s<6;s++)if(t[s].distanceToPoint(n)<r)return!1;return!0}intersectsBox(e){let t=this.planes;for(let n=0;n<6;n++){let r=t[n];if(ga.x=r.normal.x>0?e.max.x:e.min.x,ga.y=r.normal.y>0?e.max.y:e.min.y,ga.z=r.normal.z>0?e.max.z:e.min.z,r.distanceToPoint(ga)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let n=0;n<6;n++)if(t[n].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},Qc=new Tt,za=class i{constructor(){this.coordinateSystem=Dn,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,n=this._frustums;for(let r=0;r<t.length;r++){let s=t[r];Qc.multiplyMatrices(s.projectionMatrix,s.matrixWorldInverse),n[r]===void 0&&(n[r]=new Ci),n[r].setFromProjectionMatrix(Qc,s.coordinateSystem,s.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,n=e._frustums;for(let r=0;r<e._count;r++)t[r]===void 0&&(t[r]=new Ci),t[r].copy(n[r]);return this._count=e._count,this}clone(){return new i().copy(this)}},ur=class extends en{constructor(e=[],t=vi,n,r,s,a,o,l,c,u){super(e,t,n,r,s,a,o,l,c,u),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}},Mn=class extends en{constructor(e,t,n,r,s,a,o,l,c){super(e,t,n,r,s,a,o,l,c),this.isCanvasTexture=!0,this.needsUpdate=!0}},_i=class extends en{constructor(e,t,n=Wn,r,s,a,o=kt,l=kt,c,u=ei,h=1){if(u!==ei&&u!==ai)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let d={width:e,height:t,depth:h};super(d,r,s,a,o,l,u,n,c),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new Ts(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},dr=class extends _i{constructor(e,t=Wn,n=vi,r,s,a=kt,o=kt,l,c=ei){let u={width:e,height:e,depth:1},h=[u,u,u,u,u,u];super(e,e,t,n,r,s,a,o,l,c),this.image=h,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},fr=class extends en{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},Ii=class i extends cn{constructor(e=1,t=1,n=1,r=1,s=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:n,widthSegments:r,heightSegments:s,depthSegments:a};let o=this;r=Math.floor(r),s=Math.floor(s),a=Math.floor(a);let l=[],c=[],u=[],h=[],d=0,f=0;_("z","y","x",-1,-1,n,t,e,a,s,0),_("z","y","x",1,-1,n,t,-e,a,s,1),_("x","z","y",1,1,e,n,t,r,a,2),_("x","z","y",1,-1,e,n,-t,r,a,3),_("x","y","z",1,-1,e,t,n,r,s,4),_("x","y","z",-1,-1,e,t,-n,r,s,5),this.setIndex(l),this.setAttribute("position",new St(c,3)),this.setAttribute("normal",new St(u,3)),this.setAttribute("uv",new St(h,2));function _(y,g,p,v,b,S,C,M,m,E,w){let R=S/m,D=C/E,k=S/2,N=C/2,H=M/2,L=m+1,K=E+1,O=0,X=0,J=new z;for(let pe=0;pe<K;pe++){let he=pe*D-N;for(let Ie=0;Ie<L;Ie++){let Le=Ie*R-k;J[y]=Le*v,J[g]=he*b,J[p]=H,c.push(J.x,J.y,J.z),J[y]=0,J[g]=0,J[p]=M>0?1:-1,u.push(J.x,J.y,J.z),h.push(Ie/m),h.push(1-pe/E),O+=1}}for(let pe=0;pe<E;pe++)for(let he=0;he<m;he++){let Ie=d+he+L*pe,Le=d+he+L*(pe+1),$=d+(he+1)+L*(pe+1),xe=d+(he+1)+L*pe;l.push(Ie,Le,xe),l.push(Le,$,xe),X+=6}o.addGroup(f,X,w),f+=X,d+=O}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}},$i=class i extends cn{constructor(e=1,t=32,n=0,r=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:e,segments:t,thetaStart:n,thetaLength:r},t=Math.max(3,t);let s=[],a=[],o=[],l=[],c=new z,u=new Oe;a.push(0,0,0),o.push(0,0,1),l.push(.5,.5);for(let h=0,d=3;h<=t;h++,d+=3){let f=n+h/t*r;c.x=e*Math.cos(f),c.y=e*Math.sin(f),a.push(c.x,c.y,c.z),o.push(0,0,1),u.x=(a[d]/e+1)/2,u.y=(a[d+1]/e+1)/2,l.push(u.x,u.y)}for(let h=1;h<=t;h++)s.push(h,h+1,0);this.setIndex(s),this.setAttribute("position",new St(a,3)),this.setAttribute("normal",new St(o,3)),this.setAttribute("uv",new St(l,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.segments,e.thetaStart,e.thetaLength)}},Ht=class i extends cn{constructor(e=1,t=1,n=1,r=32,s=1,a=!1,o=0,l=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:e,radiusBottom:t,height:n,radialSegments:r,heightSegments:s,openEnded:a,thetaStart:o,thetaLength:l};let c=this;r=Math.floor(r),s=Math.floor(s);let u=[],h=[],d=[],f=[],_=0,y=[],g=n/2,p=0;v(),a===!1&&(e>0&&b(!0),t>0&&b(!1)),this.setIndex(u),this.setAttribute("position",new St(h,3)),this.setAttribute("normal",new St(d,3)),this.setAttribute("uv",new St(f,2));function v(){let S=new z,C=new z,M=0,m=(t-e)/n;for(let E=0;E<=s;E++){let w=[],R=E/s,D=R*(t-e)+e;for(let k=0;k<=r;k++){let N=k/r,H=N*l+o,L=Math.sin(H),K=Math.cos(H);C.x=D*L,C.y=-R*n+g,C.z=D*K,h.push(C.x,C.y,C.z),S.set(L,m,K).normalize(),d.push(S.x,S.y,S.z),f.push(N,1-R),w.push(_++)}y.push(w)}for(let E=0;E<r;E++)for(let w=0;w<s;w++){let R=y[w][E],D=y[w+1][E],k=y[w+1][E+1],N=y[w][E+1];(e>0||w!==0)&&(u.push(R,D,N),M+=3),(t>0||w!==s-1)&&(u.push(D,k,N),M+=3)}c.addGroup(p,M,0),p+=M}function b(S){let C=_,M=new Oe,m=new z,E=0,w=S===!0?e:t,R=S===!0?1:-1;for(let k=1;k<=r;k++)h.push(0,g*R,0),d.push(0,R,0),f.push(.5,.5),_++;let D=_;for(let k=0;k<=r;k++){let H=k/r*l+o,L=Math.cos(H),K=Math.sin(H);m.x=w*K,m.y=g*R,m.z=w*L,h.push(m.x,m.y,m.z),d.push(0,R,0),M.x=L*.5+.5,M.y=K*.5*R+.5,f.push(M.x,M.y),_++}for(let k=0;k<r;k++){let N=C+k,H=D+k;S===!0?u.push(H,H+1,N):u.push(H+1,H,N),E+=3}c.addGroup(p,E,S===!0?1:2),p+=E}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radiusTop,e.radiusBottom,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}},As=class i extends Ht{constructor(e=1,t=1,n=32,r=1,s=!1,a=0,o=Math.PI*2){super(0,e,t,n,r,s,a,o),this.type="ConeGeometry",this.parameters={radius:e,height:t,radialSegments:n,heightSegments:r,openEnded:s,thetaStart:a,thetaLength:o}}static fromJSON(e){return new i(e.radius,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}},ka=class i extends cn{constructor(e=[],t=[],n=1,r=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:e,indices:t,radius:n,detail:r};let s=[],a=[];o(r),c(n),u(),this.setAttribute("position",new St(s,3)),this.setAttribute("normal",new St(s.slice(),3)),this.setAttribute("uv",new St(a,2)),r===0?this.computeVertexNormals():this.normalizeNormals();function o(v){let b=new z,S=new z,C=new z;for(let M=0;M<t.length;M+=3)f(t[M+0],b),f(t[M+1],S),f(t[M+2],C),l(b,S,C,v)}function l(v,b,S,C){let M=C+1,m=[];for(let E=0;E<=M;E++){m[E]=[];let w=v.clone().lerp(S,E/M),R=b.clone().lerp(S,E/M),D=M-E;for(let k=0;k<=D;k++)k===0&&E===M?m[E][k]=w:m[E][k]=w.clone().lerp(R,k/D)}for(let E=0;E<M;E++)for(let w=0;w<2*(M-E)-1;w++){let R=Math.floor(w/2);w%2===0?(d(m[E][R+1]),d(m[E+1][R]),d(m[E][R])):(d(m[E][R+1]),d(m[E+1][R+1]),d(m[E+1][R]))}}function c(v){let b=new z;for(let S=0;S<s.length;S+=3)b.x=s[S+0],b.y=s[S+1],b.z=s[S+2],b.normalize().multiplyScalar(v),s[S+0]=b.x,s[S+1]=b.y,s[S+2]=b.z}function u(){let v=new z;for(let b=0;b<s.length;b+=3){v.x=s[b+0],v.y=s[b+1],v.z=s[b+2];let S=g(v)/2/Math.PI+.5,C=p(v)/Math.PI+.5;a.push(S,1-C)}_(),h()}function h(){for(let v=0;v<a.length;v+=6){let b=a[v+0],S=a[v+2],C=a[v+4],M=Math.max(b,S,C),m=Math.min(b,S,C);M>.9&&m<.1&&(b<.2&&(a[v+0]+=1),S<.2&&(a[v+2]+=1),C<.2&&(a[v+4]+=1))}}function d(v){s.push(v.x,v.y,v.z)}function f(v,b){let S=v*3;b.x=e[S+0],b.y=e[S+1],b.z=e[S+2]}function _(){let v=new z,b=new z,S=new z,C=new z,M=new Oe,m=new Oe,E=new Oe;for(let w=0,R=0;w<s.length;w+=9,R+=6){v.set(s[w+0],s[w+1],s[w+2]),b.set(s[w+3],s[w+4],s[w+5]),S.set(s[w+6],s[w+7],s[w+8]),M.set(a[R+0],a[R+1]),m.set(a[R+2],a[R+3]),E.set(a[R+4],a[R+5]),C.copy(v).add(b).add(S).divideScalar(3);let D=g(C);y(M,R+0,v,D),y(m,R+2,b,D),y(E,R+4,S,D)}}function y(v,b,S,C){C<0&&v.x===1&&(a[b]=v.x-1),S.x===0&&S.z===0&&(a[b]=C/2/Math.PI+.5)}function g(v){return Math.atan2(v.z,-v.x)}function p(v){return Math.atan2(-v.y,Math.sqrt(v.x*v.x+v.z*v.z))}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.vertices,e.indices,e.radius,e.detail)}},Cn=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){ot("Curve: .getPoint() not implemented.")}getPointAt(e,t){let n=this.getUtoTmapping(e);return this.getPoint(n,t)}getPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return t}getSpacedPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPointAt(n/e));return t}getLength(){let e=this.getLengths();return e[e.length-1]}getLengths(e=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===e+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let t=[],n,r=this.getPoint(0),s=0;t.push(0);for(let a=1;a<=e;a++)n=this.getPoint(a/e),s+=n.distanceTo(r),t.push(s),r=n;return this.cacheArcLengths=t,t}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(e,t=null){let n=this.getLengths(),r=0,s=n.length,a;t?a=t:a=e*n[s-1];let o=0,l=s-1,c;for(;o<=l;)if(r=Math.floor(o+(l-o)/2),c=n[r]-a,c<0)o=r+1;else if(c>0)l=r-1;else{l=r;break}if(r=l,n[r]===a)return r/(s-1);let u=n[r],d=n[r+1]-u,f=(a-u)/d;return(r+f)/(s-1)}getTangent(e,t){let r=e-1e-4,s=e+1e-4;r<0&&(r=0),s>1&&(s=1);let a=this.getPoint(r),o=this.getPoint(s),l=t||(a.isVector2?new Oe:new z);return l.copy(o).sub(a).normalize(),l}getTangentAt(e,t){let n=this.getUtoTmapping(e);return this.getTangent(n,t)}computeFrenetFrames(e,t=!1){let n=new z,r=[],s=[],a=[],o=new z,l=new Tt;for(let f=0;f<=e;f++){let _=f/e;r[f]=this.getTangentAt(_,new z)}s[0]=new z,a[0]=new z;let c=Number.MAX_VALUE,u=Math.abs(r[0].x),h=Math.abs(r[0].y),d=Math.abs(r[0].z);u<=c&&(c=u,n.set(1,0,0)),h<=c&&(c=h,n.set(0,1,0)),d<=c&&n.set(0,0,1),o.crossVectors(r[0],n).normalize(),s[0].crossVectors(r[0],o),a[0].crossVectors(r[0],s[0]);for(let f=1;f<=e;f++){if(s[f]=s[f-1].clone(),a[f]=a[f-1].clone(),o.crossVectors(r[f-1],r[f]),o.length()>Number.EPSILON){o.normalize();let _=Math.acos(gt(r[f-1].dot(r[f]),-1,1));s[f].applyMatrix4(l.makeRotationAxis(o,_))}a[f].crossVectors(r[f],s[f])}if(t===!0){let f=Math.acos(gt(s[0].dot(s[e]),-1,1));f/=e,r[0].dot(o.crossVectors(s[0],s[e]))>0&&(f=-f);for(let _=1;_<=e;_++)s[_].applyMatrix4(l.makeRotationAxis(r[_],f*_)),a[_].crossVectors(r[_],s[_])}return{tangents:r,normals:s,binormals:a}}clone(){return new this.constructor().copy(this)}copy(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}toJSON(){let e={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return e.arcLengthDivisions=this.arcLengthDivisions,e.type=this.type,e}fromJSON(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}},Rs=class extends Cn{constructor(e=0,t=0,n=1,r=1,s=0,a=Math.PI*2,o=!1,l=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=e,this.aY=t,this.xRadius=n,this.yRadius=r,this.aStartAngle=s,this.aEndAngle=a,this.aClockwise=o,this.aRotation=l}getPoint(e,t=new Oe){let n=t,r=Math.PI*2,s=this.aEndAngle-this.aStartAngle,a=Math.abs(s)<Number.EPSILON;for(;s<0;)s+=r;for(;s>r;)s-=r;s<Number.EPSILON&&(a?s=0:s=r),this.aClockwise===!0&&!a&&(s===r?s=-r:s=s-r);let o=this.aStartAngle+e*s,l=this.aX+this.xRadius*Math.cos(o),c=this.aY+this.yRadius*Math.sin(o);if(this.aRotation!==0){let u=Math.cos(this.aRotation),h=Math.sin(this.aRotation),d=l-this.aX,f=c-this.aY;l=d*u-f*h+this.aX,c=d*h+f*u+this.aY}return n.set(l,c)}copy(e){return super.copy(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}toJSON(){let e=super.toJSON();return e.aX=this.aX,e.aY=this.aY,e.xRadius=this.xRadius,e.yRadius=this.yRadius,e.aStartAngle=this.aStartAngle,e.aEndAngle=this.aEndAngle,e.aClockwise=this.aClockwise,e.aRotation=this.aRotation,e}fromJSON(e){return super.fromJSON(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}},Ga=class extends Rs{constructor(e,t,n,r,s,a){super(e,t,n,n,r,s,a),this.isArcCurve=!0,this.type="ArcCurve"}};eh=new z,th=new z,Al=new pc,Rl=new pc,Cl=new pc,Pi=class extends Cn{constructor(e=[],t=!1,n="centripetal",r=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=e,this.closed=t,this.curveType=n,this.tension=r}getPoint(e,t=new z){let n=t,r=this.points,s=r.length,a=(s-(this.closed?0:1))*e,o=Math.floor(a),l=a-o;this.closed?o+=o>0?0:(Math.floor(Math.abs(o)/s)+1)*s:l===0&&o===s-1&&(o=s-2,l=1);let c,u;this.closed||o>0?c=r[(o-1)%s]:(th.subVectors(r[0],r[1]).add(r[0]),c=th);let h=r[o%s],d=r[(o+1)%s];if(this.closed||o+2<s?u=r[(o+2)%s]:(eh.subVectors(r[s-1],r[s-2]).add(r[s-1]),u=eh),this.curveType==="centripetal"||this.curveType==="chordal"){let f=this.curveType==="chordal"?.5:.25,_=Math.pow(c.distanceToSquared(h),f),y=Math.pow(h.distanceToSquared(d),f),g=Math.pow(d.distanceToSquared(u),f);y<1e-4&&(y=1),_<1e-4&&(_=y),g<1e-4&&(g=y),Al.initNonuniformCatmullRom(c.x,h.x,d.x,u.x,_,y,g),Rl.initNonuniformCatmullRom(c.y,h.y,d.y,u.y,_,y,g),Cl.initNonuniformCatmullRom(c.z,h.z,d.z,u.z,_,y,g)}else this.curveType==="catmullrom"&&(Al.initCatmullRom(c.x,h.x,d.x,u.x,this.tension),Rl.initCatmullRom(c.y,h.y,d.y,u.y,this.tension),Cl.initCatmullRom(c.z,h.z,d.z,u.z,this.tension));return n.set(Al.calc(l),Rl.calc(l),Cl.calc(l)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let r=e.points[t];this.points.push(r.clone())}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let r=this.points[t];e.points.push(r.toArray())}return e.closed=this.closed,e.curveType=this.curveType,e.tension=this.tension,e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let r=e.points[t];this.points.push(new z().fromArray(r))}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}};pr=class extends Cn{constructor(e=new Oe,t=new Oe,n=new Oe,r=new Oe){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=e,this.v1=t,this.v2=n,this.v3=r}getPoint(e,t=new Oe){let n=t,r=this.v0,s=this.v1,a=this.v2,o=this.v3;return n.set(js(e,r.x,s.x,a.x,o.x),js(e,r.y,s.y,a.y,o.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},Ha=class extends Cn{constructor(e=new z,t=new z,n=new z,r=new z){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=e,this.v1=t,this.v2=n,this.v3=r}getPoint(e,t=new z){let n=t,r=this.v0,s=this.v1,a=this.v2,o=this.v3;return n.set(js(e,r.x,s.x,a.x,o.x),js(e,r.y,s.y,a.y,o.y),js(e,r.z,s.z,a.z,o.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},mr=class extends Cn{constructor(e=new Oe,t=new Oe){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=e,this.v2=t}getPoint(e,t=new Oe){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new Oe){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},Va=class extends Cn{constructor(e=new z,t=new z){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=e,this.v2=t}getPoint(e,t=new z){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new z){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},gr=class extends Cn{constructor(e=new Oe,t=new Oe,n=new Oe){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new Oe){let n=t,r=this.v0,s=this.v1,a=this.v2;return n.set($s(e,r.x,s.x,a.x),$s(e,r.y,s.y,a.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},_r=class extends Cn{constructor(e=new z,t=new z,n=new z){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new z){let n=t,r=this.v0,s=this.v1,a=this.v2;return n.set($s(e,r.x,s.x,a.x),$s(e,r.y,s.y,a.y),$s(e,r.z,s.z,a.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},xr=class extends Cn{constructor(e=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=e}getPoint(e,t=new Oe){let n=t,r=this.points,s=(r.length-1)*e,a=Math.floor(s),o=s-a,l=r[a===0?a:a-1],c=r[a],u=r[a>r.length-2?r.length-1:a+1],h=r[a>r.length-3?r.length-1:a+2];return n.set(nh(o,l.x,c.x,u.x,h.x),nh(o,l.y,c.y,u.y,h.y)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let r=e.points[t];this.points.push(r.clone())}return this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let r=this.points[t];e.points.push(r.toArray())}return e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let r=e.points[t];this.points.push(new Oe().fromArray(r))}return this}},Wa=Object.freeze({__proto__:null,ArcCurve:Ga,CatmullRomCurve3:Pi,CubicBezierCurve:pr,CubicBezierCurve3:Ha,EllipseCurve:Rs,LineCurve:mr,LineCurve3:Va,QuadraticBezierCurve:gr,QuadraticBezierCurve3:_r,SplineCurve:xr}),Xa=class extends Cn{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1,this.cacheLengths=null}add(e){this.curves.push(e)}closePath(){let e=this.curves[0].getPoint(0),t=this.curves[this.curves.length-1].getPoint(1);if(!e.equals(t)){let n=e.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new Wa[n](t,e))}return this}getPoint(e,t){let n=e*this.getLength(),r=this.getCurveLengths(),s=0;for(;s<r.length;){if(r[s]>=n){let a=r[s]-n,o=this.curves[s],l=o.getLength(),c=l===0?0:1-a/l;return o.getPointAt(c,t)}s++}return null}getLength(){let e=this.getCurveLengths();return e[e.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let e=[],t=0;for(let n=0,r=this.curves.length;n<r;n++)t+=this.curves[n].getLength(),e.push(t);return this.cacheLengths=e,e}getSpacedPoints(e=40){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return this.autoClose&&t.push(t[0]),t}getPoints(e=12){let t=[],n;for(let r=0,s=this.curves;r<s.length;r++){let a=s[r],o=a.isEllipseCurve?e*2:a.isLineCurve||a.isLineCurve3?1:a.isSplineCurve?e*a.points.length:e,l=a.getPoints(o);for(let c=0;c<l.length;c++){let u=l[c];n&&n.equals(u)||(t.push(u),n=u)}}return this.autoClose&&t.length>1&&!t[t.length-1].equals(t[0])&&t.push(t[0]),t}copy(e){super.copy(e),this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let r=e.curves[t];this.curves.push(r.clone())}return this.autoClose=e.autoClose,this.cacheLengths=null,this}toJSON(){let e=super.toJSON();e.autoClose=this.autoClose,e.curves=[];for(let t=0,n=this.curves.length;t<n;t++){let r=this.curves[t];e.curves.push(r.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.autoClose=e.autoClose,this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let r=e.curves[t];this.curves.push(new Wa[r.type]().fromJSON(r))}return this.cacheLengths=null,this}},vr=class extends Xa{constructor(e){super(),this.type="Path",this.currentPoint=new Oe,e&&this.setFromPoints(e)}setFromPoints(e){this.moveTo(e[0].x,e[0].y);for(let t=1,n=e.length;t<n;t++)this.lineTo(e[t].x,e[t].y);return this}moveTo(e,t){return this.currentPoint.set(e,t),this}lineTo(e,t){let n=new mr(this.currentPoint.clone(),new Oe(e,t));return this.curves.push(n),this.currentPoint.set(e,t),this}quadraticCurveTo(e,t,n,r){let s=new gr(this.currentPoint.clone(),new Oe(e,t),new Oe(n,r));return this.curves.push(s),this.currentPoint.set(n,r),this}bezierCurveTo(e,t,n,r,s,a){let o=new pr(this.currentPoint.clone(),new Oe(e,t),new Oe(n,r),new Oe(s,a));return this.curves.push(o),this.currentPoint.set(s,a),this}splineThru(e){let t=[this.currentPoint.clone()].concat(e),n=new xr(t);return this.curves.push(n),this.currentPoint.copy(e[e.length-1]),this}arc(e,t,n,r,s,a){let o=this.currentPoint.x,l=this.currentPoint.y;return this.absarc(e+o,t+l,n,r,s,a),this}absarc(e,t,n,r,s,a){return this.absellipse(e,t,n,n,r,s,a),this}ellipse(e,t,n,r,s,a,o,l){let c=this.currentPoint.x,u=this.currentPoint.y;return this.absellipse(e+c,t+u,n,r,s,a,o,l),this}absellipse(e,t,n,r,s,a,o,l){let c=new Rs(e,t,n,r,s,a,o,l);if(this.curves.length>0){let h=c.getPoint(0);h.equals(this.currentPoint)||this.lineTo(h.x,h.y)}this.curves.push(c);let u=c.getPoint(1);return this.currentPoint.copy(u),this}copy(e){return super.copy(e),this.currentPoint.copy(e.currentPoint),this}toJSON(){let e=super.toJSON();return e.currentPoint=this.currentPoint.toArray(),e}fromJSON(e){return super.fromJSON(e),this.currentPoint.fromArray(e.currentPoint),this}},ii=class extends vr{constructor(e){super(e),this.uuid=Us(),this.type="Shape",this.holes=[]}getPointsHoles(e){let t=[];for(let n=0,r=this.holes.length;n<r;n++)t[n]=this.holes[n].getPoints(e);return t}extractPoints(e){return{shape:this.getPoints(e),holes:this.getPointsHoles(e)}}copy(e){super.copy(e),this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let r=e.holes[t];this.holes.push(r.clone())}return this}toJSON(){let e=super.toJSON();e.uuid=this.uuid,e.holes=[];for(let t=0,n=this.holes.length;t<n;t++){let r=this.holes[t];e.holes.push(r.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.uuid=e.uuid,this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let r=e.holes[t];this.holes.push(new vr().fromJSON(r))}return this}};Ol=class{static triangulate(e,t,n=2){return Rd(e,t,n)}},Ji=class i{static area(e){let t=e.length,n=0;for(let r=t-1,s=0;s<t;r=s++)n+=e[r].x*e[s].y-e[s].x*e[r].y;return n*.5}static isClockWise(e){return i.area(e)<0}static triangulateShape(e,t){let n=[],r=[],s=[];sh(e),rh(n,e);let a=e.length;t.forEach(sh);for(let l=0;l<t.length;l++)r.push(a),a+=t[l].length,rh(n,t[l]);let o=Ol.triangulate(n,r);for(let l=0;l<o.length;l+=3)s.push(o.slice(l,l+3));return s}};xi=class i extends cn{constructor(e=new ii([new Oe(.5,.5),new Oe(-.5,.5),new Oe(-.5,-.5),new Oe(.5,-.5)]),t={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:e,options:t},e=Array.isArray(e)?e:[e];let n=this,r=[],s=[];for(let o=0,l=e.length;o<l;o++){let c=e[o];a(c)}this.setAttribute("position",new St(r,3)),this.setAttribute("uv",new St(s,2)),this.computeVertexNormals();function a(o){let l=[],c=t.curveSegments!==void 0?t.curveSegments:12,u=t.steps!==void 0?t.steps:1,h=t.depth!==void 0?t.depth:1,d=t.bevelEnabled!==void 0?t.bevelEnabled:!0,f=t.bevelThickness!==void 0?t.bevelThickness:.2,_=t.bevelSize!==void 0?t.bevelSize:f-.1,y=t.bevelOffset!==void 0?t.bevelOffset:0,g=t.bevelSegments!==void 0?t.bevelSegments:3,p=t.extrudePath,v=t.UVGenerator!==void 0?t.UVGenerator:Xd,b,S=!1,C,M,m,E;if(p){b=p.getSpacedPoints(u),S=!0,d=!1;let ae=p.isCatmullRomCurve3?p.closed:!1;C=p.computeFrenetFrames(u,ae),M=new z,m=new z,E=new z}d||(g=0,f=0,_=0,y=0);let w=o.extractPoints(c),R=w.shape,D=w.holes;!Ji.isClockWise(R)&&(R=R.reverse());for(let ae=0,Ae=D.length;ae<Ae;ae++){let Re=D[ae];Ji.isClockWise(Re)&&(D[ae]=Re.reverse())}function N(ae){let Re=10000000000000001e-36,Ve=ae[0];for(let I=1;I<=ae.length;I++){let q=I%ae.length,Y=ae[q],Z=Y.x-Ve.x,V=Y.y-Ve.y,fe=Z*Z+V*V,P=Math.max(Math.abs(Y.x),Math.abs(Y.y),Math.abs(Ve.x),Math.abs(Ve.y)),de=Re*P*P;if(fe<=de){ae.splice(q,1),I--;continue}Ve=Y}}N(R),D.forEach(N);let H=D.length,L=R;for(let ae=0;ae<H;ae++){let Ae=D[ae];R=R.concat(Ae)}function K(ae,Ae,Re){return Ae||rt("ExtrudeGeometry: vec does not exist"),ae.clone().addScaledVector(Ae,Re)}let O=R.length;function X(ae,Ae,Re){let Ve,I,q,Y=ae.x-Ae.x,Z=ae.y-Ae.y,V=Re.x-ae.x,fe=Re.y-ae.y,P=Y*Y+Z*Z,de=Y*fe-Z*V;if(Math.abs(de)>Number.EPSILON){let ve=Math.sqrt(P),ye=Math.sqrt(V*V+fe*fe),ge=Ae.x-Z/ve,We=Ae.y+Y/ve,Me=Re.x-fe/ye,Ne=Re.y+V/ye,A=((Me-ge)*fe-(Ne-We)*V)/(Y*fe-Z*V);Ve=ge+Y*A-ae.x,I=We+Z*A-ae.y;let x=Ve*Ve+I*I;if(x<=2)return new Oe(Ve,I);q=Math.sqrt(x/2)}else{let ve=!1;Y>Number.EPSILON?V>Number.EPSILON&&(ve=!0):Y<-Number.EPSILON?V<-Number.EPSILON&&(ve=!0):Math.sign(Z)===Math.sign(fe)&&(ve=!0),ve?(Ve=-Z,I=Y,q=Math.sqrt(P)):(Ve=Y,I=Z,q=Math.sqrt(P/2))}return new Oe(Ve/q,I/q)}let J=[];for(let ae=0,Ae=L.length,Re=Ae-1,Ve=ae+1;ae<Ae;ae++,Re++,Ve++)Re===Ae&&(Re=0),Ve===Ae&&(Ve=0),J[ae]=X(L[ae],L[Re],L[Ve]);let pe=[],he,Ie=J.concat();for(let ae=0,Ae=H;ae<Ae;ae++){let Re=D[ae];he=[];for(let Ve=0,I=Re.length,q=I-1,Y=Ve+1;Ve<I;Ve++,q++,Y++)q===I&&(q=0),Y===I&&(Y=0),he[Ve]=X(Re[Ve],Re[q],Re[Y]);pe.push(he),Ie=Ie.concat(he)}let Le;if(g===0)Le=Ji.triangulateShape(L,D);else{let ae=[],Ae=[];for(let Re=0;Re<g;Re++){let Ve=Re/g,I=f*Math.cos(Ve*Math.PI/2),q=_*Math.sin(Ve*Math.PI/2)+y;for(let Y=0,Z=L.length;Y<Z;Y++){let V=K(L[Y],J[Y],q);Ze(V.x,V.y,-I),Ve===0&&ae.push(V)}for(let Y=0,Z=H;Y<Z;Y++){let V=D[Y];he=pe[Y];let fe=[];for(let P=0,de=V.length;P<de;P++){let ve=K(V[P],he[P],q);Ze(ve.x,ve.y,-I),Ve===0&&fe.push(ve)}Ve===0&&Ae.push(fe)}}Le=Ji.triangulateShape(ae,Ae)}let $=Le.length,xe=_+y;for(let ae=0;ae<O;ae++){let Ae=d?K(R[ae],Ie[ae],xe):R[ae];S?(m.copy(C.normals[0]).multiplyScalar(Ae.x),M.copy(C.binormals[0]).multiplyScalar(Ae.y),E.copy(b[0]).add(m).add(M),Ze(E.x,E.y,E.z)):Ze(Ae.x,Ae.y,0)}for(let ae=1;ae<=u;ae++)for(let Ae=0;Ae<O;Ae++){let Re=d?K(R[Ae],Ie[Ae],xe):R[Ae];S?(m.copy(C.normals[ae]).multiplyScalar(Re.x),M.copy(C.binormals[ae]).multiplyScalar(Re.y),E.copy(b[ae]).add(m).add(M),Ze(E.x,E.y,E.z)):Ze(Re.x,Re.y,h/u*ae)}for(let ae=g-1;ae>=0;ae--){let Ae=ae/g,Re=f*Math.cos(Ae*Math.PI/2),Ve=_*Math.sin(Ae*Math.PI/2)+y;for(let I=0,q=L.length;I<q;I++){let Y=K(L[I],J[I],Ve);Ze(Y.x,Y.y,h+Re)}for(let I=0,q=D.length;I<q;I++){let Y=D[I];he=pe[I];for(let Z=0,V=Y.length;Z<V;Z++){let fe=K(Y[Z],he[Z],Ve);S?Ze(fe.x,fe.y+b[u-1].y,b[u-1].x+Re):Ze(fe.x,fe.y,h+Re)}}}me(),ke();function me(){let ae=r.length/3;if(d){let Ae=0,Re=O*Ae;for(let Ve=0;Ve<$;Ve++){let I=Le[Ve];re(I[2]+Re,I[1]+Re,I[0]+Re)}Ae=u+g*2,Re=O*Ae;for(let Ve=0;Ve<$;Ve++){let I=Le[Ve];re(I[0]+Re,I[1]+Re,I[2]+Re)}}else{for(let Ae=0;Ae<$;Ae++){let Re=Le[Ae];re(Re[2],Re[1],Re[0])}for(let Ae=0;Ae<$;Ae++){let Re=Le[Ae];re(Re[0]+O*u,Re[1]+O*u,Re[2]+O*u)}}n.addGroup(ae,r.length/3-ae,0)}function ke(){let ae=r.length/3,Ae=0;W(L,Ae),Ae+=L.length;for(let Re=0,Ve=D.length;Re<Ve;Re++){let I=D[Re];W(I,Ae),Ae+=I.length}n.addGroup(ae,r.length/3-ae,1)}function W(ae,Ae){let Re=ae.length;for(;--Re>=0;){let Ve=Re,I=Re-1;I<0&&(I=ae.length-1);for(let q=0,Y=u+g*2;q<Y;q++){let Z=O*q,V=O*(q+1),fe=Ae+Ve+Z,P=Ae+I+Z,de=Ae+I+V,ve=Ae+Ve+V;Q(fe,P,de,ve)}}}function Ze(ae,Ae,Re){l.push(ae),l.push(Ae),l.push(Re)}function re(ae,Ae,Re){Pe(ae),Pe(Ae),Pe(Re);let Ve=r.length/3,I=v.generateTopUV(n,r,Ve-3,Ve-2,Ve-1);we(I[0]),we(I[1]),we(I[2])}function Q(ae,Ae,Re,Ve){Pe(ae),Pe(Ae),Pe(Ve),Pe(Ae),Pe(Re),Pe(Ve);let I=r.length/3,q=v.generateSideWallUV(n,r,I-6,I-3,I-2,I-1);we(q[0]),we(q[1]),we(q[3]),we(q[1]),we(q[2]),we(q[3])}function Pe(ae){r.push(l[ae*3+0]),r.push(l[ae*3+1]),r.push(l[ae*3+2])}function we(ae){s.push(ae.x),s.push(ae.y)}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes,n=this.parameters.options;return qd(t,n,e)}static fromJSON(e,t){let n=[];for(let s=0,a=e.shapes.length;s<a;s++){let o=t[e.shapes[s]];n.push(o)}let r=e.options.extrudePath;return r!==void 0&&(e.options.extrudePath=new Wa[r.type]().fromJSON(r)),new i(n,e.options)}},Xd={generateTopUV:function(i,e,t,n,r){let s=e[t*3],a=e[t*3+1],o=e[n*3],l=e[n*3+1],c=e[r*3],u=e[r*3+1];return[new Oe(s,a),new Oe(o,l),new Oe(c,u)]},generateSideWallUV:function(i,e,t,n,r,s){let a=e[t*3],o=e[t*3+1],l=e[t*3+2],c=e[n*3],u=e[n*3+1],h=e[n*3+2],d=e[r*3],f=e[r*3+1],_=e[r*3+2],y=e[s*3],g=e[s*3+1],p=e[s*3+2];return Math.abs(o-u)<Math.abs(a-c)?[new Oe(a,1-l),new Oe(c,1-h),new Oe(d,1-_),new Oe(y,1-p)]:[new Oe(o,1-l),new Oe(u,1-h),new Oe(f,1-_),new Oe(g,1-p)]}};br=class i extends ka{constructor(e=1,t=0){let n=(1+Math.sqrt(5))/2,r=[-1,n,0,1,n,0,-1,-n,0,1,-n,0,0,-1,n,0,1,n,0,-1,-n,0,1,-n,n,0,-1,n,0,1,-n,0,-1,-n,0,1],s=[0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1];super(r,s,e,t),this.type="IcosahedronGeometry",this.parameters={radius:e,detail:t}}static fromJSON(e){return new i(e.radius,e.detail)}},jt=class i extends cn{constructor(e=1,t=1,n=1,r=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:n,heightSegments:r};let s=e/2,a=t/2,o=Math.floor(n),l=Math.floor(r),c=o+1,u=l+1,h=e/o,d=t/l,f=[],_=[],y=[],g=[];for(let p=0;p<u;p++){let v=p*d-a;for(let b=0;b<c;b++){let S=b*h-s;_.push(S,-v,0),y.push(0,0,1),g.push(b/o),g.push(1-p/l)}}for(let p=0;p<l;p++)for(let v=0;v<o;v++){let b=v+c*p,S=v+c*(p+1),C=v+1+c*(p+1),M=v+1+c*p;f.push(b,S,M),f.push(S,C,M)}this.setIndex(f),this.setAttribute("position",new St(_,3)),this.setAttribute("normal",new St(y,3)),this.setAttribute("uv",new St(g,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.widthSegments,e.heightSegments)}},Er=class i extends cn{constructor(e=.5,t=1,n=32,r=1,s=0,a=Math.PI*2){super(),this.type="RingGeometry",this.parameters={innerRadius:e,outerRadius:t,thetaSegments:n,phiSegments:r,thetaStart:s,thetaLength:a},n=Math.max(3,n),r=Math.max(1,r);let o=[],l=[],c=[],u=[],h=e,d=(t-e)/r,f=new z,_=new Oe;for(let y=0;y<=r;y++){for(let g=0;g<=n;g++){let p=s+g/n*a;f.x=h*Math.cos(p),f.y=h*Math.sin(p),l.push(f.x,f.y,f.z),c.push(0,0,1),_.x=(f.x/t+1)/2,_.y=(f.y/t+1)/2,u.push(_.x,_.y)}h+=d}for(let y=0;y<r;y++){let g=y*(n+1);for(let p=0;p<n;p++){let v=p+g,b=v,S=v+n+1,C=v+n+2,M=v+1;o.push(b,S,M),o.push(S,C,M)}}this.setIndex(o),this.setAttribute("position",new St(l,3)),this.setAttribute("normal",new St(c,3)),this.setAttribute("uv",new St(u,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.innerRadius,e.outerRadius,e.thetaSegments,e.phiSegments,e.thetaStart,e.thetaLength)}},tn=class i extends cn{constructor(e=1,t=32,n=16,r=0,s=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:n,phiStart:r,phiLength:s,thetaStart:a,thetaLength:o},t=Math.max(3,Math.floor(t)),n=Math.max(2,Math.floor(n));let l=Math.min(a+o,Math.PI),c=0,u=[],h=new z,d=new z,f=[],_=[],y=[],g=[];for(let p=0;p<=n;p++){let v=[],b=p/n,S=a+b*o,C=e*Math.cos(S),M=Math.sqrt(e*e-C*C),m=0;p===0&&a===0?m=.5/t:p===n&&l===Math.PI&&(m=-.5/t);for(let E=0;E<=t;E++){let w=E/t,R=r+w*s;h.x=-M*Math.cos(R),h.y=C,h.z=M*Math.sin(R),_.push(h.x,h.y,h.z),d.copy(h).normalize(),y.push(d.x,d.y,d.z),g.push(w+m,1-b),v.push(c++)}u.push(v)}for(let p=0;p<n;p++)for(let v=0;v<t;v++){let b=u[p][v+1],S=u[p][v],C=u[p+1][v],M=u[p+1][v+1];(p!==0||a>0)&&f.push(b,S,M),(p!==n-1||l<Math.PI)&&f.push(S,C,M)}this.setIndex(f),this.setAttribute("position",new St(_,3)),this.setAttribute("normal",new St(y,3)),this.setAttribute("uv",new St(g,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}},Li=class i extends cn{constructor(e=1,t=.4,n=12,r=48,s=Math.PI*2,a=0,o=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:e,tube:t,radialSegments:n,tubularSegments:r,arc:s,thetaStart:a,thetaLength:o},n=Math.floor(n),r=Math.floor(r);let l=[],c=[],u=[],h=[],d=new z,f=new z,_=new z;for(let y=0;y<=n;y++){let g=a+y/n*o;for(let p=0;p<=r;p++){let v=p/r*s;f.x=(e+t*Math.cos(g))*Math.cos(v),f.y=(e+t*Math.cos(g))*Math.sin(v),f.z=t*Math.sin(g),c.push(f.x,f.y,f.z),d.x=e*Math.cos(v),d.y=e*Math.sin(v),_.subVectors(f,d).normalize(),u.push(_.x,_.y,_.z),h.push(p/r),h.push(y/n)}}for(let y=1;y<=n;y++)for(let g=1;g<=r;g++){let p=(r+1)*y+g-1,v=(r+1)*(y-1)+g-1,b=(r+1)*(y-1)+g,S=(r+1)*y+g;l.push(p,v,S),l.push(v,b,S)}this.setIndex(l),this.setAttribute("position",new St(c,3)),this.setAttribute("normal",new St(u,3)),this.setAttribute("uv",new St(h,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.tube,e.radialSegments,e.tubularSegments,e.arc,e.thetaStart,e.thetaLength)}},Qi=class i extends cn{constructor(e=new _r(new z(-1,-1,0),new z(-1,1,0),new z(1,1,0)),t=64,n=1,r=8,s=!1){super(),this.type="TubeGeometry",this.parameters={path:e,tubularSegments:t,radius:n,radialSegments:r,closed:s};let a=e.computeFrenetFrames(t,s);this.tangents=a.tangents,this.normals=a.normals,this.binormals=a.binormals;let o=new z,l=new z,c=new Oe,u=new z,h=[],d=[],f=[],_=[];y(),this.setIndex(_),this.setAttribute("position",new St(h,3)),this.setAttribute("normal",new St(d,3)),this.setAttribute("uv",new St(f,2));function y(){for(let b=0;b<t;b++)g(b);g(s===!1?t:0),v(),p()}function g(b){u=e.getPointAt(b/t,u);let S=a.normals[b],C=a.binormals[b];for(let M=0;M<=r;M++){let m=M/r*Math.PI*2,E=Math.sin(m),w=-Math.cos(m);l.x=w*S.x+E*C.x,l.y=w*S.y+E*C.y,l.z=w*S.z+E*C.z,l.normalize(),d.push(l.x,l.y,l.z),o.x=u.x+n*l.x,o.y=u.y+n*l.y,o.z=u.z+n*l.z,h.push(o.x,o.y,o.z)}}function p(){for(let b=1;b<=t;b++)for(let S=1;S<=r;S++){let C=(r+1)*(b-1)+(S-1),M=(r+1)*b+(S-1),m=(r+1)*b+S,E=(r+1)*(b-1)+S;_.push(C,M,E),_.push(M,m,E)}}function v(){for(let b=0;b<=t;b++)for(let S=0;S<=r;S++)c.x=b/t,c.y=S/r,f.push(c.x,c.y)}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this.tangents=e.tangents,this.normals=e.normals,this.binormals=e.binormals,this}toJSON(){let e=super.toJSON();return e.path=this.parameters.path.toJSON(),e}static fromJSON(e){return new i(new Wa[e.path.type]().fromJSON(e.path),e.tubularSegments,e.radius,e.radialSegments,e.closed)}};eu={clone:ss,merge:hn},Zd=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,Jd=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Sn=class extends mi{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=Zd,this.fragmentShader=Jd,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=ss(e.uniforms),this.uniformsGroups=Yd(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.linewidth=e.linewidth,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let r in this.uniforms){let a=this.uniforms[r].value;a&&a.isTexture?t.uniforms[r]={type:"t",value:a.toJSON(e).uuid}:a&&a.isColor?t.uniforms[r]={type:"c",value:a.getHex()}:a&&a.isVector2?t.uniforms[r]={type:"v2",value:a.toArray()}:a&&a.isVector3?t.uniforms[r]={type:"v3",value:a.toArray()}:a&&a.isVector4?t.uniforms[r]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?t.uniforms[r]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?t.uniforms[r]={type:"m4",value:a.toArray()}:t.uniforms[r]={value:a}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let n={};for(let r in this.extensions)this.extensions[r]===!0&&(n[r]=!0);return Object.keys(n).length>0&&(t.extensions=n),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let n in e.uniforms){let r=e.uniforms[n];switch(this.uniforms[n]={},r.type){case"t":this.uniforms[n].value=t[r.value]||null;break;case"c":this.uniforms[n].value=new it().setHex(r.value);break;case"v2":this.uniforms[n].value=new Oe().fromArray(r.value);break;case"v3":this.uniforms[n].value=new z().fromArray(r.value);break;case"v4":this.uniforms[n].value=new It().fromArray(r.value);break;case"m3":this.uniforms[n].value=new ht().fromArray(r.value);break;case"m4":this.uniforms[n].value=new Tt().fromArray(r.value);break;default:this.uniforms[n].value=r.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let n in e.extensions)this.extensions[n]=e.extensions[n];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},qa=class extends Sn{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},Mt=class extends mi{constructor(e){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new it(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new it(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=kr,this.normalScale=new Oe(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Rn,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}},es=class extends mi{constructor(e){super(),this.isMeshLambertMaterial=!0,this.type="MeshLambertMaterial",this.color=new it(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new it(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=kr,this.normalScale=new Oe(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new Rn,this.combine=lo,this.reflectivity=1,this.envMapIntensity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.envMapIntensity=e.envMapIntensity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}},Ya=class extends mi{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=Fh,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},Za=class extends mi{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};Ni=class{constructor(e,t,n,r){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=r!==void 0?r:new t.constructor(n),this.sampleValues=t,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,n=this._cachedIndex,r=t[n],s=t[n-1];n:{e:{let a;t:{i:if(!(e<r)){for(let o=n+2;;){if(r===void 0){if(e<s)break i;return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(s=r,r=t[++n],e<r)break e}a=t.length;break t}if(!(e>=s)){let o=t[1];e<o&&(n=2,s=o);for(let l=n-2;;){if(s===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===l)break;if(r=s,s=t[--n-1],e>=s)break e}a=n,n=0;break t}break n}for(;n<a;){let o=n+a>>>1;e<t[o]?a=o:n=o+1}if(r=t[n],s=t[n-1],s===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(r===void 0)return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,s,r)}return this.interpolate_(n,s,e,r)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,r=this.valueSize,s=e*r;for(let a=0;a!==r;++a)t[a]=n[s+a];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},Ja=class extends Ni{constructor(e,t,n,r){super(e,t,n,r),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Ll,endingEnd:Ll}}intervalChanged_(e,t,n){let r=this.parameterPositions,s=e-2,a=e+1,o=r[s],l=r[a];if(o===void 0)switch(this.getSettings_().endingStart){case Nl:s=e,o=2*t-n;break;case Dl:s=r.length-2,o=t+r[s]-r[s+1];break;default:s=e,o=n}if(l===void 0)switch(this.getSettings_().endingEnd){case Nl:a=e,l=2*n-t;break;case Dl:a=1,l=n+r[1]-r[0];break;default:a=e-1,l=t}let c=(n-t)*.5,u=this.valueSize;this._weightPrev=c/(t-o),this._weightNext=c/(l-n),this._offsetPrev=s*u,this._offsetNext=a*u}interpolate_(e,t,n,r){let s=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,u=this._offsetPrev,h=this._offsetNext,d=this._weightPrev,f=this._weightNext,_=(n-t)/(r-t),y=_*_,g=y*_,p=-d*g+2*d*y-d*_,v=(1+d)*g+(-1.5-2*d)*y+(-.5+d)*_+1,b=(-1-f)*g+(1.5+f)*y+.5*_,S=f*g-f*y;for(let C=0;C!==o;++C)s[C]=p*a[u+C]+v*a[c+C]+b*a[l+C]+S*a[h+C];return s}},Ka=class extends Ni{constructor(e,t,n,r){super(e,t,n,r)}interpolate_(e,t,n,r){let s=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,u=(n-t)/(r-t),h=1-u;for(let d=0;d!==o;++d)s[d]=a[c+d]*h+a[l+d]*u;return s}},$a=class extends Ni{constructor(e,t,n,r){super(e,t,n,r)}interpolate_(e){return this.copySampleValue_(e-1)}},ja=class extends Ni{interpolate_(e,t,n,r){let s=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=e*o,c=l-o,u=this.inTangents,h=this.outTangents;if(!u||!h){let _=(n-t)/(r-t),y=1-_;for(let g=0;g!==o;++g)s[g]=a[c+g]*y+a[l+g]*_;return s}let d=o*2,f=e-1;for(let _=0;_!==o;++_){let y=a[c+_],g=a[l+_],p=f*d+_*2,v=h[p],b=h[p+1],S=e*d+_*2,C=u[S],M=u[S+1],m=$d(n,t,v,C,r);s[_]=tu(m,y,b,M,g)}return s}};In=class{constructor(e,t,n,r){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=_s(t,this.TimeBufferType),this.values=_s(n,this.ValueBufferType),this.setInterpolation(r||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,n;if(t.toJSON!==this.toJSON)n=t.toJSON(e);else{n={name:e.name,times:_s(e.times,Array),values:_s(e.values,Array)};let r=e.getInterpolation();r!==e.DefaultInterpolation&&(n.interpolation=r),va(e.settings)&&(n.settings={inTangents:_s(e.settings.inTangents,Array),outTangents:_s(e.settings.outTangents,Array)})}return n.type=e.ValueTypeName,n}InterpolantFactoryMethodDiscrete(e){return new $a(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new Ka(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new Ja(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new ja(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case Qs:t=this.InterpolantFactoryMethodDiscrete;break;case Na:t=this.InterpolantFactoryMethodLinear;break;case ba:t=this.InterpolantFactoryMethodSmooth;break;case Pl:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return ot("KeyframeTrack:",n),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Qs;case this.InterpolantFactoryMethodLinear:return Na;case this.InterpolantFactoryMethodSmooth:return ba;case this.InterpolantFactoryMethodBezier:return Pl}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let n=0,r=t.length;n!==r;++n)t[n]+=e;va(this.settings)&&(oh(this.settings.inTangents,e),oh(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let n=0,r=t.length;n!==r;++n)t[n]*=e;va(this.settings)&&(lh(this.settings.inTangents,e),lh(this.settings.outTangents,e))}return this}trim(e,t){let n=this.times,r=n.length,s=0,a=r-1;for(;s!==r&&n[s]<e;)++s;for(;a!==-1&&n[a]>t;)--a;if(++a,s!==0||a!==r){s>=a&&(a=Math.max(a,1),s=a-1);let o=this.getValueSize();this.times=n.slice(s,a),this.values=this.values.slice(s*o,a*o)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(rt("KeyframeTrack: Invalid value size in track.",this),e=!1);let n=this.times,r=this.values,s=n.length;s===0&&(rt("KeyframeTrack: Track is empty.",this),e=!1);let a=null;for(let o=0;o!==s;o++){let l=n[o];if(typeof l=="number"&&isNaN(l)){rt("KeyframeTrack: Time is not a valid number.",this,o,l),e=!1;break}if(a!==null&&a>l){rt("KeyframeTrack: Out of order keys.",this,o,l,a),e=!1;break}a=l}if(r!==void 0&&$u(r))for(let o=0,l=r.length;o!==l;++o){let c=r[o];if(isNaN(c)){rt("KeyframeTrack: Value is not a valid number.",this,o,c),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),n=this.getValueSize(),r=this.getInterpolation()===ba,s=e.length-1,a=1;for(let o=1;o<s;++o){let l=!1,c=e[o],u=e[o+1];if(c!==u&&(o!==1||c!==e[0]))if(r)l=!0;else{let h=o*n,d=h-n,f=h+n;for(let _=0;_!==n;++_){let y=t[h+_];if(y!==t[d+_]||y!==t[f+_]){l=!0;break}}}if(l){if(o!==a){e[a]=e[o];let h=o*n,d=a*n;for(let f=0;f!==n;++f)t[d+f]=t[h+f]}++a}}if(s>0){e[a]=e[s];for(let o=s*n,l=a*n,c=0;c!==n;++c)t[l+c]=t[o+c];++a}return a!==e.length?(this.times=e.slice(0,a),this.values=t.slice(0,a*n)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),n=this.constructor,r=new n(this.name,e,t);return r.createInterpolant=this.createInterpolant,va(this.settings)&&(r.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),r}};In.prototype.ValueTypeName="";In.prototype.TimeBufferType=Float32Array;In.prototype.ValueBufferType=Float32Array;In.prototype.DefaultInterpolation=Na;Di=class extends In{constructor(e,t,n){super(e,t,n)}};Di.prototype.ValueTypeName="bool";Di.prototype.ValueBufferType=Array;Di.prototype.DefaultInterpolation=Qs;Di.prototype.InterpolantFactoryMethodLinear=void 0;Di.prototype.InterpolantFactoryMethodSmooth=void 0;Qa=class extends In{constructor(e,t,n,r){super(e,t,n,r)}};Qa.prototype.ValueTypeName="color";eo=class extends In{constructor(e,t,n,r){super(e,t,n,r)}};eo.prototype.ValueTypeName="number";to=class extends Ni{constructor(e,t,n,r){super(e,t,n,r)}interpolate_(e,t,n,r){let s=this.resultBuffer,a=this.sampleValues,o=this.valueSize,l=(n-t)/(r-t),c=e*o;for(let u=c+o;c!==u;c+=4)ln.slerpFlat(s,0,a,c-o,a,c,l);return s}},Tr=class extends In{constructor(e,t,n,r){super(e,t,n,r)}InterpolantFactoryMethodLinear(e){return new to(this.times,this.values,this.getValueSize(),e)}};Tr.prototype.ValueTypeName="quaternion";Tr.prototype.InterpolantFactoryMethodSmooth=void 0;Ui=class extends In{constructor(e,t,n){super(e,t,n)}};Ui.prototype.ValueTypeName="string";Ui.prototype.ValueBufferType=Array;Ui.prototype.DefaultInterpolation=Qs;Ui.prototype.InterpolantFactoryMethodLinear=void 0;Ui.prototype.InterpolantFactoryMethodSmooth=void 0;no=class extends In{constructor(e,t,n,r){super(e,t,n,r)}};no.prototype.ValueTypeName="vector";io=class{constructor(e,t,n){let r=this,s=!1,a=0,o=0,l,c=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=n,this._abortController=null,this.itemStart=function(u){o++,s===!1&&r.onStart!==void 0&&r.onStart(u,a,o),s=!0},this.itemEnd=function(u){a++,r.onProgress!==void 0&&r.onProgress(u,a,o),a===o&&(s=!1,r.onLoad!==void 0&&r.onLoad())},this.itemError=function(u){r.onError!==void 0&&r.onError(u)},this.resolveURL=function(u){return u=u.normalize("NFC"),l?l(u):u},this.setURLModifier=function(u){return l=u,this},this.addHandler=function(u,h){return c.push(u,h),this},this.removeHandler=function(u){let h=c.indexOf(u);return h!==-1&&c.splice(h,2),this},this.getHandler=function(u){for(let h=0,d=c.length;h<d;h+=2){let f=c[h],_=c[h+1];if(f.global&&(f.lastIndex=0),f.test(u))return _}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},nu=new io,so=class{constructor(e){this.manager=e!==void 0?e:nu,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let n=this;return new Promise(function(r,s){n.load(e,r,t,s)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};so.DEFAULT_MATERIAL_NAME="__DEFAULT";wr=class extends yn{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new it(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}},Ar=class extends wr{constructor(e,t,n){super(e,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(yn.DEFAULT_UP),this.updateMatrix(),this.groundColor=new it(t)}copy(e,t){return super.copy(e,t),this.groundColor.copy(e.groundColor),this}toJSON(e){let t=super.toJSON(e);return t.object.groundColor=this.groundColor.getHex(),t}},Il=new Tt,ch=new z,hh=new z,ro=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new Oe(512,512),this.mapType=bn,this.map=null,this.mapPass=null,this.matrix=new Tt,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Ci,this._frameExtents=new Oe(1,1),this._viewportCount=1,this._viewports=[new It(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;ch.setFromMatrixPosition(e.matrixWorld),t.position.copy(ch),hh.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(hh),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,n,r){Il.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),n.setFromProjectionMatrix(Il,e.coordinateSystem,e.reversedDepth);let s=this._frameExtents,a=r?r.z/s.x:1,o=r?r.w/s.y:1,l=r?r.x/s.x:0,c=r?r.y/s.y:0;e.coordinateSystem===bs||e.reversedDepth?t.set(.5*a,0,0,.5*a+l,0,.5*o,0,.5*o+c,0,0,1,0,0,0,0,1):t.set(.5*a,0,0,.5*a+l,0,.5*o,0,.5*o+c,0,0,.5,.5,0,0,0,1),t.multiply(Il)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this.filterNode=e.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.autoUpdate=this.autoUpdate,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},ya=new z,Ma=new ln,$n=new z,Rr=class extends yn{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new Tt,this.projectionMatrix=new Tt,this.projectionMatrixInverse=new Tt,this.coordinateSystem=Dn,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(ya,Ma,$n),$n.x===1&&$n.y===1&&$n.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(ya,Ma,$n.set(1,1,1)).invert()}updateWorldMatrix(e,t,n=!1){let r=super.updateWorldMatrix(e,t,n);return this.matrixWorld.decompose(ya,Ma,$n),$n.x===1&&$n.y===1&&$n.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(ya,Ma,$n.set(1,1,1)).invert(),r}clone(){return new this.constructor().copy(this)}},Ai=new z,uh=new Oe,dh=new Oe,fn=class extends Rr{constructor(e=50,t=1,n=.1,r=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=n,this.far=r,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=Da*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(sl*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return Da*2*Math.atan(Math.tan(sl*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,n){Ai.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(Ai.x,Ai.y).multiplyScalar(-e/Ai.z),Ai.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(Ai.x,Ai.y).multiplyScalar(-e/Ai.z)}getViewSize(e,t){return this.getViewBounds(e,uh,dh),t.subVectors(dh,uh)}setViewOffset(e,t,n,r,s,a){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=r,this.view.width=s,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(sl*.5*this.fov)/this.zoom,n=2*t,r=this.aspect*n,s=-.5*r,a=this.view;if(this.view!==null&&this.view.enabled){let l=a.fullWidth,c=a.fullHeight;s+=a.offsetX*r/l,t-=a.offsetY*n/c,r*=a.width/l,n*=a.height/c}let o=this.filmOffset;o!==0&&(s+=e*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(s,s+r,t,t-n,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}},Cr=class extends Rr{constructor(e=-1,t=1,n=1,r=-1,s=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=n,this.bottom=r,this.near=s,this.far=a,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,n,r,s,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=r,this.view.width=s,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,r=(this.top+this.bottom)/2,s=n-e,a=n+e,o=r+t,l=r-t;if(this.view!==null&&this.view.enabled){let c=(this.right-this.left)/this.view.fullWidth/this.zoom,u=(this.top-this.bottom)/this.view.fullHeight/this.zoom;s+=c*this.view.offsetX,a=s+c*this.view.width,o-=u*this.view.offsetY,l=o-u*this.view.height}this.projectionMatrix.makeOrthographic(s,a,o,l,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},Bl=class extends ro{constructor(){super(new Cr(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},Is=class extends wr{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(yn.DEFAULT_UP),this.updateMatrix(),this.target=new yn,this.shadow=new Bl}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}},xs=-90,vs=1,Ps=class extends yn{constructor(e,t,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let r=new fn(xs,vs,e,t);r.layers=this.layers,this.add(r);let s=new fn(xs,vs,e,t);s.layers=this.layers,this.add(s);let a=new fn(xs,vs,e,t);a.layers=this.layers,this.add(a);let o=new fn(xs,vs,e,t);o.layers=this.layers,this.add(o);let l=new fn(xs,vs,e,t);l.layers=this.layers,this.add(l);let c=new fn(xs,vs,e,t);c.layers=this.layers,this.add(c)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[n,r,s,a,o,l]=t;for(let c of t)this.remove(c);if(e===Dn)n.up.set(0,1,0),n.lookAt(1,0,0),r.up.set(0,1,0),r.lookAt(-1,0,0),s.up.set(0,0,-1),s.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),l.up.set(0,1,0),l.lookAt(0,0,-1);else if(e===bs)n.up.set(0,-1,0),n.lookAt(-1,0,0),r.up.set(0,-1,0),r.lookAt(1,0,0),s.up.set(0,0,1),s.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),l.up.set(0,-1,0),l.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let c of t)this.add(c),c.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:r}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[s,a,o,l,c,u]=this.children,h=e.getRenderTarget(),d=e.getActiveCubeFace(),f=e.getActiveMipmapLevel(),_=e.xr.enabled;e.xr.enabled=!1;let y=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let g=!1;e.isWebGLRenderer===!0?g=e.state.buffers.depth.getReversed():g=e.reversedDepthBuffer,e.setRenderTarget(n,0,r),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,s),e.setRenderTarget(n,1,r),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,a),e.setRenderTarget(n,2,r),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(n,3,r),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,l),e.setRenderTarget(n,4,r),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),n.texture.mipmapsAutoUpdate=y,e.setRenderTarget(n,5,r),g&&e.autoClear===!1&&e.clearDepth(),e.render(t,u),e.setRenderTarget(h,d,f),e.xr.enabled=_,n.texture.needsPMREMUpdate=!0}},ao=class extends fn{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}},gc="\\[\\]\\.:\\/",jd=new RegExp("["+gc+"]","g"),_c="[^"+gc+"]",Qd="[^"+gc.replace("\\.","")+"]",ef=/((?:WC+[\/:])*)/.source.replace("WC",_c),tf=/(WCOD+)?/.source.replace("WCOD",Qd),nf=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",_c),sf=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",_c),rf=new RegExp("^"+ef+tf+nf+sf+"$"),af=["material","materials","bones","map"],Sa=["__proto__","constructor","prototype"],zl=class{constructor(e,t,n){let r=n||Ft.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,r)}getValue(e,t){this.bind();let n=this._targetGroup.nCachedObjects_,r=this._bindings[n];r!==void 0&&r.getValue(e,t)}setValue(e,t){let n=this._bindings;for(let r=this._targetGroup.nCachedObjects_,s=n.length;r!==s;++r)n[r].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].unbind()}},Ft=class i{constructor(e,t,n){this.path=t,this.parsedPath=n||i.parseTrackName(t),this.node=i.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,n){return e&&e.isAnimationObjectGroup?new i.Composite(e,t,n):new i(e,t,n)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(jd,"")}static parseTrackName(e){let t=rf.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let n={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},r=n.nodeName&&n.nodeName.lastIndexOf(".");if(r!==void 0&&r!==-1){let s=n.nodeName.substring(r+1);af.indexOf(s)!==-1&&(n.nodeName=n.nodeName.substring(0,r),n.objectName=s)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return n}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let n=e.skeleton.getBoneByName(t);if(n!==void 0)return n}if(e.children){let n=function(s){for(let a=0;a<s.length;a++){let o=s[a];if(o.name===t||o.uuid===t)return o;let l=n(o.children);if(l)return l}return null},r=n(e.children);if(r)return r}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let n=this.resolvedProperty;for(let r=0,s=n.length;r!==s;++r)e[t++]=n[r]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let n=this.resolvedProperty;for(let r=0,s=n.length;r!==s;++r)n[r]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let n=this.resolvedProperty;for(let r=0,s=n.length;r!==s;++r)n[r]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let n=this.resolvedProperty;for(let r=0,s=n.length;r!==s;++r)n[r]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,n=t.objectName,r=t.propertyName,s=t.propertyIndex;if(e||(e=i.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){ot("PropertyBinding: No target node found for track: "+this.path+".");return}if(Sa.includes(n)||Sa.includes(t.objectIndex)||Sa.includes(r)||Sa.includes(s)){rt("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let c=t.objectIndex;switch(n){case"materials":if(!e.material){rt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){rt("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){rt("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let u=0;u<e.length;u++)if(e[u].name===c){c=u;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){rt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){rt("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[n]===void 0){rt("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[n]}if(c!==void 0){if(e[c]===void 0){rt("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[c]}}let a=e[r];if(a===void 0){let c=t.nodeName;rt("PropertyBinding: Trying to update property for track: "+c+"."+r+" but it wasn't found.",e);return}let o=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?o=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let l=this.BindingType.Direct;if(s!==void 0){if(r==="morphTargetInfluences"){if(!e.geometry){rt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){rt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[s]!==void 0&&(s=e.morphTargetDictionary[s])}if(a[s]===void 0){rt("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",e);return}l=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=s}else a.fromArray!==void 0&&a.toArray!==void 0?(l=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(l=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=r;this.getValue=this.GetterByBindingType[l],this.setValue=this.SetterByBindingTypeAndVersioning[l][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Ft.Composite=zl;Ft.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Ft.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Ft.prototype.GetterByBindingType=[Ft.prototype._getValue_direct,Ft.prototype._getValue_array,Ft.prototype._getValue_arrayElement,Ft.prototype._getValue_toArray];Ft.prototype.SetterByBindingTypeAndVersioning=[[Ft.prototype._setValue_direct,Ft.prototype._setValue_direct_setNeedsUpdate,Ft.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Ft.prototype._setValue_array,Ft.prototype._setValue_array_setNeedsUpdate,Ft.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Ft.prototype._setValue_arrayElement,Ft.prototype._setValue_arrayElement_setNeedsUpdate,Ft.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Ft.prototype._setValue_fromArray,Ft.prototype._setValue_fromArray_setNeedsUpdate,Ft.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];a_=new Float32Array(1),kl=class{static{this.prototype.isMatrix2=!0}constructor(e,t,n,r){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,n,r)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let n=0;n<4;n++)this.elements[n]=e[n+t];return this}set(e,t,n,r){let s=this.elements;return s[0]=e,s[2]=t,s[1]=n,s[3]=r,this}};typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?ot("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188")});function Eu(){let i=null,e=!1,t=null,n=null;function r(s,a){n=i.requestAnimationFrame(r),t(s,a)}return{start:function(){e!==!0&&t!==null&&i!==null&&(n=i.requestAnimationFrame(r),e=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(n),e=!1},setAnimationLoop:function(s){t=s},setContext:function(s){i=s}}}function cf(i){let e=new WeakMap;function t(l,c){let u=l.array,h=l.usage,d=u.byteLength,f=i.createBuffer();i.bindBuffer(c,f),i.bufferData(c,u,h),l.onUploadCallback();let _;if(u instanceof Float32Array)_=i.FLOAT;else if(typeof Float16Array<"u"&&u instanceof Float16Array)_=i.HALF_FLOAT;else if(u instanceof Uint16Array)_=i.UNSIGNED_SHORT;else if(u instanceof Int16Array)_=i.SHORT;else if(u instanceof Uint32Array)_=i.UNSIGNED_INT;else if(u instanceof Int32Array)_=i.INT;else if(u instanceof Int8Array)_=i.BYTE;else if(u instanceof Uint8Array)_=i.UNSIGNED_BYTE;else if(u instanceof Uint8ClampedArray)_=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+u);return{buffer:f,type:_,bytesPerElement:u.BYTES_PER_ELEMENT,version:l.version,size:d}}function n(l,c,u){let h=c.array,d=c.updateRanges;if(i.bindBuffer(u,l),d.length===0)i.bufferSubData(u,0,h);else{d.sort(r);let f=0;for(let _=1;_<d.length;_++){let y=d[f],g=d[_];g.start<=y.start+y.count+1?y.count=Math.max(y.count,g.start+g.count-y.start):(++f,d[f]=g)}d.length=f+1;for(let _=0,y=d.length;_<y;_++){let g=d[_];i.bufferSubData(u,g.start*h.BYTES_PER_ELEMENT,h,g.start,g.count)}c.clearUpdateRanges()}c.onUploadCallback()}function r(l,c){return l.start-c.start}function s(l){return l.isInterleavedBufferAttribute&&(l=l.data),e.get(l)}function a(l){l.isInterleavedBufferAttribute&&(l=l.data);let c=e.get(l);c&&(i.deleteBuffer(c.buffer),e.delete(l))}function o(l,c){if(l.isInterleavedBufferAttribute&&(l=l.data),l.isGLBufferAttribute){let h=e.get(l);(!h||h.version<l.version)&&e.set(l,{buffer:l.buffer,type:l.type,bytesPerElement:l.elementSize,version:l.version});return}let u=e.get(l);if(u===void 0)e.set(l,t(l,c));else if(u.version<l.version){if(u.size!==l.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(u.buffer,l,c),u.version=l.version}}return{get:s,remove:a,update:o}}function jo(i,e,t){return new Vr(i,{minFilter:yi,generateMipmaps:e,type:Xn,colorSpace:er,depthBuffer:t})}function Bs(i,e,t){return new Sn({name:i,uniforms:e,vertexShader:dt.cube_vert,fragmentShader:t,side:Qt,blending:ts,depthTest:!1,depthWrite:!1})}function iu(i){return Bs(i+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function su(i){return Bs(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}function Xm(){return Bs("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}function Ym(i,e,t,n,r,s){let a=new it(0),o=r===!0?0:1,l,c,u=null,h=0,d=null,f=new WeakMap,_=null;function y(C){let M=C.isScene===!0?C.background:null;if(M&&M.isTexture){let m=M.mapping;(m===vi||m===Oi||m===Lr||m===Nr)&&C.backgroundBlurriness>0&&M.isPMREMTexture===!1?M=g(C):M=e.get(M)}return M}function g(C){let M=C.background,m=f.get(C);m===void 0&&(m={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){m.texture.removeEventListener("dispose",m.onTextureDispose),m.texture=null,m.renderTarget.dispose(),m.renderTarget=null}},f.set(C,m));let E=C.backgroundBlurriness;if(m.texture!==M||m.version!==M.pmremVersion||m.blurriness!==E){let w=M.image;if(!(w&&(M.isCubeTexture===!0?w.length===6&&w.includes(void 0)===!1:w.height>0)))return null;_===null&&(_=new Sc(i)),m.renderTarget=_.fromTexture(M,E,m.renderTarget),m.texture!==M&&(m.texture!==null&&m.texture.removeEventListener("dispose",m.onTextureDispose),M.addEventListener("dispose",m.onTextureDispose),m.texture=M),m.version=M.pmremVersion,m.blurriness=E}return m.renderTarget.texture}function p(C){let M=!1,m=y(C);m===null?b(a,o):m&&m.isColor&&(b(m,1),M=!0);let E=i.xr.getEnvironmentBlendMode();E==="additive"?t.buffers.color.setClear(0,0,0,1,s):E==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,s),(i.autoClear||M)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function v(C,M){let m=y(M);m&&m.isCubeTexture?(c===void 0&&(c=new et(new Ii(1,1,1),new Sn({name:"BackgroundCubeMaterial",uniforms:ss(li.backgroundCube.uniforms),vertexShader:li.backgroundCube.vertexShader,fragmentShader:li.backgroundCube.fragmentShader,side:Qt,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),c.geometry.deleteAttribute("uv"),c.onBeforeRender=function(E,w,R){this.matrixWorld.copyPosition(R.matrixWorld)},Object.defineProperty(c.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(c)),c.material.uniforms.envMap.value=m,c.material.uniforms.backgroundBlurriness.value=M.backgroundBlurriness,c.material.uniforms.backgroundIntensity.value=M.backgroundIntensity,c.material.uniforms.backgroundRotation.value.setFromMatrix4(qm.makeRotationFromEuler(M.backgroundRotation)).transpose(),m.isRenderTargetTexture===!1&&c.material.uniforms.backgroundRotation.value.premultiply(Tu),c.material.toneMapped=yt.getTransfer(m.colorSpace)!==Rt,(u!==m||h!==m.version||d!==i.toneMapping)&&(c.material.needsUpdate=!0,u=m,h=m.version,d=i.toneMapping),c.layers.enableAll(),C.unshift(c,c.geometry,c.material,0,0,null)):m&&m.isTexture&&(l===void 0&&(l=new et(new jt(2,2),new Sn({name:"BackgroundMaterial",uniforms:ss(li.background.uniforms),vertexShader:li.background.vertexShader,fragmentShader:li.background.fragmentShader,side:Fi,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),Object.defineProperty(l.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(l)),l.material.uniforms.t2D.value=m,l.material.uniforms.backgroundIntensity.value=M.backgroundIntensity,l.material.toneMapped=yt.getTransfer(m.colorSpace)!==Rt,m.matrixAutoUpdate===!0&&m.updateMatrix(),l.material.uniforms.uvTransform.value.copy(m.matrix),(u!==m||h!==m.version||d!==i.toneMapping)&&(l.material.needsUpdate=!0,u=m,h=m.version,d=i.toneMapping),l.layers.enableAll(),C.unshift(l,l.geometry,l.material,0,0,null))}function b(C,M){C.getRGB(Jo,mc(i)),t.buffers.color.setClear(Jo.r,Jo.g,Jo.b,M,s)}function S(){c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),f=new WeakMap,_!==null&&(_.dispose(),_=null)}return{getClearColor:function(){return a},setClearColor:function(C,M=1){a.set(C),o=M,b(a,o)},getClearAlpha:function(){return o},setClearAlpha:function(C){o=C,b(a,o)},render:p,addToRenderList:v,dispose:S}}function Zm(i,e){let t=i.getParameter(i.MAX_VERTEX_ATTRIBS),n={},r=d(null),s=r,a=!1;function o(D,k,N,H,L){let K=!1,O=h(D,H,N,k);s!==O&&(s=O,c(s.object)),K=f(D,H,N,L),K&&_(D,H,N,L),L!==null&&e.update(L,i.ELEMENT_ARRAY_BUFFER),(K||a)&&(a=!1,S(D,k,N,H),L!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(L).buffer))}function l(){return i.createVertexArray()}function c(D){return i.bindVertexArray(D)}function u(D){return i.deleteVertexArray(D)}function h(D,k,N,H){let L=H.wireframe===!0,K=n[k.id];K===void 0&&(K={},n[k.id]=K);let O=D.isInstancedMesh===!0?D.id:0,X=K[O];X===void 0&&(X={},K[O]=X);let J=X[N.id];J===void 0&&(J={},X[N.id]=J);let pe=J[L];return pe===void 0&&(pe=d(l()),J[L]=pe),pe}function d(D){let k=[],N=[],H=[];for(let L=0;L<t;L++)k[L]=0,N[L]=0,H[L]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:k,enabledAttributes:N,attributeDivisors:H,object:D,attributes:{},index:null}}function f(D,k,N,H){let L=s.attributes,K=k.attributes,O=0,X=N.getAttributes();for(let J in X)if(X[J].location>=0){let he=L[J],Ie=K[J];if(Ie===void 0&&(J==="instanceMatrix"&&D.instanceMatrix&&(Ie=D.instanceMatrix),J==="instanceColor"&&D.instanceColor&&(Ie=D.instanceColor)),he===void 0||he.attribute!==Ie||Ie&&he.data!==Ie.data)return!0;O++}return s.attributesNum!==O||s.index!==H}function _(D,k,N,H){let L={},K=k.attributes,O=0,X=N.getAttributes();for(let J in X)if(X[J].location>=0){let he=K[J];he===void 0&&(J==="instanceMatrix"&&D.instanceMatrix&&(he=D.instanceMatrix),J==="instanceColor"&&D.instanceColor&&(he=D.instanceColor));let Ie={};Ie.attribute=he,he&&he.data&&(Ie.data=he.data),L[J]=Ie,O++}s.attributes=L,s.attributesNum=O,s.index=H}function y(){let D=s.newAttributes;for(let k=0,N=D.length;k<N;k++)D[k]=0}function g(D){p(D,0)}function p(D,k){let N=s.newAttributes,H=s.enabledAttributes,L=s.attributeDivisors;N[D]=1,H[D]===0&&(i.enableVertexAttribArray(D),H[D]=1),L[D]!==k&&(i.vertexAttribDivisor(D,k),L[D]=k)}function v(){let D=s.newAttributes,k=s.enabledAttributes;for(let N=0,H=k.length;N<H;N++)k[N]!==D[N]&&(i.disableVertexAttribArray(N),k[N]=0)}function b(D,k,N,H,L,K,O){O===!0?i.vertexAttribIPointer(D,k,N,L,K):i.vertexAttribPointer(D,k,N,H,L,K)}function S(D,k,N,H){y();let L=H.attributes,K=N.getAttributes(),O=k.defaultAttributeValues;for(let X in K){let J=K[X];if(J.location>=0){let pe=L[X];if(pe===void 0&&(X==="instanceMatrix"&&D.instanceMatrix&&(pe=D.instanceMatrix),X==="instanceColor"&&D.instanceColor&&(pe=D.instanceColor)),pe!==void 0){let he=pe.normalized,Ie=pe.itemSize,Le=e.get(pe);if(Le===void 0)continue;let $=Le.buffer,xe=Le.type,me=Le.bytesPerElement,ke=xe===i.INT||xe===i.UNSIGNED_INT||pe.gpuType===ho;if(pe.isInterleavedBufferAttribute){let W=pe.data,Ze=W.isInterleavedBuffer===!0?W.stride:W.itemSize,re=pe.offset;if(W.isInstancedInterleavedBuffer||W.isInstancedBufferAttribute){for(let Q=0;Q<J.locationSize;Q++)p(J.location+Q,W.meshPerAttribute);D.isInstancedMesh!==!0&&H._maxInstanceCount===void 0&&(H._maxInstanceCount=W.meshPerAttribute*W.count)}else for(let Q=0;Q<J.locationSize;Q++)g(J.location+Q);i.bindBuffer(i.ARRAY_BUFFER,$);for(let Q=0;Q<J.locationSize;Q++)b(J.location+Q,Ie/J.locationSize,xe,he,Ze*me,(re+Ie/J.locationSize*Q)*me,ke)}else{if(pe.isInstancedBufferAttribute){for(let W=0;W<J.locationSize;W++)p(J.location+W,pe.meshPerAttribute);D.isInstancedMesh!==!0&&H._maxInstanceCount===void 0&&(H._maxInstanceCount=pe.meshPerAttribute*pe.count)}else for(let W=0;W<J.locationSize;W++)g(J.location+W);i.bindBuffer(i.ARRAY_BUFFER,$);for(let W=0;W<J.locationSize;W++)b(J.location+W,Ie/J.locationSize,xe,he,Ie*me,Ie/J.locationSize*W*me,ke)}}else if(O!==void 0){let he=O[X];if(he!==void 0)switch(he.length){case 2:i.vertexAttrib2fv(J.location,he);break;case 3:i.vertexAttrib3fv(J.location,he);break;case 4:i.vertexAttrib4fv(J.location,he);break;default:i.vertexAttrib1fv(J.location,he)}}}}v()}function C(){w();for(let D in n){let k=n[D];for(let N in k){let H=k[N];for(let L in H){let K=H[L];for(let O in K)u(K[O].object),delete K[O];delete H[L]}}delete n[D]}}function M(D){if(n[D.id]===void 0)return;let k=n[D.id];for(let N in k){let H=k[N];for(let L in H){let K=H[L];for(let O in K)u(K[O].object),delete K[O];delete H[L]}}delete n[D.id]}function m(D){for(let k in n){let N=n[k];for(let H in N){let L=N[H];if(L[D.id]===void 0)continue;let K=L[D.id];for(let O in K)u(K[O].object),delete K[O];delete L[D.id]}}}function E(D){for(let k in n){let N=n[k],H=D.isInstancedMesh===!0?D.id:0,L=N[H];if(L!==void 0){for(let K in L){let O=L[K];for(let X in O)u(O[X].object),delete O[X];delete L[K]}delete N[H],Object.keys(N).length===0&&delete n[k]}}}function w(){R(),a=!0,s!==r&&(s=r,c(s.object))}function R(){r.geometry=null,r.program=null,r.wireframe=!1}return{setup:o,reset:w,resetDefaultState:R,dispose:C,releaseStatesOfGeometry:M,releaseStatesOfObject:E,releaseStatesOfProgram:m,initAttributes:y,enableAttribute:g,disableUnusedAttributes:v}}function Jm(i,e,t){let n;function r(l){n=l}function s(l,c){i.drawArrays(n,l,c),t.update(c,n,1)}function a(l,c,u){u!==0&&(i.drawArraysInstanced(n,l,c,u),t.update(c,n,u))}function o(l,c,u){if(u===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,l,0,c,0,u);let d=0;for(let f=0;f<u;f++)d+=c[f];t.update(d,n,1)}this.setMode=r,this.render=s,this.renderInstances=a,this.renderMultiDraw=o}function Km(i,e,t,n){let r;function s(){if(r!==void 0)return r;if(e.has("EXT_texture_filter_anisotropic")===!0){let m=e.get("EXT_texture_filter_anisotropic");r=i.getParameter(m.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else r=0;return r}function a(m){return!(m!==qn&&n.convert(m)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(m){let E=m===Xn&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(m!==bn&&m!==Pn&&!E&&n.convert(m)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function l(m){if(m==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";m="mediump"}return m==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let c=t.precision!==void 0?t.precision:"highp",u=l(c);u!==c&&(ot("WebGLRenderer:",c,"not supported, using",u,"instead."),c=u);let h=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),d=t.logarithmicDepthBuffer===!0&&h===!1;t.reversedDepthBuffer===!0&&h===!1&&ot("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&h===!0&&ot("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let f=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),_=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),y=i.getParameter(i.MAX_TEXTURE_SIZE),g=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),p=i.getParameter(i.MAX_VERTEX_ATTRIBS),v=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),b=i.getParameter(i.MAX_VARYING_VECTORS),S=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),C=i.getParameter(i.MAX_SAMPLES),M=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:s,getMaxPrecision:l,textureFormatReadable:a,textureTypeReadable:o,precision:c,logarithmicDepthBuffer:d,reversedDepthBuffer:h,maxTextures:f,maxVertexTextures:_,maxTextureSize:y,maxCubemapSize:g,maxAttributes:p,maxVertexUniforms:v,maxVaryings:b,maxFragmentUniforms:S,maxSamples:C,samples:M}}function $m(i){let e=this,t=null,n=0,r=!1,s=!1,a=new Vn,o=new ht,l={value:null,needsUpdate:!1};this.uniform=l,this.numPlanes=0,this.numIntersection=0,this.init=function(h,d){let f=h.length!==0||d||n!==0||r;return r=d,n=h.length,f},this.beginShadows=function(){s=!0,u(null)},this.endShadows=function(){s=!1},this.setGlobalState=function(h,d){t=u(h,d,0)},this.setState=function(h,d,f){let _=h.clippingPlanes,y=h.clipIntersection,g=h.clipShadows,p=i.get(h);if(!r||_===null||_.length===0||s&&!g)s?u(null):c();else{let v=s?0:n,b=v*4,S=p.clippingState||null;l.value=S,S=u(_,d,b,f);for(let C=0;C!==b;++C)S[C]=t[C];p.clippingState=S,this.numIntersection=y?this.numPlanes:0,this.numPlanes+=v}};function c(){l.value!==t&&(l.value=t,l.needsUpdate=n>0),e.numPlanes=n,e.numIntersection=0}function u(h,d,f,_){let y=h!==null?h.length:0,g=null;if(y!==0){if(g=l.value,_!==!0||g===null){let p=f+y*4,v=d.matrixWorldInverse;o.getNormalMatrix(v),(g===null||g.length<p)&&(g=new Float32Array(p));for(let b=0,S=f;b!==y;++b,S+=4)a.copy(h[b]).applyMatrix4(v,o),a.normal.toArray(g,S),g[S+3]=a.constant}l.value=g,l.needsUpdate=!0}return e.numPlanes=y,e.numIntersection=0,g}}function i0(){return Bs("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${wu}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function s0(){return Bs("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:Au}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function r0(){return Bs("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${Qm}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function a0(i){let e=new WeakMap,t=new WeakMap,n=null;function r(d,f=!1){return d==null?null:f?a(d):s(d)}function s(d){if(d&&d.isTexture){let f=d.mapping;if(f===Lr||f===Nr)if(e.has(d)){let _=e.get(d).texture;return o(_,d.mapping)}else{let _=d.image;if(_&&_.height>0){let y=new Vr(_.height);return y.fromEquirectangularTexture(i,d),e.set(d,y),d.addEventListener("dispose",c),o(y.texture,d.mapping)}else return null}}return d}function a(d){if(d&&d.isTexture&&d.isPMREMTexture!==!0){let f=d.mapping,_=f===Lr||f===Nr,y=f===vi||f===Oi;if(_||y){let g=t.get(d),p=g!==void 0?g.texture.pmremVersion:0;if(d.isRenderTargetTexture&&d.pmremVersion!==p)return n===null&&(n=new Os(i)),g=_?n.fromEquirectangular(d,g):n.fromCubemap(d,g),g.texture.pmremVersion=d.pmremVersion,t.set(d,g),g.texture;if(g!==void 0)return g.texture;{let v=d.image;return _&&v&&v.height>0||y&&v&&l(v)?(n===null&&(n=new Os(i)),g=_?n.fromEquirectangular(d):n.fromCubemap(d),g.texture.pmremVersion=d.pmremVersion,t.set(d,g),d.addEventListener("dispose",u),g.texture):null}}}return d}function o(d,f){return f===Lr?d.mapping=vi:f===Nr&&(d.mapping=Oi),d}function l(d){let f=0,_=6;for(let y=0;y<_;y++)d[y]!==void 0&&f++;return f===_}function c(d){let f=d.target;f.removeEventListener("dispose",c);let _=e.get(f);_!==void 0&&(e.delete(f),_.dispose())}function u(d){let f=d.target;f.removeEventListener("dispose",u);let _=t.get(f);_!==void 0&&(t.delete(f),_.dispose())}function h(){e=new WeakMap,t=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:r,dispose:h}}function o0(i){let e={};function t(n){if(e[n]!==void 0)return e[n];let r=i.getExtension(n);return e[n]=r,r}return{has:function(n){return t(n)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(n){let r=t(n);return r===null&&Qn("WebGLRenderer: "+n+" extension not supported."),r}}}function l0(i,e,t,n){let r={},s=new WeakMap,a=new FinalizationRegistry(_=>delete r[_]);function o(_){l(_.target)}function l(_){_.index!==null&&e.remove(_.index);for(let g in _.attributes)e.remove(_.attributes[g]);_.removeEventListener("dispose",o),delete r[_.id],a.unregister(_);let y=s.get(_);y&&(e.remove(y),s.delete(_)),n.releaseStatesOfGeometry(_),_.isInstancedBufferGeometry===!0&&delete _._maxInstanceCount,t.memory.geometries--}function c(_,y){return r[y.id]!==void 0||(y.addEventListener("dispose",o),r[y.id]=new WeakRef(y),a.register(y,y.id,y),t.memory.geometries++),y}function u(_){let y=_.attributes;for(let g in y)e.update(y[g],i.ARRAY_BUFFER)}function h(_){let y=_.index,g=_.attributes.position,p=0;if(g===void 0)return;let v=y!==null?y.count:g.count-1,b=g.count>=65535?lr:or,S=new b(Math.ceil(v/3)*6,1),C=S.array;if(y!==null){let m=y.array;p=y.version;for(let E=0,w=0;E<v;E+=3){let R=m[E+0],D=m[E+1],k=m[E+2];C[w++]=R,C[w++]=D,C[w++]=D,C[w++]=k,C[w++]=k,C[w++]=R}}else{p=g.version;for(let m=0,E=0;m<v;m+=3){let w=m+0,R=m+1,D=m+2;C[E++]=w,C[E++]=R,C[E++]=R,C[E++]=D,C[E++]=D,C[E++]=w}}S.version=p;let M=s.get(_);M&&e.remove(M),s.set(_,S)}function d(_){let y=s.get(_);if(y){let g=_.index;g!==null&&y.version<g.version&&h(_)}else h(_);return s.get(_)}function f(){for(let _ in r){let y=r[_].deref();y!==void 0&&l(y)}}return{get:c,update:u,getWireframeAttribute:d,dispose:f}}function c0(i,e,t){let n;function r(h){n=h}let s,a;function o(h){s=h.type,a=h.bytesPerElement}function l(h,d){i.drawElements(n,d,s,h*a),t.update(d,n,1)}function c(h,d,f){f!==0&&(i.drawElementsInstanced(n,d,s,h*a,f),t.update(d,n,f))}function u(h,d,f){if(f===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,d,0,s,h,0,f);let y=0;for(let g=0;g<f;g++)y+=d[g];t.update(y,n,1)}this.setMode=r,this.setIndex=o,this.render=l,this.renderInstances=c,this.renderMultiDraw=u}function h0(i){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function n(s,a,o){switch(t.calls++,a){case i.TRIANGLES:t.triangles+=o*(s/3);break;case i.LINES:t.lines+=o*(s/2);break;case i.LINE_STRIP:t.lines+=o*(s-1);break;case i.LINE_LOOP:t.lines+=o*s;break;case i.POINTS:t.points+=o*s;break;default:rt("WebGLInfo: Unknown draw mode:",a);break}}function r(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:r,update:n}}function u0(i,e,t){let n=new WeakMap,r=new It;function s(a,o,l){let c=a.morphTargetInfluences,u=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,h=u!==void 0?u.length:0,d=n.get(o);if(d===void 0||d.count!==h){let w=function(){m.dispose(),n.delete(o),o.removeEventListener("dispose",w)};d!==void 0&&d.texture.dispose();let f=o.morphAttributes.position!==void 0,_=o.morphAttributes.normal!==void 0,y=o.morphAttributes.color!==void 0,g=o.morphAttributes.position||[],p=o.morphAttributes.normal||[],v=o.morphAttributes.color||[],b=0;f===!0&&(b=1),_===!0&&(b=2),y===!0&&(b=3);let S=o.attributes.position.count*b,C=1;S>e.maxTextureSize&&(C=Math.ceil(S/e.maxTextureSize),S=e.maxTextureSize);let M=new Float32Array(S*C*4*h),m=new ir(M,S,C,h);m.type=Pn,m.needsUpdate=!0;let E=b*4;for(let R=0;R<h;R++){let D=g[R],k=p[R],N=v[R],H=S*C*4*R;for(let L=0;L<D.count;L++){let K=L*E;f===!0&&(r.fromBufferAttribute(D,L),M[H+K+0]=r.x,M[H+K+1]=r.y,M[H+K+2]=r.z,M[H+K+3]=0),_===!0&&(r.fromBufferAttribute(k,L),M[H+K+4]=r.x,M[H+K+5]=r.y,M[H+K+6]=r.z,M[H+K+7]=0),y===!0&&(r.fromBufferAttribute(N,L),M[H+K+8]=r.x,M[H+K+9]=r.y,M[H+K+10]=r.z,M[H+K+11]=N.itemSize===4?r.w:1)}}d={count:h,texture:m,size:new Oe(S,C)},n.set(o,d),o.addEventListener("dispose",w)}if(a.isInstancedMesh===!0&&a.morphTexture!==null)l.getUniforms().setValue(i,"morphTexture",a.morphTexture,t);else{let f=0;for(let y=0;y<c.length;y++)f+=c[y];let _=o.morphTargetsRelative?1:1-f;l.getUniforms().setValue(i,"morphTargetBaseInfluence",_),l.getUniforms().setValue(i,"morphTargetInfluences",c)}l.getUniforms().setValue(i,"morphTargetsTexture",d.texture,t),l.getUniforms().setValue(i,"morphTargetsTextureSize",d.size)}return{update:s}}function d0(i,e,t,n,r){let s=new WeakMap;function a(c){let u=r.render.frame,h=c.geometry,d=e.get(c,h);if(s.get(d)!==u&&(e.update(d),s.set(d,u)),c.isInstancedMesh&&(c.hasEventListener("dispose",l)===!1&&c.addEventListener("dispose",l),s.get(c)!==u&&(t.update(c.instanceMatrix,i.ARRAY_BUFFER),c.instanceColor!==null&&t.update(c.instanceColor,i.ARRAY_BUFFER),s.set(c,u))),c.isSkinnedMesh){let f=c.skeleton;s.get(f)!==u&&(f.update(),s.set(f,u))}return d}function o(){s=new WeakMap}function l(c){let u=c.target;u.removeEventListener("dispose",l),n.releaseStatesOfObject(u),t.remove(u.instanceMatrix),u.instanceColor!==null&&t.remove(u.instanceColor)}return{update:a,dispose:o}}function p0(i,e,t,n,r,s){let a=new An(e,t,{type:i,depthBuffer:r,stencilBuffer:s,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),o=null,l=null,c=null,u=new cn;u.setAttribute("position",new St([-1,3,0,-1,-1,0,3,-1,0],3)),u.setAttribute("uv",new St([0,2,0,0,2,0],2));let h=new qa({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),d=new et(u,h),f=new Cr(-1,1,1,-1,0,1),_=null,y=null,g=!1,p,v=null,b=[],S=!1,C=performance.now();this.setSize=function(M,m){a.setSize(M,m),o!==null&&o.setSize(M,m),l!==null&&l.setSize(M,m);for(let E=0;E<b.length;E++){let w=b[E];w.setSize&&w.setSize(M,m)}},this.setEffects=function(M){b=M,S=b.length>0&&b[0].isRenderPass===!0;let m=a.width,E=a.height;b.length>0&&o===null&&(o=new An(m,E,{type:Xn,depthBuffer:!1,stencilBuffer:!1}),l=new An(m,E,{type:Xn,depthBuffer:!1,stencilBuffer:!1}));let w=r===!0&&b.some(R=>R.needsDepthTexture===!0);w!==(a.depthTexture!==null)&&(w===!0&&c===null&&(c=new _i(m,E),s===!0&&(c.format=ai,c.type=is)),a.dispose(),a.depthTexture=w?c:null,a.resolveDepthBuffer=w,a.storeMultisampledDepthBuffer=w);for(let R=0;R<b.length;R++){let D=b[R];D.setSize&&D.setSize(m,E),w&&D.needsDepthTexture===!0&&D.setDepthTexture&&D.setDepthTexture(c)}},this.begin=function(M,m){if(g||M.toneMapping===ri&&b.length===0)return!1;if(v=m,m!==null){let E=m.width,w=m.height;(a.width!==E||a.height!==w)&&this.setSize(E,w)}return S===!1&&M.setRenderTarget(a),p=M.toneMapping,M.toneMapping=ri,!0},this.hasRenderPass=function(){return S},this.end=function(M){M.toneMapping=p,g=!0;let m=performance.now(),E=(m-C)/1e3;C=m;let w=a,R=o;for(let D=0;D<b.length;D++){let k=b[D];k.enabled!==!1&&(k.render(M,R,w,E),k.needsSwap!==!1&&(w=R,R=R===o?l:o))}if(_!==M.outputColorSpace||y!==M.toneMapping){_=M.outputColorSpace,y=M.toneMapping,h.defines={},yt.getTransfer(_)===Rt&&(h.defines.SRGB_TRANSFER="");let D=f0[y];D&&(h.defines[D]=""),h.needsUpdate=!0}h.uniforms.tDiffuse.value=w.texture,M.setRenderTarget(v),M.render(d,f),v=null,g=!1},this.isCompositing=function(){return g},this.dispose=function(){a.dispose(),o!==null&&o.dispose(),l!==null&&l.dispose(),c!==null&&c.dispose(),u.dispose(),h.dispose()}}function zs(i,e,t){let n=i[0];if(n<=0||n>0)return i;let r=e*t,s=ou[r];if(s===void 0&&(s=new Float32Array(r),ou[r]=s),e!==0){n.toArray(s,0);for(let a=1,o=0;a!==e;++a)o+=t,i[a].toArray(s,o)}return s}function Yt(i,e){if(i.length!==e.length)return!1;for(let t=0,n=i.length;t<n;t++)if(i[t]!==e[t])return!1;return!0}function Zt(i,e){for(let t=0,n=e.length;t<n;t++)i[t]=e[t]}function el(i,e){let t=lu[e];t===void 0&&(t=new Int32Array(e),lu[e]=t);for(let n=0;n!==e;++n)t[n]=i.allocateTextureUnit();return t}function m0(i,e){let t=this.cache;t[0]!==e&&(i.uniform1f(this.addr,e),t[0]=e)}function g0(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(Yt(t,e))return;i.uniform2fv(this.addr,e),Zt(t,e)}}function _0(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(i.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(Yt(t,e))return;i.uniform3fv(this.addr,e),Zt(t,e)}}function x0(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(Yt(t,e))return;i.uniform4fv(this.addr,e),Zt(t,e)}}function v0(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(Yt(t,e))return;i.uniformMatrix2fv(this.addr,!1,e),Zt(t,e)}else{if(Yt(t,n))return;uu.set(n),i.uniformMatrix2fv(this.addr,!1,uu),Zt(t,n)}}function y0(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(Yt(t,e))return;i.uniformMatrix3fv(this.addr,!1,e),Zt(t,e)}else{if(Yt(t,n))return;hu.set(n),i.uniformMatrix3fv(this.addr,!1,hu),Zt(t,n)}}function M0(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(Yt(t,e))return;i.uniformMatrix4fv(this.addr,!1,e),Zt(t,e)}else{if(Yt(t,n))return;cu.set(n),i.uniformMatrix4fv(this.addr,!1,cu),Zt(t,n)}}function S0(i,e){let t=this.cache;e=Number(e),t[0]!==e&&(i.uniform1i(this.addr,e),t[0]=e)}function b0(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(Yt(t,e))return;i.uniform2iv(this.addr,e),Zt(t,e)}}function E0(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(Yt(t,e))return;i.uniform3iv(this.addr,e),Zt(t,e)}}function T0(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(Yt(t,e))return;i.uniform4iv(this.addr,e),Zt(t,e)}}function w0(i,e){let t=this.cache;t[0]!==e&&(i.uniform1ui(this.addr,e),t[0]=e)}function A0(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(Yt(t,e))return;i.uniform2uiv(this.addr,e),Zt(t,e)}}function R0(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(Yt(t,e))return;i.uniform3uiv(this.addr,e),Zt(t,e)}}function C0(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(Yt(t,e))return;i.uniform4uiv(this.addr,e),Zt(t,e)}}function tl(i){return i.version===0&&(i.compareFunction=cc,i.needsUpdate=!0),i}function I0(i,e,t){let n=this.cache,r=t.allocateTextureUnit();n[0]!==r&&(i.uniform1i(this.addr,r),n[0]=r);let s;this.type===i.SAMPLER_2D_SHADOW?s=tl(Cu):s=Ru,t.setTexture2D(e||s,r)}function P0(i,e,t){let n=this.cache,r=t.allocateTextureUnit();n[0]!==r&&(i.uniform1i(this.addr,r),n[0]=r),t.setTexture3D(e||Lu,r)}function L0(i,e,t){let n=this.cache,r=t.allocateTextureUnit();n[0]!==r&&(i.uniform1i(this.addr,r),n[0]=r);let s;this.type===i.SAMPLER_CUBE_SHADOW?s=tl(Iu):s=Nu,t.setTextureCube(e||s,r)}function N0(i,e,t){let n=this.cache,r=t.allocateTextureUnit();n[0]!==r&&(i.uniform1i(this.addr,r),n[0]=r),t.setTexture2DArray(e||Pu,r)}function D0(i){switch(i){case 5126:return m0;case 35664:return g0;case 35665:return _0;case 35666:return x0;case 35674:return v0;case 35675:return y0;case 35676:return M0;case 5124:case 35670:return S0;case 35667:case 35671:return b0;case 35668:case 35672:return E0;case 35669:case 35673:return T0;case 5125:return w0;case 36294:return A0;case 36295:return R0;case 36296:return C0;case 35678:case 36198:case 36298:case 36306:case 35682:return I0;case 35679:case 36299:case 36307:return P0;case 35680:case 36300:case 36308:case 36293:return L0;case 36289:case 36303:case 36311:case 36292:return N0}}function U0(i,e){i.uniform1fv(this.addr,e)}function F0(i,e){let t=zs(e,this.size,2);i.uniform2fv(this.addr,t)}function O0(i,e){let t=zs(e,this.size,3);i.uniform3fv(this.addr,t)}function B0(i,e){let t=zs(e,this.size,4);i.uniform4fv(this.addr,t)}function z0(i,e){let t=zs(e,this.size,4);i.uniformMatrix2fv(this.addr,!1,t)}function k0(i,e){let t=zs(e,this.size,9);i.uniformMatrix3fv(this.addr,!1,t)}function G0(i,e){let t=zs(e,this.size,16);i.uniformMatrix4fv(this.addr,!1,t)}function H0(i,e){i.uniform1iv(this.addr,e)}function V0(i,e){i.uniform2iv(this.addr,e)}function W0(i,e){i.uniform3iv(this.addr,e)}function X0(i,e){i.uniform4iv(this.addr,e)}function q0(i,e){i.uniform1uiv(this.addr,e)}function Y0(i,e){i.uniform2uiv(this.addr,e)}function Z0(i,e){i.uniform3uiv(this.addr,e)}function J0(i,e){i.uniform4uiv(this.addr,e)}function K0(i,e,t){let n=this.cache,r=e.length,s=el(t,r);Yt(n,s)||(i.uniform1iv(this.addr,s),Zt(n,s));let a;this.type===i.SAMPLER_2D_SHADOW?a=tl(Cu):a=Ru;for(let o=0;o!==r;++o)t.setTexture2D(e[o]||a,s[o])}function $0(i,e,t){let n=this.cache,r=e.length,s=el(t,r);Yt(n,s)||(i.uniform1iv(this.addr,s),Zt(n,s));for(let a=0;a!==r;++a)t.setTexture3D(e[a]||Lu,s[a])}function j0(i,e,t){let n=this.cache,r=e.length,s=el(t,r);Yt(n,s)||(i.uniform1iv(this.addr,s),Zt(n,s));let a;this.type===i.SAMPLER_CUBE_SHADOW?a=tl(Iu):a=Nu;for(let o=0;o!==r;++o)t.setTextureCube(e[o]||a,s[o])}function Q0(i,e,t){let n=this.cache,r=e.length,s=el(t,r);Yt(n,s)||(i.uniform1iv(this.addr,s),Zt(n,s));for(let a=0;a!==r;++a)t.setTexture2DArray(e[a]||Pu,s[a])}function eg(i){switch(i){case 5126:return U0;case 35664:return F0;case 35665:return O0;case 35666:return B0;case 35674:return z0;case 35675:return k0;case 35676:return G0;case 5124:case 35670:return H0;case 35667:case 35671:return V0;case 35668:case 35672:return W0;case 35669:case 35673:return X0;case 5125:return q0;case 36294:return Y0;case 36295:return Z0;case 36296:return J0;case 35678:case 36198:case 36298:case 36306:case 35682:return K0;case 35679:case 36299:case 36307:return $0;case 35680:case 36300:case 36308:case 36293:return j0;case 36289:case 36303:case 36311:case 36292:return Q0}}function du(i,e){i.seq.push(e),i.map[e.id]=e}function tg(i,e,t){let n=i.name,r=n.length;for(yc.lastIndex=0;;){let s=yc.exec(n),a=yc.lastIndex,o=s[1],l=s[2]==="]",c=s[3];if(l&&(o=o|0),c===void 0||c==="["&&a+2===r){du(t,c===void 0?new bc(o,i,e):new Ec(o,i,e));break}else{let h=t.map[o];h===void 0&&(h=new Tc(o),du(t,h)),t=h}}}function fu(i,e,t){let n=i.createShader(e);return i.shaderSource(n,t),i.compileShader(n),n}function sg(i,e){let t=i.split(`
`),n=[],r=Math.max(e-6,0),s=Math.min(e+6,t.length);for(let a=r;a<s;a++){let o=a+1;n.push(`${o===e?">":" "} ${o}: ${t[a]}`)}return n.join(`
`)}function rg(i){yt._getMatrix(pu,yt.workingColorSpace,i);let e=`mat3( ${pu.elements.map(t=>t.toFixed(4))} )`;switch(yt.getTransfer(i)){case tr:return[e,"LinearTransferOETF"];case Rt:return[e,"sRGBTransferOETF"];default:return ot("WebGLProgram: Unsupported color space: ",i),[e,"LinearTransferOETF"]}}function mu(i,e,t){let n=i.getShaderParameter(e,i.COMPILE_STATUS),s=(i.getShaderInfoLog(e)||"").trim();if(n&&s==="")return"";let a=/ERROR: 0:(\d+)/.exec(s);if(a){let o=parseInt(a[1]);return t.toUpperCase()+`

`+s+`

`+sg(i.getShaderSource(e),o)}else return s}function ag(i,e){let t=rg(e);return[`vec4 ${i}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}function lg(i,e){let t=og[e];return t===void 0?(ot("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}function cg(){yt.getLuminanceCoefficients(Ko);let i=Ko.x.toFixed(4),e=Ko.y.toFixed(4),t=Ko.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function hg(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(Hr).join(`
`)}function ug(i){let e=[];for(let t in i){let n=i[t];n!==!1&&e.push("#define "+t+" "+n)}return e.join(`
`)}function dg(i,e){let t={},n=i.getProgramParameter(e,i.ACTIVE_ATTRIBUTES);for(let r=0;r<n;r++){let s=i.getActiveAttrib(e,r),a=s.name,o=1;s.type===i.FLOAT_MAT2&&(o=2),s.type===i.FLOAT_MAT3&&(o=3),s.type===i.FLOAT_MAT4&&(o=4),t[a]={type:s.type,location:i.getAttribLocation(e,a),locationSize:o}}return t}function Hr(i){return i!==""}function gu(i,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function _u(i,e){return i.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}function wc(i){return i.replace(fg,pg)}function pg(i,e){let t=dt[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return wc(t)}function xu(i){return i.replace(mg,gg)}function gg(i,e,t,n){let r="";for(let s=parseInt(e);s<parseInt(t);s++)r+=n.replace(/\[\s*i\s*\]/g,"[ "+s+" ]").replace(/UNROLLED_LOOP_INDEX/g,s);return r}function vu(i){let e=`precision ${i.precision} float;
	precision ${i.precision} int;
	precision ${i.precision} sampler2D;
	precision ${i.precision} samplerCube;
	precision ${i.precision} sampler3D;
	precision ${i.precision} sampler2DArray;
	precision ${i.precision} sampler2DShadow;
	precision ${i.precision} samplerCubeShadow;
	precision ${i.precision} sampler2DArrayShadow;
	precision ${i.precision} isampler2D;
	precision ${i.precision} isampler3D;
	precision ${i.precision} isamplerCube;
	precision ${i.precision} isampler2DArray;
	precision ${i.precision} usampler2D;
	precision ${i.precision} usampler3D;
	precision ${i.precision} usamplerCube;
	precision ${i.precision} usampler2DArray;
	`;return i.precision==="highp"?e+=`
#define HIGH_PRECISION`:i.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}function xg(i){return _g[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}function yg(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":vg[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}function Sg(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":Mg[i.combine]||"ENVMAP_BLENDING_NONE"}function bg(i,e,t,n){let r=i.getContext(),s=t.defines,a=t.vertexShader,o=t.fragmentShader,l=xg(t),c=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",u=yg(t),h=Sg(t),d=hg(t),f=ug(s),_=r.createProgram(),y,g,p=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(y=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(Hr).join(`
`),y.length>0&&(y+=`
`),g=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(Hr).join(`
`),g.length>0&&(g+=`
`)):(y=[vu(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+u:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(Hr).join(`
`),g=[vu(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+c:"",t.envMap?"#define "+u:"",t.envMap?"#define "+h:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+l:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==ri?"#define TONE_MAPPING":"",t.toneMapping!==ri?dt.tonemapping_pars_fragment:"",t.toneMapping!==ri?lg("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",dt.colorspace_pars_fragment,ag("linearToOutputTexel",t.outputColorSpace),cg(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(Hr).join(`
`)),a=wc(a),a=gu(a,t),a=_u(a,t),o=wc(o),o=gu(o,t),o=_u(o,t),a=xu(a),o=xu(o),t.isRawShaderMaterial!==!0&&(p=`#version 300 es
`,y=[d,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+y,g=["#define varying in",t.glslVersion===uc?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===uc?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+g);let v=p+y+a,b=p+g+o,S=fu(r,r.VERTEX_SHADER,v),C=fu(r,r.FRAGMENT_SHADER,b);r.attachShader(_,S),r.attachShader(_,C),t.index0AttributeName!==void 0?r.bindAttribLocation(_,0,t.index0AttributeName):t.hasPositionAttribute===!0&&r.bindAttribLocation(_,0,"position"),r.linkProgram(_);function M(R){if(i.debug.checkShaderErrors){let D=r.getProgramInfoLog(_)||"",k=r.getShaderInfoLog(S)||"",N=r.getShaderInfoLog(C)||"",H=D.trim(),L=k.trim(),K=N.trim(),O=!0,X=!0;if(r.getProgramParameter(_,r.LINK_STATUS)===!1)if(O=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(r,_,S,C);else{let J=mu(r,S,"vertex"),pe=mu(r,C,"fragment");rt("WebGLProgram: Shader Error "+r.getError()+" - VALIDATE_STATUS "+r.getProgramParameter(_,r.VALIDATE_STATUS)+`

Material Name: `+R.name+`
Material Type: `+R.type+`

Program Info Log: `+H+`
`+J+`
`+pe)}else H!==""?ot("WebGLProgram: Program Info Log:",H):(L===""||K==="")&&(X=!1);X&&(R.diagnostics={runnable:O,programLog:H,vertexShader:{log:L,prefix:y},fragmentShader:{log:K,prefix:g}})}r.deleteShader(S),r.deleteShader(C),m=new Fs(r,_),E=dg(r,_)}let m;this.getUniforms=function(){return m===void 0&&M(this),m};let E;this.getAttributes=function(){return E===void 0&&M(this),E};let w=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return w===!1&&(w=r.getProgramParameter(_,ng)),w},this.destroy=function(){n.releaseStatesOfProgram(this),r.deleteProgram(_),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=ig++,this.cacheKey=e,this.usedTimes=1,this.program=_,this.vertexShader=S,this.fragmentShader=C,this}function Tg(i){return i===Bi||i===Br||i===zr}function wg(i,e,t,n,r,s){let a=new sr,o=new Ac,l=new Set,c=[],u=new Map,h=n.logarithmicDepthBuffer,d={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function f(m){return l.add(m),m===0?"uv":`uv${m}`}function _(m,E,w,R,D,k){let N=R.fog,H=D.geometry,L=m.isMeshStandardMaterial||m.isMeshLambertMaterial||m.isMeshPhongMaterial?R.environment:null,K=m.isMeshStandardMaterial||m.isMeshLambertMaterial&&!m.envMap||m.isMeshPhongMaterial&&!m.envMap,O=e.get(m.envMap||L,K),X=d[m.type],J=n.precision;m.precision!==null&&(J=n.getMaxPrecision(m.precision),J!==m.precision&&ot("WebGLProgram.getParameters:",m.precision,"not supported, using",J,"instead."));let pe=H.morphAttributes.position||H.morphAttributes.normal||H.morphAttributes.color,he=pe!==void 0?pe.length:0,Ie=0;H.morphAttributes.position!==void 0&&(Ie=1),H.morphAttributes.normal!==void 0&&(Ie=2),H.morphAttributes.color!==void 0&&(Ie=3);let Le,$,xe,me;if(X){let De=li[X];Le=De.vertexShader,$=De.fragmentShader}else{Le=m.vertexShader,$=m.fragmentShader;let De=o.getVertexShaderStage(m),st=o.getFragmentShaderStage(m);o.update(m,De,st),xe=De.id,me=st.id}let ke=i.getRenderTarget(),W=i.state.buffers.depth.getReversed(),Ze=D.isInstancedMesh===!0,re=D.isBatchedMesh===!0,Q=!!m.map,Pe=!!m.matcap,we=!!O,ae=we&&O.isPMREMTexture===!0,Ae=!!m.aoMap,Re=!!m.lightMap,Ve=!!m.bumpMap&&m.wireframe===!1,I=!!m.normalMap,q=!!m.displacementMap,Y=!!m.emissiveMap,Z=!!m.metalnessMap,V=!!m.roughnessMap,fe=m.anisotropy>0,P=m.clearcoat>0,de=m.diffuseRoughness>0,ve=m.dispersion>0,ye=m.retroreflectivity>0,ge=m.iridescence>0,We=m.sheen>0,Me=m.transmission>0,Ne=fe&&!!m.anisotropyMap,A=P&&!!m.clearcoatMap,x=P&&!!m.clearcoatNormalMap,G=P&&!!m.clearcoatRoughnessMap,ue=de&&!!m.diffuseRoughnessMap,oe=ge&&!!m.iridescenceMap,_e=ge&&!!m.iridescenceThicknessMap,Te=We&&!!m.sheenColorMap,se=We&&!!m.sheenRoughnessMap,ie=!!m.specularMap,le=!!m.specularColorMap,Be=!!m.specularIntensityMap,U=Me&&!!m.transmissionMap,ne=Me&&!!m.thicknessMap,Ee=!!m.gradientMap,Se=!!m.alphaMap,Ue=m.alphaTest>0,ze=!!m.alphaHash,Qe=!!m.extensions,be=ri;m.toneMapped&&(ke===null||ke.isXRRenderTarget===!0)&&(be=i.toneMapping);let nt=ae?O.isCompressedCubeTexture?O.image[0].mipmaps:O.mipmaps:null,Xe={shaderID:X,shaderType:m.type,shaderName:m.name,vertexShader:Le,fragmentShader:$,defines:m.defines,customVertexShaderID:xe,customFragmentShaderID:me,isRawShaderMaterial:m.isRawShaderMaterial===!0,glslVersion:m.glslVersion,precision:J,batching:re,batchingColor:re&&D._colorsTexture!==null,instancing:Ze,instancingColor:Ze&&D.instanceColor!==null,instancingMorph:Ze&&D.morphTexture!==null,outputColorSpace:ke===null?i.outputColorSpace:ke.isXRRenderTarget===!0?ke.texture.colorSpace:yt.workingColorSpace,alphaToCoverage:!!m.alphaToCoverage,map:Q,matcap:Pe,envMap:we,envMapMode:we&&O.mapping,envMapPMREM:ae,envMapMaxLod:ae?nt.length-1:null,envMapSize:ae?nt[0].width:null,aoMap:Ae,lightMap:Re,bumpMap:Ve,normalMap:I,displacementMap:q,emissiveMap:Y,normalMapObjectSpace:I&&m.normalMapType===Oh,normalMapTangentSpace:I&&m.normalMapType===kr,packedNormalMap:I&&m.normalMapType===kr&&Tg(m.normalMap.format),metalnessMap:Z,roughnessMap:V,anisotropy:fe,anisotropyMap:Ne,clearcoat:P,clearcoatMap:A,clearcoatNormalMap:x,clearcoatRoughnessMap:G,diffuseRoughness:de,diffuseRoughnessMap:ue,dispersion:ve,retroreflection:ye,iridescence:ge,iridescenceMap:oe,iridescenceThicknessMap:_e,sheen:We,sheenColorMap:Te,sheenRoughnessMap:se,specularMap:ie,specularColorMap:le,specularIntensityMap:Be,transmission:Me,transmissionMap:U,thicknessMap:ne,gradientMap:Ee,opaque:m.transparent===!1&&m.blending===Ns&&m.alphaToCoverage===!1,alphaMap:Se,alphaTest:Ue,alphaHash:ze,combine:m.combine,mapUv:Q&&f(m.map.channel),aoMapUv:Ae&&f(m.aoMap.channel),lightMapUv:Re&&f(m.lightMap.channel),bumpMapUv:Ve&&f(m.bumpMap.channel),normalMapUv:I&&f(m.normalMap.channel),displacementMapUv:q&&f(m.displacementMap.channel),emissiveMapUv:Y&&f(m.emissiveMap.channel),metalnessMapUv:Z&&f(m.metalnessMap.channel),roughnessMapUv:V&&f(m.roughnessMap.channel),anisotropyMapUv:Ne&&f(m.anisotropyMap.channel),clearcoatMapUv:A&&f(m.clearcoatMap.channel),clearcoatNormalMapUv:x&&f(m.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:G&&f(m.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ue&&f(m.diffuseRoughnessMap.channel),iridescenceMapUv:oe&&f(m.iridescenceMap.channel),iridescenceThicknessMapUv:_e&&f(m.iridescenceThicknessMap.channel),sheenColorMapUv:Te&&f(m.sheenColorMap.channel),sheenRoughnessMapUv:se&&f(m.sheenRoughnessMap.channel),specularMapUv:ie&&f(m.specularMap.channel),specularColorMapUv:le&&f(m.specularColorMap.channel),specularIntensityMapUv:Be&&f(m.specularIntensityMap.channel),transmissionMapUv:U&&f(m.transmissionMap.channel),thicknessMapUv:ne&&f(m.thicknessMap.channel),alphaMapUv:Se&&f(m.alphaMap.channel),vertexTangents:!!H.attributes.tangent&&(I||fe),vertexNormals:!!H.attributes.normal,vertexColors:m.vertexColors,vertexAlphas:m.vertexColors===!0&&!!H.attributes.color&&H.attributes.color.itemSize===4,pointsUvs:D.isPoints===!0&&!!H.attributes.uv&&(Q||Se),fog:!!N,useFog:m.fog===!0,fogExp2:!!N&&N.isFogExp2,flatShading:m.wireframe===!1&&(m.flatShading===!0||H.attributes.normal===void 0&&I===!1&&(m.isMeshLambertMaterial||m.isMeshPhongMaterial||m.isMeshStandardMaterial||m.isMeshPhysicalMaterial)),sizeAttenuation:m.sizeAttenuation===!0,logarithmicDepthBuffer:h,reversedDepthBuffer:W,skinning:D.isSkinnedMesh===!0,hasPositionAttribute:H.attributes.position!==void 0,morphTargets:H.morphAttributes.position!==void 0,morphNormals:H.morphAttributes.normal!==void 0,morphColors:H.morphAttributes.color!==void 0,morphTargetsCount:he,morphTextureStride:Ie,numSunLights:E.sun.length,numDirLights:E.directional.length,numPointLights:E.point.length,numSpotLights:E.spot.length,numSpotLightMaps:E.spotLightMap.length,numRectAreaLights:E.rectArea.length,numHemiLights:E.hemi.length,numSunLightShadows:E.sunShadowMap.length,numDirLightShadows:E.directionalShadowMap.length,numPointLightShadows:E.pointShadowMap.length,numSpotLightShadows:E.spotShadowMap.length,numSpotLightShadowsWithMaps:E.numSpotLightShadowsWithMaps,numLightProbeGrids:k.filter(De=>De.texture!==null).length,numClippingPlanes:s.numPlanes,numClipIntersection:s.numIntersection,dithering:m.dithering,shadowMapEnabled:i.shadowMap.enabled&&w.length>0,shadowMapType:i.shadowMap.type,toneMapping:be,decodeVideoTexture:Q&&m.map.isVideoTexture===!0&&yt.getTransfer(m.map.colorSpace)===Rt,decodeVideoTextureEmissive:Y&&m.emissiveMap.isVideoTexture===!0&&yt.getTransfer(m.emissiveMap.colorSpace)===Rt,premultipliedAlpha:m.premultipliedAlpha,doubleSided:m.side===si,flipSided:m.side===Qt,useDepthPacking:m.depthPacking>=0,depthPacking:m.depthPacking||0,index0AttributeName:m.index0AttributeName,extensionClipCullDistance:Qe&&m.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Qe&&m.extensions.multiDraw===!0||re)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:m.customProgramCacheKey()};return Xe.vertexUv1s=l.has(1),Xe.vertexUv2s=l.has(2),Xe.vertexUv3s=l.has(3),l.clear(),Xe}function y(m){let E=[];if(m.shaderID?E.push(m.shaderID):(E.push(m.customVertexShaderID),E.push(m.customFragmentShaderID)),m.defines!==void 0)for(let w in m.defines)E.push(w),E.push(m.defines[w]);return m.isRawShaderMaterial===!1&&(g(E,m),p(E,m)),E.push(m.customProgramCacheKey),E.join()}function g(m,E){m.push(E.precision),m.push(E.outputColorSpace),m.push(E.envMapMode),m.push(E.envMapPMREM),m.push(E.envMapMaxLod),m.push(E.envMapSize),m.push(E.mapUv),m.push(E.alphaMapUv),m.push(E.lightMapUv),m.push(E.aoMapUv),m.push(E.bumpMapUv),m.push(E.normalMapUv),m.push(E.displacementMapUv),m.push(E.emissiveMapUv),m.push(E.metalnessMapUv),m.push(E.roughnessMapUv),m.push(E.anisotropyMapUv),m.push(E.clearcoatMapUv),m.push(E.clearcoatNormalMapUv),m.push(E.clearcoatRoughnessMapUv),m.push(E.diffuseRoughnessMapUv),m.push(E.iridescenceMapUv),m.push(E.iridescenceThicknessMapUv),m.push(E.sheenColorMapUv),m.push(E.sheenRoughnessMapUv),m.push(E.specularMapUv),m.push(E.specularColorMapUv),m.push(E.specularIntensityMapUv),m.push(E.transmissionMapUv),m.push(E.thicknessMapUv),m.push(E.combine),m.push(E.fogExp2),m.push(E.sizeAttenuation),m.push(E.morphTargetsCount),m.push(E.numSunLights),m.push(E.numDirLights),m.push(E.numPointLights),m.push(E.numSpotLights),m.push(E.numSpotLightMaps),m.push(E.numHemiLights),m.push(E.numRectAreaLights),m.push(E.numSunLightShadows),m.push(E.numDirLightShadows),m.push(E.numPointLightShadows),m.push(E.numSpotLightShadows),m.push(E.numSpotLightShadowsWithMaps),m.push(E.numLightProbeGrids),m.push(E.shadowMapType),m.push(E.toneMapping),m.push(E.numClippingPlanes),m.push(E.numClipIntersection),m.push(E.depthPacking)}function p(m,E){a.disableAll(),E.instancing&&a.enable(0),E.instancingColor&&a.enable(1),E.instancingMorph&&a.enable(2),E.matcap&&a.enable(3),E.envMap&&a.enable(4),E.normalMapObjectSpace&&a.enable(5),E.normalMapTangentSpace&&a.enable(6),E.clearcoat&&a.enable(7),E.iridescence&&a.enable(8),E.alphaTest&&a.enable(9),E.vertexColors&&a.enable(10),E.vertexAlphas&&a.enable(11),E.vertexUv1s&&a.enable(12),E.vertexUv2s&&a.enable(13),E.vertexUv3s&&a.enable(14),E.vertexTangents&&a.enable(15),E.anisotropy&&a.enable(16),E.alphaHash&&a.enable(17),E.batching&&a.enable(18),E.dispersion&&a.enable(19),E.retroreflection&&a.enable(24),E.diffuseRoughness&&a.enable(25),E.batchingColor&&a.enable(20),E.gradientMap&&a.enable(21),E.packedNormalMap&&a.enable(22),E.vertexNormals&&a.enable(23),m.push(a.mask),a.disableAll(),E.fog&&a.enable(0),E.useFog&&a.enable(1),E.flatShading&&a.enable(2),E.logarithmicDepthBuffer&&a.enable(3),E.reversedDepthBuffer&&a.enable(4),E.skinning&&a.enable(5),E.morphTargets&&a.enable(6),E.morphNormals&&a.enable(7),E.morphColors&&a.enable(8),E.premultipliedAlpha&&a.enable(9),E.shadowMapEnabled&&a.enable(10),E.doubleSided&&a.enable(11),E.flipSided&&a.enable(12),E.useDepthPacking&&a.enable(13),E.dithering&&a.enable(14),E.transmission&&a.enable(15),E.sheen&&a.enable(16),E.opaque&&a.enable(17),E.pointsUvs&&a.enable(18),E.decodeVideoTexture&&a.enable(19),E.decodeVideoTextureEmissive&&a.enable(20),E.alphaToCoverage&&a.enable(21),E.numLightProbeGrids>0&&a.enable(22),E.hasPositionAttribute&&a.enable(23),m.push(a.mask)}function v(m){let E=d[m.type],w;if(E){let R=li[E];w=eu.clone(R.uniforms)}else w=m.uniforms;return w}function b(m,E){let w=u.get(E);return w!==void 0?++w.usedTimes:(w=new bg(i,E,m,r),c.push(w),u.set(E,w)),w}function S(m){if(--m.usedTimes===0){let E=c.indexOf(m);c[E]=c[c.length-1],c.pop(),u.delete(m.cacheKey),m.destroy()}}function C(m){o.remove(m)}function M(){o.dispose()}return{getParameters:_,getProgramCacheKey:y,getUniforms:v,acquireProgram:b,releaseProgram:S,releaseShaderCache:C,programs:c,dispose:M}}function Ag(){let i=new WeakMap;function e(a){return i.has(a)}function t(a){let o=i.get(a);return o===void 0&&(o={},i.set(a,o)),o}function n(a){i.delete(a)}function r(a,o,l){i.get(a)[o]=l}function s(){i=new WeakMap}return{has:e,get:t,remove:n,update:r,dispose:s}}function Rg(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.material.id!==e.material.id?i.material.id-e.material.id:i.materialVariant!==e.materialVariant?i.materialVariant-e.materialVariant:i.z!==e.z?i.z-e.z:i.id-e.id}function yu(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.z!==e.z?e.z-i.z:i.id-e.id}function Mu(){let i=[],e=0,t=[],n=[],r=[];function s(){e=0,t.length=0,n.length=0,r.length=0}function a(d){let f=0;return d.isInstancedMesh&&(f+=2),d.isSkinnedMesh&&(f+=1),f}function o(d,f,_,y,g,p){let v=i[e];return v===void 0?(v={id:d.id,object:d,geometry:f,material:_,materialVariant:a(d),groupOrder:y,renderOrder:d.renderOrder,z:g,group:p},i[e]=v):(v.id=d.id,v.object=d,v.geometry=f,v.material=_,v.materialVariant=a(d),v.groupOrder=y,v.renderOrder=d.renderOrder,v.z=g,v.group=p),e++,v}function l(d,f,_,y,g,p,v){v.reversedDepth===!0&&(g=-g);let b=o(d,f,_,y,g,p);_.transmission>0?n.push(b):_.transparent===!0?r.push(b):t.push(b)}function c(d,f,_,y,g,p){let v=o(d,f,_,y,g,p);_.transmission>0?n.unshift(v):_.transparent===!0?r.unshift(v):t.unshift(v)}function u(d,f){t.length>1&&t.sort(d||Rg),n.length>1&&n.sort(f||yu),r.length>1&&r.sort(f||yu)}function h(){for(let d=e,f=i.length;d<f;d++){let _=i[d];if(_.id===null)break;_.id=null,_.object=null,_.geometry=null,_.material=null,_.group=null}}return{opaque:t,transmissive:n,transparent:r,init:s,push:l,unshift:c,finish:h,sort:u}}function Cg(){let i=new WeakMap;function e(n,r){let s=i.get(n),a;return s===void 0?(a=new Mu,i.set(n,[a])):r>=s.length?(a=new Mu,s.push(a)):a=s[r],a}function t(){i=new WeakMap}return{get:e,dispose:t}}function Ig(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new z,color:new it};break;case"SpotLight":t={position:new z,direction:new z,color:new it,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new z,color:new it,distance:0,decay:0};break;case"HemisphereLight":t={direction:new z,skyColor:new it,groundColor:new it};break;case"RectAreaLight":t={color:new it,position:new z,halfWidth:new z,halfHeight:new z};break}return i[e.id]=t,t}}}function Pg(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Oe};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Oe};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Oe,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[e.id]=t,t}}}function Ng(i,e){return(e.castShadow?2:0)-(i.castShadow?2:0)+(e.map?1:0)-(i.map?1:0)}function Dg(i){let e=new Ig,t=Pg(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},r=new z,s=new Tt,a=new Tt;function o(c){let u=0,h=0,d=0,f=0,_=0,y=0,g=0,p=0,v=0,b=0,S=0,C=0,M=0,m=0,E=0,w=0;c.sort(Ng);for(let D=0,k=c.length;D<k;D++){let N=c[D],H=N.color,L=N.intensity,K=N.distance,O=null;if(N.shadow&&N.shadow.map&&(N.shadow.map.texture.format===Bi?O=N.shadow.map.texture:O=N.shadow.map.depthTexture||N.shadow.map.texture),N.isAmbientLight)u+=H.r*L,h+=H.g*L,d+=H.b*L;else if(N.isSunLight){let X=e.get(N);if(X.color.copy(N.color).multiplyScalar(N.intensity),N.castShadow){let J=N.shadow,pe=t.get(N);pe.shadowIntensity=J.intensity,pe.shadowBias=J.bias,pe.shadowNormalBias=J.normalBias,pe.shadowRadius=J.radius,pe.shadowMapSize.copy(J.mapSize).multiply(J.getFrameExtents()),n.sunShadow[_]=pe,n.sunShadowMap[_]=O;let he=J.getViewportCount();for(let Ie=0;Ie<he;Ie++)n.sunShadowMatrix[y+Ie]=J.getMatrix(Ie),n.sunShadowCascade[y+Ie]=J._cascadeData[Ie];y+=he,_++}n.sun[f]=X,f++}else if(N.isDirectionalLight){let X=e.get(N);if(X.color.copy(N.color).multiplyScalar(N.intensity),N.castShadow){let J=N.shadow,pe=t.get(N);pe.shadowIntensity=J.intensity,pe.shadowBias=J.bias,pe.shadowNormalBias=J.normalBias,pe.shadowRadius=J.radius,pe.shadowMapSize=J.mapSize,n.directionalShadow[g]=pe,n.directionalShadowMap[g]=O,n.directionalShadowMatrix[g]=N.shadow.matrix,C++}n.directional[g]=X,g++}else if(N.isSpotLight){let X=e.get(N);X.position.setFromMatrixPosition(N.matrixWorld),X.color.copy(H).multiplyScalar(L),X.distance=K,X.coneCos=Math.cos(N.angle),X.penumbraCos=Math.cos(N.angle*(1-N.penumbra)),X.decay=N.decay,n.spot[v]=X;let J=N.shadow;if(N.map&&(n.spotLightMap[E]=N.map,E++,J.updateMatrices(N),N.castShadow&&w++),n.spotLightMatrix[v]=J.matrix,N.castShadow){let pe=t.get(N);pe.shadowIntensity=J.intensity,pe.shadowBias=J.bias,pe.shadowNormalBias=J.normalBias,pe.shadowRadius=J.radius,pe.shadowMapSize=J.mapSize,n.spotShadow[v]=pe,n.spotShadowMap[v]=O,m++}v++}else if(N.isRectAreaLight){let X=e.get(N);X.color.copy(H).multiplyScalar(L),X.halfWidth.set(N.width*.5,0,0),X.halfHeight.set(0,N.height*.5,0),n.rectArea[b]=X,b++}else if(N.isPointLight){let X=e.get(N);if(X.color.copy(N.color).multiplyScalar(N.intensity),X.distance=N.distance,X.decay=N.decay,N.castShadow){let J=N.shadow,pe=t.get(N);pe.shadowIntensity=J.intensity,pe.shadowBias=J.bias,pe.shadowNormalBias=J.normalBias,pe.shadowRadius=J.radius,pe.shadowMapSize=J.mapSize,pe.shadowCameraNear=J.camera.near,pe.shadowCameraFar=J.camera.far,n.pointShadow[p]=pe,n.pointShadowMap[p]=O,n.pointShadowMatrix[p]=N.shadow.matrix,M++}n.point[p]=X,p++}else if(N.isHemisphereLight){let X=e.get(N);X.skyColor.copy(N.color).multiplyScalar(L),X.groundColor.copy(N.groundColor).multiplyScalar(L),n.hemi[S]=X,S++}}b>0&&(i.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=Ye.LTC_FLOAT_1,n.rectAreaLTC2=Ye.LTC_FLOAT_2):(n.rectAreaLTC1=Ye.LTC_HALF_1,n.rectAreaLTC2=Ye.LTC_HALF_2)),n.ambient[0]=u,n.ambient[1]=h,n.ambient[2]=d;let R=n.hash;(R.sunLength!==f||R.directionalLength!==g||R.pointLength!==p||R.spotLength!==v||R.rectAreaLength!==b||R.hemiLength!==S||R.numSunShadows!==_||R.numDirectionalShadows!==C||R.numPointShadows!==M||R.numSpotShadows!==m||R.numSpotMaps!==E)&&(n.sun.length=f,n.directional.length=g,n.spot.length=v,n.rectArea.length=b,n.point.length=p,n.hemi.length=S,n.sunShadow.length=_,n.sunShadowMap.length=_,n.sunShadowMatrix.length=y,n.sunShadowCascade.length=y,n.directionalShadow.length=C,n.directionalShadowMap.length=C,n.directionalShadowMatrix.length=C,n.pointShadow.length=M,n.pointShadowMap.length=M,n.pointShadowMatrix.length=M,n.spotShadow.length=m,n.spotShadowMap.length=m,n.spotLightMatrix.length=m+E-w,n.spotLightMap.length=E,n.numSpotLightShadowsWithMaps=w,R.sunLength=f,R.directionalLength=g,R.pointLength=p,R.spotLength=v,R.rectAreaLength=b,R.hemiLength=S,R.numSunShadows=_,R.numDirectionalShadows=C,R.numPointShadows=M,R.numSpotShadows=m,R.numSpotMaps=E,n.version=Lg++)}function l(c,u){let h=0,d=0,f=0,_=0,y=0,g=0,p=u.matrixWorldInverse;for(let v=0,b=c.length;v<b;v++){let S=c[v];if(S.isSunLight){let C=n.sun[h];C.direction.setFromMatrixPosition(S.matrixWorld),C.direction.transformDirection(p),h++}else if(S.isDirectionalLight){let C=n.directional[d];C.direction.setFromMatrixPosition(S.matrixWorld),r.setFromMatrixPosition(S.target.matrixWorld),C.direction.sub(r),C.direction.transformDirection(p),d++}else if(S.isSpotLight){let C=n.spot[_];C.position.setFromMatrixPosition(S.matrixWorld),C.position.applyMatrix4(p),C.direction.setFromMatrixPosition(S.matrixWorld),r.setFromMatrixPosition(S.target.matrixWorld),C.direction.sub(r),C.direction.transformDirection(p),_++}else if(S.isRectAreaLight){let C=n.rectArea[y];C.position.setFromMatrixPosition(S.matrixWorld),C.position.applyMatrix4(p),a.identity(),s.copy(S.matrixWorld),s.premultiply(p),a.extractRotation(s),C.halfWidth.set(S.width*.5,0,0),C.halfHeight.set(0,S.height*.5,0),C.halfWidth.applyMatrix4(a),C.halfHeight.applyMatrix4(a),y++}else if(S.isPointLight){let C=n.point[f];C.position.setFromMatrixPosition(S.matrixWorld),C.position.applyMatrix4(p),f++}else if(S.isHemisphereLight){let C=n.hemi[g];C.direction.setFromMatrixPosition(S.matrixWorld),C.direction.transformDirection(p),g++}}}return{setup:o,setupView:l,state:n}}function Su(i){let e=new Dg(i),t=[],n=[],r=[];function s(h){u.camera=h,t.length=0,n.length=0,r.length=0}function a(h){h.isLightProbeGrid?r.push(h):t.push(h)}function o(h){n.push(h)}function l(){e.setup(t),r.sort((h,d)=>h.priority-d.priority||h.id-d.id)}function c(h){e.setupView(t,h)}let u={lightsArray:t,shadowsArray:n,lightProbeGridArray:r,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:s,state:u,setupLights:l,setupLightsView:c,pushLight:a,pushShadow:o}}function Ug(i){let e=new WeakMap;function t(r,s=0){let a=e.get(r),o;return a===void 0?(o=new Su(i),e.set(r,[o])):s>=a.length?(o=new Su(i),a.push(o)):o=a[s],o}function n(){e=new WeakMap}return{get:t,dispose:n}}function kg(i,e,t){let n=new Ci,r=new Oe,s=new Oe,a=new It,o=new Ya,l=new Za,c={},u=t.maxTextureSize,h={[Fi]:Qt,[Qt]:Fi,[si]:si},d=new Sn({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new Oe},radius:{value:4}},vertexShader:Fg,fragmentShader:Og}),f=d.clone();f.defines.HORIZONTAL_PASS=1;let _=new cn;_.setAttribute("position",new pn(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let y=new et(_,d),g=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Ir;let p=this.type;this.render=function(M,m,E){if(g.enabled===!1||g.autoUpdate===!1&&g.needsUpdate===!1||M.length===0)return;this.type===oo&&(ot("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=Ir);let w=i.getRenderTarget(),R=i.getActiveCubeFace(),D=i.getActiveMipmapLevel(),k=i.state;k.setBlending(ts),k.buffers.depth.getReversed()===!0?k.buffers.color.setClear(0,0,0,0):k.buffers.color.setClear(1,1,1,1),k.buffers.depth.setTest(!0),k.setScissorTest(!1);let N=p!==this.type;N&&m.traverse(function(H){H.material&&(Array.isArray(H.material)?H.material.forEach(L=>L.needsUpdate=!0):H.material.needsUpdate=!0)});for(let H=0,L=M.length;H<L;H++){let K=M[H],O=K.shadow;if(O===void 0){ot("WebGLShadowMap:",K,"has no shadow.");continue}if(O.autoUpdate===!1&&O.needsUpdate===!1)continue;r.copy(O.mapSize);let X=O.getFrameExtents();r.multiply(X),s.copy(O.mapSize),(r.x>u||r.y>u)&&(r.x>u&&(s.x=Math.floor(u/X.x),r.x=s.x*X.x,O.mapSize.x=s.x),r.y>u&&(s.y=Math.floor(u/X.y),r.y=s.y*X.y,O.mapSize.y=s.y));let J=i.state.buffers.depth.getReversed();if(O.camera._reversedDepth=J,O.map===null||N===!0){if(O.map!==null&&(O.map.depthTexture!==null&&(O.map.depthTexture.dispose(),O.map.depthTexture=null),O.map.dispose()),this.type===Ls){if(K.isPointLight){ot("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}O.map=new An(r.x,r.y,{format:Bi,type:Xn,minFilter:mn,magFilter:mn,generateMipmaps:!1}),O.map.texture.name=K.name+".shadowMap",O.map.depthTexture=new _i(r.x,r.y,Pn),O.map.depthTexture.name=K.name+".shadowMapDepth",O.map.depthTexture.format=ei,O.map.depthTexture.compareFunction=null,O.map.depthTexture.minFilter=kt,O.map.depthTexture.magFilter=kt}else K.isPointLight?(O.map=new Vr(r.x),O.map.depthTexture=new dr(r.x,Wn)):(O.map=new An(r.x,r.y),O.map.depthTexture=new _i(r.x,r.y,Wn)),O.map.depthTexture.name=K.name+".shadowMap",O.map.depthTexture.format=ei,this.type===Ir?(O.map.depthTexture.compareFunction=J?lc:oc,O.map.depthTexture.minFilter=mn,O.map.depthTexture.magFilter=mn):(O.map.depthTexture.compareFunction=null,O.map.depthTexture.minFilter=kt,O.map.depthTexture.magFilter=kt);O.camera.updateProjectionMatrix()}O.map.isWebGLCubeRenderTarget!==!0&&(O.map.width!==r.x||O.map.height!==r.y)&&O.map.setSize(r.x,r.y);let pe=O.map.isWebGLCubeRenderTarget?6:O.getViewportCount();K.isPointLight!==!0&&O.updateMatrices(K,E);let he=(O.camera.layers.mask&4294967294)!==0?O.camera.layers:E.layers;for(let Ie=0;Ie<pe;Ie++){let Le=O.getCamera(Ie);if(K.isPointLight){let $=O.camera,xe=O.matrix,me=K.distance||$.far;me!==$.far&&($.far=me,$.updateProjectionMatrix()),Gr.setFromMatrixPosition(K.matrixWorld),$.position.copy(Gr),Mc.copy($.position),Mc.add(Bg[Ie]),$.up.copy(zg[Ie]),$.lookAt(Mc),$.updateMatrixWorld(),xe.makeTranslation(-Gr.x,-Gr.y,-Gr.z),bu.multiplyMatrices($.projectionMatrix,$.matrixWorldInverse),O._frustum.setFromProjectionMatrix(bu,$.coordinateSystem,$.reversedDepth)}if(O.map.isWebGLCubeRenderTarget)i.setRenderTarget(O.map,Ie),i.clear();else{Ie===0&&(i.setRenderTarget(O.map),i.clear());let $=O.getViewport(Ie);a.set(s.x*$.x,s.y*$.y,s.x*$.z,s.y*$.w),k.viewport(a)}n=O.getFrustum(Ie),S(m,E,Le,K,he,this.type)}O.isPointLightShadow!==!0&&this.type===Ls&&v(O,E),O.needsUpdate=!1}p=this.type,g.needsUpdate=!1,i.setRenderTarget(w,R,D)};function v(M,m){let E=e.update(y);d.defines.VSM_SAMPLES!==M.blurSamples&&(d.defines.VSM_SAMPLES=M.blurSamples,f.defines.VSM_SAMPLES=M.blurSamples,d.needsUpdate=!0,f.needsUpdate=!0),M.mapPass===null?M.mapPass=new An(r.x,r.y,{format:Bi,type:Xn}):(M.mapPass.width!==M.map.width||M.mapPass.height!==M.map.height)&&M.mapPass.setSize(M.map.width,M.map.height),d.uniforms.shadow_pass.value=M.map.depthTexture,d.uniforms.resolution.value.set(M.map.width,M.map.height),d.uniforms.radius.value=M.radius,i.setRenderTarget(M.mapPass),i.clear(),i.renderBufferDirect(m,null,E,d,y,null),f.uniforms.shadow_pass.value=M.mapPass.texture,f.uniforms.resolution.value.set(M.map.width,M.map.height),f.uniforms.radius.value=M.radius,i.setRenderTarget(M.map),i.clear(),i.renderBufferDirect(m,null,E,f,y,null)}function b(M,m,E,w){let R=null,D=E.isPointLight===!0?M.customDistanceMaterial:M.customDepthMaterial;if(D!==void 0)R=D;else if(R=E.isPointLight===!0?l:o,i.localClippingEnabled&&m.clipShadows===!0&&Array.isArray(m.clippingPlanes)&&m.clippingPlanes.length!==0||m.displacementMap&&m.displacementScale!==0||m.alphaMap&&m.alphaTest>0||m.map&&m.alphaTest>0||m.alphaToCoverage===!0){let k=R.uuid,N=m.uuid,H=c[k];H===void 0&&(H={},c[k]=H);let L=H[N];L===void 0&&(L=R.clone(),H[N]=L,m.addEventListener("dispose",C)),R=L}if(R.visible=m.visible,R.wireframe=m.wireframe,w===Ls?R.side=m.shadowSide!==null?m.shadowSide:m.side:R.side=m.shadowSide!==null?m.shadowSide:h[m.side],R.alphaMap=m.alphaMap,R.alphaTest=m.alphaToCoverage===!0?.5:m.alphaTest,R.map=m.map,R.clipShadows=m.clipShadows,R.clippingPlanes=m.clippingPlanes,R.clipIntersection=m.clipIntersection,R.displacementMap=m.displacementMap,R.displacementScale=m.displacementScale,R.displacementBias=m.displacementBias,R.wireframeLinewidth=m.wireframeLinewidth,R.linewidth=m.linewidth,E.isPointLight===!0&&R.isMeshDistanceMaterial===!0){let k=i.properties.get(R);k.light=E}return R}function S(M,m,E,w,R,D){if(M.visible===!1)return;if(M.layers.test(R)&&(M.isMesh||M.isLine||M.isPoints)&&(M.castShadow||M.receiveShadow&&D===Ls)&&(!M.frustumCulled||M.intersectsFrustum(n))){M.modelViewMatrix.multiplyMatrices(E.matrixWorldInverse,M.matrixWorld);let H=e.update(M),L=M.material;if(Array.isArray(L)){let K=H.groups;for(let O=0,X=K.length;O<X;O++){let J=K[O],pe=L[J.materialIndex];if(pe&&pe.visible){let he=b(M,pe,w,D);M.onBeforeShadow(i,M,m,E,H,he,J),i.renderBufferDirect(E,null,H,he,M,J),M.onAfterShadow(i,M,m,E,H,he,J)}}}else if(L.visible){let K=b(M,L,w,D);M.onBeforeShadow(i,M,m,E,H,K,null),i.renderBufferDirect(E,null,H,K,M,null),M.onAfterShadow(i,M,m,E,H,K,null)}}let N=M.children;for(let H=0,L=N.length;H<L;H++)S(N[H],m,E,w,R,D)}function C(M){M.target.removeEventListener("dispose",C);for(let E in c){let w=c[E],R=M.target.uuid;R in w&&(w[R].dispose(),delete w[R])}}}function Gg(i,e){function t(){let U=!1,ne=new It,Ee=null,Se=new It(0,0,0,0);return{setMask:function(Ue){Ee!==Ue&&!U&&(i.colorMask(Ue,Ue,Ue,Ue),Ee=Ue)},setLocked:function(Ue){U=Ue},setClear:function(Ue,ze,Qe,be,nt){nt===!0&&(Ue*=be,ze*=be,Qe*=be),ne.set(Ue,ze,Qe,be),Se.equals(ne)===!1&&(i.clearColor(Ue,ze,Qe,be),Se.copy(ne))},reset:function(){U=!1,Ee=null,Se.set(-1,0,0,0)}}}function n(){let U=!1,ne=!1,Ee=null,Se=null,Ue=null;return{setReversed:function(ze){if(ne!==ze){let Qe=e.get("EXT_clip_control");ze?Qe.clipControlEXT(Qe.LOWER_LEFT_EXT,Qe.ZERO_TO_ONE_EXT):Qe.clipControlEXT(Qe.LOWER_LEFT_EXT,Qe.NEGATIVE_ONE_TO_ONE_EXT),ne=ze;let be=Ue;Ue=null,this.setClear(be)}},getReversed:function(){return ne},setTest:function(ze){ze?W(i.DEPTH_TEST):Ze(i.DEPTH_TEST)},setMask:function(ze){Ee!==ze&&!U&&(i.depthMask(ze),Ee=ze)},setFunc:function(ze){if(ne&&(ze=Zh[ze]),Se!==ze){switch(ze){case Ta:i.depthFunc(i.NEVER);break;case wa:i.depthFunc(i.ALWAYS);break;case Aa:i.depthFunc(i.LESS);break;case Ms:i.depthFunc(i.LEQUAL);break;case Ra:i.depthFunc(i.EQUAL);break;case Ca:i.depthFunc(i.GEQUAL);break;case Ia:i.depthFunc(i.GREATER);break;case Pa:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}Se=ze}},setLocked:function(ze){U=ze},setClear:function(ze){Ue!==ze&&(Ue=ze,ne&&(ze=1-ze),i.clearDepth(ze))},reset:function(){U=!1,Ee=null,Se=null,Ue=null,ne=!1}}}function r(){let U=!1,ne=null,Ee=null,Se=null,Ue=null,ze=null,Qe=null,be=null,nt=null;return{setTest:function(Xe){U||(Xe?W(i.STENCIL_TEST):Ze(i.STENCIL_TEST))},setMask:function(Xe){ne!==Xe&&!U&&(i.stencilMask(Xe),ne=Xe)},setFunc:function(Xe,De,st){(Ee!==Xe||Se!==De||Ue!==st)&&(i.stencilFunc(Xe,De,st),Ee=Xe,Se=De,Ue=st)},setOp:function(Xe,De,st){(ze!==Xe||Qe!==De||be!==st)&&(i.stencilOp(Xe,De,st),ze=Xe,Qe=De,be=st)},setLocked:function(Xe){U=Xe},setClear:function(Xe){nt!==Xe&&(i.clearStencil(Xe),nt=Xe)},reset:function(){U=!1,ne=null,Ee=null,Se=null,Ue=null,ze=null,Qe=null,be=null,nt=null}}}let s=new t,a=new n,o=new r,l={},c=new WeakMap,u={},h={},d={},f=new WeakMap,_=[],y=null,g=!1,p=null,v=null,b=null,S=null,C=null,M=null,m=null,E=new it(0,0,0),w=0,R=!1,D=null,k=null,N=null,H=null,L=null,K=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),O=!1,X=0,J=i.getParameter(i.VERSION);J.indexOf("WebGL")!==-1?(X=parseFloat(/^WebGL (\d)/.exec(J)[1]),O=X>=1):J.indexOf("OpenGL ES")!==-1&&(X=parseFloat(/^OpenGL ES (\d)/.exec(J)[1]),O=X>=2);let pe=null,he={},Ie=i.getParameter(i.SCISSOR_BOX),Le=i.getParameter(i.VIEWPORT),$=new It().fromArray(Ie),xe=new It().fromArray(Le);function me(U,ne,Ee,Se){let Ue=new Uint8Array(4),ze=i.createTexture();i.bindTexture(U,ze),i.texParameteri(U,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(U,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Qe=0;Qe<Ee;Qe++)U===i.TEXTURE_3D||U===i.TEXTURE_2D_ARRAY?i.texImage3D(ne,0,i.RGBA,1,1,Se,0,i.RGBA,i.UNSIGNED_BYTE,Ue):i.texImage2D(ne+Qe,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,Ue);return ze}let ke={};ke[i.TEXTURE_2D]=me(i.TEXTURE_2D,i.TEXTURE_2D,1),ke[i.TEXTURE_CUBE_MAP]=me(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),ke[i.TEXTURE_2D_ARRAY]=me(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),ke[i.TEXTURE_3D]=me(i.TEXTURE_3D,i.TEXTURE_3D,1,1),s.setClear(0,0,0,1),a.setClear(1),o.setClear(0),W(i.DEPTH_TEST),a.setFunc(Ms),I(!1),q(Gl),W(i.CULL_FACE),Re(ts);function W(U){u[U]!==!0&&(i.enable(U),u[U]=!0)}function Ze(U){u[U]!==!1&&(i.disable(U),u[U]=!1)}function re(U,ne){return U===i.FRAMEBUFFER?d[i.DRAW_FRAMEBUFFER]===ne&&d[i.READ_FRAMEBUFFER]===ne?!1:(i.bindFramebuffer(i.FRAMEBUFFER,ne),d[i.DRAW_FRAMEBUFFER]=ne,d[i.READ_FRAMEBUFFER]=ne,!0):d[U]===ne?!1:(i.bindFramebuffer(U,ne),d[U]=ne,!0)}function Q(U){return U===i.FRAMEBUFFER&&(U=i.DRAW_FRAMEBUFFER),d[U]||null}function Pe(U,ne){let Ee=_,Se=!1;if(U){Ee=f.get(ne),Ee===void 0&&(Ee=[],f.set(ne,Ee));let Ue=U.textures;if(Ee.length!==Ue.length||Ee[0]!==i.COLOR_ATTACHMENT0){for(let ze=0,Qe=Ue.length;ze<Qe;ze++)Ee[ze]=i.COLOR_ATTACHMENT0+ze;Ee.length=Ue.length,Se=!0}}else Ee[0]!==i.BACK&&(Ee[0]=i.BACK,Se=!0);Se&&i.drawBuffers(Ee)}function we(U){return y!==U?(i.useProgram(U),y=U,!0):!1}let ae={[ns]:i.FUNC_ADD,[gh]:i.FUNC_SUBTRACT,[_h]:i.FUNC_REVERSE_SUBTRACT};ae[xh]=i.MIN,ae[vh]=i.MAX;let Ae={[yh]:i.ZERO,[Mh]:i.ONE,[Sh]:i.SRC_COLOR,[Xl]:i.SRC_ALPHA,[Rh]:i.SRC_ALPHA_SATURATE,[wh]:i.DST_COLOR,[Eh]:i.DST_ALPHA,[bh]:i.ONE_MINUS_SRC_COLOR,[ql]:i.ONE_MINUS_SRC_ALPHA,[Ah]:i.ONE_MINUS_DST_COLOR,[Th]:i.ONE_MINUS_DST_ALPHA,[Ch]:i.CONSTANT_COLOR,[Ih]:i.ONE_MINUS_CONSTANT_COLOR,[Ph]:i.CONSTANT_ALPHA,[Lh]:i.ONE_MINUS_CONSTANT_ALPHA};function Re(U,ne,Ee,Se,Ue,ze,Qe,be,nt,Xe){if(U===ts){g===!0&&(Ze(i.BLEND),g=!1);return}if(g===!1&&(W(i.BLEND),g=!0),U!==mh){if(U!==p||Xe!==R){if((v!==ns||C!==ns)&&(i.blendEquation(i.FUNC_ADD),v=ns,C=ns),Xe)switch(U){case Ns:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case Hl:i.blendFunc(i.ONE,i.ONE);break;case Vl:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case Wl:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:rt("WebGLState: Invalid blending: ",U);break}else switch(U){case Ns:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case Hl:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case Vl:rt("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case Wl:rt("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:rt("WebGLState: Invalid blending: ",U);break}b=null,S=null,M=null,m=null,E.set(0,0,0),w=0,p=U,R=Xe}return}Ue=Ue||ne,ze=ze||Ee,Qe=Qe||Se,(ne!==v||Ue!==C)&&(i.blendEquationSeparate(ae[ne],ae[Ue]),v=ne,C=Ue),(Ee!==b||Se!==S||ze!==M||Qe!==m)&&(i.blendFuncSeparate(Ae[Ee],Ae[Se],Ae[ze],Ae[Qe]),b=Ee,S=Se,M=ze,m=Qe),(be.equals(E)===!1||nt!==w)&&(i.blendColor(be.r,be.g,be.b,nt),E.copy(be),w=nt),p=U,R=!1}function Ve(U,ne){U.side===si?Ze(i.CULL_FACE):W(i.CULL_FACE);let Ee=U.side===Qt;ne&&(Ee=!Ee),I(Ee),U.blending===Ns&&U.transparent===!1?Re(ts):Re(U.blending,U.blendEquation,U.blendSrc,U.blendDst,U.blendEquationAlpha,U.blendSrcAlpha,U.blendDstAlpha,U.blendColor,U.blendAlpha,U.premultipliedAlpha),a.setFunc(U.depthFunc),a.setTest(U.depthTest),a.setMask(U.depthWrite),s.setMask(U.colorWrite);let Se=U.stencilWrite;o.setTest(Se),Se&&(o.setMask(U.stencilWriteMask),o.setFunc(U.stencilFunc,U.stencilRef,U.stencilFuncMask),o.setOp(U.stencilFail,U.stencilZFail,U.stencilZPass)),Z(U.polygonOffset,U.polygonOffsetFactor,U.polygonOffsetUnits),U.alphaToCoverage===!0?W(i.SAMPLE_ALPHA_TO_COVERAGE):Ze(i.SAMPLE_ALPHA_TO_COVERAGE)}function I(U){D!==U&&(U?i.frontFace(i.CW):i.frontFace(i.CCW),D=U)}function q(U){U!==fh?(W(i.CULL_FACE),U!==k&&(U===Gl?i.cullFace(i.BACK):U===ph?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):Ze(i.CULL_FACE),k=U}function Y(U){U!==N&&(O&&i.lineWidth(U),N=U)}function Z(U,ne,Ee){U?(W(i.POLYGON_OFFSET_FILL),(H!==ne||L!==Ee)&&(H=ne,L=Ee,a.getReversed()&&(ne=-ne,Ee=-Ee),i.polygonOffset(ne,Ee))):Ze(i.POLYGON_OFFSET_FILL)}function V(U){U?W(i.SCISSOR_TEST):Ze(i.SCISSOR_TEST)}function fe(U){U===void 0&&(U=i.TEXTURE0+K-1),pe!==U&&(i.activeTexture(U),pe=U)}function P(U,ne,Ee){Ee===void 0&&(pe===null?Ee=i.TEXTURE0+K-1:Ee=pe);let Se=he[Ee];Se===void 0&&(Se={type:void 0,texture:void 0},he[Ee]=Se),(Se.type!==U||Se.texture!==ne)&&(pe!==Ee&&(i.activeTexture(Ee),pe=Ee),i.bindTexture(U,ne||ke[U]),Se.type=U,Se.texture=ne)}function de(){let U=he[pe];U!==void 0&&U.type!==void 0&&(i.bindTexture(U.type,null),U.type=void 0,U.texture=void 0)}function ve(){try{i.compressedTexImage2D(...arguments)}catch(U){rt("WebGLState:",U)}}function ye(){try{i.compressedTexImage3D(...arguments)}catch(U){rt("WebGLState:",U)}}function ge(){try{i.texSubImage2D(...arguments)}catch(U){rt("WebGLState:",U)}}function We(){try{i.texSubImage3D(...arguments)}catch(U){rt("WebGLState:",U)}}function Me(){try{i.compressedTexSubImage2D(...arguments)}catch(U){rt("WebGLState:",U)}}function Ne(){try{i.compressedTexSubImage3D(...arguments)}catch(U){rt("WebGLState:",U)}}function A(){try{i.texStorage2D(...arguments)}catch(U){rt("WebGLState:",U)}}function x(){try{i.texStorage3D(...arguments)}catch(U){rt("WebGLState:",U)}}function G(){try{i.texImage2D(...arguments)}catch(U){rt("WebGLState:",U)}}function ue(){try{i.texImage3D(...arguments)}catch(U){rt("WebGLState:",U)}}function oe(U){return h[U]!==void 0?h[U]:i.getParameter(U)}function _e(U,ne){h[U]!==ne&&(i.pixelStorei(U,ne),h[U]=ne)}function Te(U){$.equals(U)===!1&&(i.scissor(U.x,U.y,U.z,U.w),$.copy(U))}function se(U){xe.equals(U)===!1&&(i.viewport(U.x,U.y,U.z,U.w),xe.copy(U))}function ie(U,ne){let Ee=c.get(ne);Ee===void 0&&(Ee=new WeakMap,c.set(ne,Ee));let Se=Ee.get(U);Se===void 0&&(Se=i.getUniformBlockIndex(ne,U.name),i.uniformBlockBinding(ne,Se,Se),Ee.set(U,Se))}function le(U,ne,Ee){let Ue=c.get(ne).get(U);l[Ue]!==Ee&&(i.bindBufferBase(i.UNIFORM_BUFFER,Ue,Ee),l[Ue]=Ee)}function Be(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),a.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),u={},h={},pe=null,he={},d={},l={},f=new WeakMap,_=[],y=null,g=!1,p=null,v=null,b=null,S=null,C=null,M=null,m=null,E=new it(0,0,0),w=0,R=!1,D=null,k=null,N=null,H=null,L=null,$.set(0,0,i.canvas.width,i.canvas.height),xe.set(0,0,i.canvas.width,i.canvas.height),s.reset(),a.reset(),o.reset()}return{buffers:{color:s,depth:a,stencil:o},enable:W,disable:Ze,bindFramebuffer:re,getBoundFramebuffer:Q,drawBuffers:Pe,useProgram:we,setBlending:Re,setMaterial:Ve,setFlipSided:I,setCullFace:q,setLineWidth:Y,setPolygonOffset:Z,setScissorTest:V,activeTexture:fe,bindTexture:P,unbindTexture:de,compressedTexImage2D:ve,compressedTexImage3D:ye,texImage2D:G,texImage3D:ue,pixelStorei:_e,getParameter:oe,updateUBOMapping:ie,uniformBlockBinding:le,texStorage2D:A,texStorage3D:x,texSubImage2D:ge,texSubImage3D:We,compressedTexSubImage2D:Me,compressedTexSubImage3D:Ne,scissor:Te,viewport:se,reset:Be}}function Hg(i,e,t,n,r,s,a){let o=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,l=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),c=new Oe,u=new WeakMap,h=new Set,d,f=new WeakMap,_=new Set,y=new FinalizationRegistry(A=>_.delete(A)),g=!1;try{g=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function p(A,x){return g?new OffscreenCanvas(A,x):nr("canvas")}function v(A,x,G){let ue=1,oe=Ne(A);if((oe.width>G||oe.height>G)&&(ue=G/Math.max(oe.width,oe.height)),ue<1)if(typeof HTMLImageElement<"u"&&A instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&A instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&A instanceof ImageBitmap||typeof VideoFrame<"u"&&A instanceof VideoFrame){let _e=Math.floor(ue*oe.width),Te=Math.floor(ue*oe.height);d===void 0&&(d=p(_e,Te));let se=x?p(_e,Te):d;return se.width=_e,se.height=Te,se.getContext("2d").drawImage(A,0,0,_e,Te),ot("WebGLRenderer: Texture has been resized from ("+oe.width+"x"+oe.height+") to ("+_e+"x"+Te+")."),se}else return"data"in A&&ot("WebGLRenderer: Image in DataTexture is too big ("+oe.width+"x"+oe.height+")."),A;return A}function b(A){return A.type===Pn&&(e.has("OES_texture_float_linear")===!1||e.has("EXT_color_buffer_float")===!1)?!1:A.generateMipmaps}function S(A){i.generateMipmap(A)}function C(A){return A.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:A.isWebGL3DRenderTarget?i.TEXTURE_3D:A.isWebGLArrayRenderTarget||A.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function M(A,x,G,ue,oe,_e=!1){if(A!==null){if(i[A]!==void 0)return i[A];ot("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+A+"'")}let Te;ue&&(Te=e.get("EXT_texture_norm16"),Te||ot("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let se=x;if(x===i.RED&&(G===i.FLOAT&&(se=i.R32F),G===i.HALF_FLOAT&&(se=i.R16F),G===i.UNSIGNED_BYTE&&(se=i.R8),G===i.UNSIGNED_SHORT&&Te&&(se=Te.R16_EXT),G===i.SHORT&&Te&&(se=Te.R16_SNORM_EXT)),x===i.RED_INTEGER&&(G===i.UNSIGNED_BYTE&&(se=i.R8UI),G===i.UNSIGNED_SHORT&&(se=i.R16UI),G===i.UNSIGNED_INT&&(se=i.R32UI),G===i.BYTE&&(se=i.R8I),G===i.SHORT&&(se=i.R16I),G===i.INT&&(se=i.R32I)),x===i.RG&&(G===i.FLOAT&&(se=i.RG32F),G===i.HALF_FLOAT&&(se=i.RG16F),G===i.UNSIGNED_BYTE&&(se=i.RG8),G===i.UNSIGNED_SHORT&&Te&&(se=Te.RG16_EXT),G===i.SHORT&&Te&&(se=Te.RG16_SNORM_EXT)),x===i.RG_INTEGER&&(G===i.UNSIGNED_BYTE&&(se=i.RG8UI),G===i.UNSIGNED_SHORT&&(se=i.RG16UI),G===i.UNSIGNED_INT&&(se=i.RG32UI),G===i.BYTE&&(se=i.RG8I),G===i.SHORT&&(se=i.RG16I),G===i.INT&&(se=i.RG32I)),x===i.RGB_INTEGER&&(G===i.UNSIGNED_BYTE&&(se=i.RGB8UI),G===i.UNSIGNED_SHORT&&(se=i.RGB16UI),G===i.UNSIGNED_INT&&(se=i.RGB32UI),G===i.BYTE&&(se=i.RGB8I),G===i.SHORT&&(se=i.RGB16I),G===i.INT&&(se=i.RGB32I)),x===i.RGBA_INTEGER&&(G===i.UNSIGNED_BYTE&&(se=i.RGBA8UI),G===i.UNSIGNED_SHORT&&(se=i.RGBA16UI),G===i.UNSIGNED_INT&&(se=i.RGBA32UI),G===i.BYTE&&(se=i.RGBA8I),G===i.SHORT&&(se=i.RGBA16I),G===i.INT&&(se=i.RGBA32I)),x===i.RGB&&(G===i.UNSIGNED_SHORT&&Te&&(se=Te.RGB16_EXT),G===i.SHORT&&Te&&(se=Te.RGB16_SNORM_EXT),G===i.UNSIGNED_INT_5_9_9_9_REV&&(se=i.RGB9_E5),G===i.UNSIGNED_INT_10F_11F_11F_REV&&(se=i.R11F_G11F_B10F)),x===i.RGBA){let ie=_e?tr:yt.getTransfer(oe);G===i.FLOAT&&(se=i.RGBA32F),G===i.HALF_FLOAT&&(se=i.RGBA16F),G===i.UNSIGNED_BYTE&&(se=ie===Rt?i.SRGB8_ALPHA8:i.RGBA8),G===i.UNSIGNED_SHORT&&Te&&(se=Te.RGBA16_EXT),G===i.SHORT&&Te&&(se=Te.RGBA16_SNORM_EXT),G===i.UNSIGNED_SHORT_4_4_4_4&&(se=i.RGBA4),G===i.UNSIGNED_SHORT_5_5_5_1&&(se=i.RGB5_A1)}return(se===i.R16F||se===i.R32F||se===i.RG16F||se===i.RG32F||se===i.RGBA16F||se===i.RGBA32F)&&e.get("EXT_color_buffer_float"),se}function m(A,x){let G;return A?x===null||x===Wn||x===is?G=i.DEPTH24_STENCIL8:x===Pn?G=i.DEPTH32F_STENCIL8:x===Ds&&(G=i.DEPTH24_STENCIL8,ot("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):x===null||x===Wn||x===is?G=i.DEPTH_COMPONENT24:x===Pn?G=i.DEPTH_COMPONENT32F:x===Ds&&(G=i.DEPTH_COMPONENT16),G}function E(A,x){return b(A)===!0||A.isFramebufferTexture&&A.minFilter!==kt&&A.minFilter!==mn?Math.log2(Math.max(x.width,x.height))+1:A.mipmaps.length>0?A.mipmaps.length:A.isCompressedTexture&&Array.isArray(A.image)?x.mipmaps.length:1}function w(A){let x=new WeakRef(A);n.get(A).__ref=x,_.add(x),y.register(A,x,x)}function R(A){let x=n.get(A).__ref;x!==void 0&&(_.delete(x),y.unregister(x))}function D(A){N(A.target)}function k(A){H(A.target)}function N(A){A.removeEventListener("dispose",D),R(A),K(A),A.isVideoTexture&&u.delete(A),A.isHTMLTexture&&h.delete(A)}function H(A){A.removeEventListener("dispose",k),R(A),X(A)}function L(){for(let A of _){let x=A.deref();x!==void 0&&(x.isRenderTarget===!0?H(x):N(x))}_.clear(),h.clear()}function K(A){let x=n.get(A);if(x.__webglInit===void 0)return;let G=A.source,ue=f.get(G);if(ue){let oe=ue[x.__cacheKey];oe.usedTimes--,oe.usedTimes===0&&O(A),Object.keys(ue).length===0&&f.delete(G)}n.remove(A)}function O(A){let x=n.get(A);i.deleteTexture(x.__webglTexture);let G=A.source,ue=f.get(G);delete ue[x.__cacheKey],a.memory.textures--}function X(A){let x=n.get(A);x.__depthDisposeCallback&&x.__depthDisposeCallback();let G=A.depthTexture;if(G&&G.renderTarget===A&&N(G),A.isWebGLCubeRenderTarget)for(let oe=0;oe<6;oe++){if(Array.isArray(x.__webglFramebuffer[oe]))for(let _e=0;_e<x.__webglFramebuffer[oe].length;_e++)i.deleteFramebuffer(x.__webglFramebuffer[oe][_e]);else i.deleteFramebuffer(x.__webglFramebuffer[oe]);x.__webglDepthbuffer&&i.deleteRenderbuffer(x.__webglDepthbuffer[oe])}else{if(Array.isArray(x.__webglFramebuffer))for(let oe=0;oe<x.__webglFramebuffer.length;oe++)i.deleteFramebuffer(x.__webglFramebuffer[oe]);else i.deleteFramebuffer(x.__webglFramebuffer);if(x.__webglDepthbuffer&&i.deleteRenderbuffer(x.__webglDepthbuffer),x.__webglMultisampledFramebuffer&&i.deleteFramebuffer(x.__webglMultisampledFramebuffer),x.__webglColorRenderbuffer)for(let oe=0;oe<x.__webglColorRenderbuffer.length;oe++)x.__webglColorRenderbuffer[oe]&&i.deleteRenderbuffer(x.__webglColorRenderbuffer[oe]);x.__webglDepthRenderbuffer&&i.deleteRenderbuffer(x.__webglDepthRenderbuffer)}let ue=A.textures;for(let oe=0,_e=ue.length;oe<_e;oe++){let Te=n.get(ue[oe]);Te.__webglTexture&&(i.deleteTexture(Te.__webglTexture),a.memory.textures--),n.remove(ue[oe])}n.remove(A)}let J=0;function pe(){J=0}function he(){return J}function Ie(A){J=A}function Le(){let A=J;return A>=r.maxTextures&&ot("WebGLTextures: Trying to use "+(A+1)+" texture units while this GPU supports only "+r.maxTextures),J+=1,A}function $(A){let x=[];return x.push(A.wrapS),x.push(A.wrapT),x.push(A.wrapR||0),x.push(A.magFilter),x.push(A.minFilter),x.push(A.anisotropy),x.push(A.internalFormat),x.push(A.format),x.push(A.type),x.push(A.generateMipmaps),x.push(A.mipmapsAutoUpdate),x.push(A.premultiplyAlpha),x.push(A.flipY),x.push(A.unpackAlignment),x.push(A.colorSpace),x.join()}function xe(A,x){let G=n.get(A);if(A.isVideoTexture&&We(A),A.isRenderTargetTexture===!1&&A.isExternalTexture!==!0&&A.version>0&&G.__version!==A.version){let ue=A.image;if(ue===null)ot("WebGLRenderer: Texture marked for update but no image data found.");else if(ue.complete===!1)ot("WebGLRenderer: Texture marked for update but image is incomplete");else{Re(G,A,x);return}}else A.isExternalTexture&&(G.__webglTexture=A.sourceTexture?A.sourceTexture:null);t.bindTexture(i.TEXTURE_2D,G.__webglTexture,i.TEXTURE0+x)}function me(A,x){let G=n.get(A);if(A.isRenderTargetTexture===!1&&A.version>0&&G.__version!==A.version){Re(G,A,x);return}else A.isExternalTexture&&(G.__webglTexture=A.sourceTexture?A.sourceTexture:null);t.bindTexture(i.TEXTURE_2D_ARRAY,G.__webglTexture,i.TEXTURE0+x)}function ke(A,x){let G=n.get(A);if(A.isRenderTargetTexture===!1&&A.version>0&&G.__version!==A.version){Re(G,A,x);return}t.bindTexture(i.TEXTURE_3D,G.__webglTexture,i.TEXTURE0+x)}function W(A,x){let G=n.get(A);if(A.version>0&&G.__version!==A.version){Ve(G,A,x);return}t.bindTexture(i.TEXTURE_CUBE_MAP,G.__webglTexture,i.TEXTURE0+x)}let Ze={[Ss]:i.REPEAT,[jn]:i.CLAMP_TO_EDGE,[La]:i.MIRRORED_REPEAT},re={[kt]:i.NEAREST,[co]:i.NEAREST_MIPMAP_NEAREST,[ec]:i.NEAREST_MIPMAP_LINEAR,[mn]:i.LINEAR,[Uh]:i.LINEAR_MIPMAP_NEAREST,[yi]:i.LINEAR_MIPMAP_LINEAR},Q={[zh]:i.NEVER,[cc]:i.ALWAYS,[kh]:i.LESS,[oc]:i.LEQUAL,[Gh]:i.EQUAL,[lc]:i.GEQUAL,[Hh]:i.GREATER,[Vh]:i.NOTEQUAL};function Pe(A,x){let G=x.magFilter,ue=x.minFilter;if(x.type===Pn&&x.format!==ei&&x.format!==ai&&e.has("OES_texture_float_linear")===!1&&((G!==kt||ue!==kt&&ue!==co)&&Qn("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),G=kt,ue=ue!==kt&&ue!==mn&&x.mipmaps.length>0?co:kt),i.texParameteri(A,i.TEXTURE_WRAP_S,Ze[x.wrapS]),i.texParameteri(A,i.TEXTURE_WRAP_T,Ze[x.wrapT]),(A===i.TEXTURE_3D||A===i.TEXTURE_2D_ARRAY)&&i.texParameteri(A,i.TEXTURE_WRAP_R,Ze[x.wrapR]),i.texParameteri(A,i.TEXTURE_MAG_FILTER,re[G]),i.texParameteri(A,i.TEXTURE_MIN_FILTER,re[ue]),x.compareFunction&&(i.texParameteri(A,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(A,i.TEXTURE_COMPARE_FUNC,Q[x.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(x.magFilter===kt||x.minFilter!==ec&&x.minFilter!==yi||x.type===Pn&&e.has("OES_texture_float_linear")===!1)return;if(x.anisotropy>1||n.get(x).__currentAnisotropy){let oe=e.get("EXT_texture_filter_anisotropic");i.texParameterf(A,oe.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(x.anisotropy,r.getMaxAnisotropy())),n.get(x).__currentAnisotropy=x.anisotropy}}}function we(A,x){let G=!1;A.__webglInit===void 0&&(A.__webglInit=!0,x.addEventListener("dispose",D),w(x));let ue=x.source,oe=f.get(ue);oe===void 0&&(oe={},f.set(ue,oe));let _e=$(x);if(_e!==A.__cacheKey){oe[_e]===void 0&&(oe[_e]={texture:i.createTexture(),usedTimes:0},a.memory.textures++,G=!0),oe[_e].usedTimes++;let Te=oe[A.__cacheKey];Te!==void 0&&(oe[A.__cacheKey].usedTimes--,Te.usedTimes===0&&O(x)),A.__cacheKey=_e,A.__webglTexture=oe[_e].texture}return G}function ae(A,x,G){return Math.floor(Math.floor(A/G)/x)}function Ae(A,x,G,ue){let _e=A.updateRanges;if(_e.length===0)t.texSubImage2D(i.TEXTURE_2D,0,0,0,x.width,x.height,G,ue,x.data);else{_e.sort((Be,U)=>Be.start-U.start);let Te=0;for(let Be=1;Be<_e.length;Be++){let U=_e[Te],ne=_e[Be],Ee=U.start+U.count,Se=ae(ne.start,x.width,4),Ue=ae(U.start,x.width,4);ne.start<=Ee+1&&Se===Ue&&ae(ne.start+ne.count-1,x.width,4)===Se?U.count=Math.max(U.count,ne.start+ne.count-U.start):(++Te,_e[Te]=ne)}_e.length=Te+1;let se=t.getParameter(i.UNPACK_ROW_LENGTH),ie=t.getParameter(i.UNPACK_SKIP_PIXELS),le=t.getParameter(i.UNPACK_SKIP_ROWS);t.pixelStorei(i.UNPACK_ROW_LENGTH,x.width);for(let Be=0,U=_e.length;Be<U;Be++){let ne=_e[Be],Ee=Math.floor(ne.start/4),Se=Math.ceil(ne.count/4),Ue=Ee%x.width,ze=Math.floor(Ee/x.width),Qe=Se,be=1;t.pixelStorei(i.UNPACK_SKIP_PIXELS,Ue),t.pixelStorei(i.UNPACK_SKIP_ROWS,ze),t.texSubImage2D(i.TEXTURE_2D,0,Ue,ze,Qe,be,G,ue,x.data)}A.clearUpdateRanges(),t.pixelStorei(i.UNPACK_ROW_LENGTH,se),t.pixelStorei(i.UNPACK_SKIP_PIXELS,ie),t.pixelStorei(i.UNPACK_SKIP_ROWS,le)}}function Re(A,x,G){let ue=i.TEXTURE_2D;(x.isDataArrayTexture||x.isCompressedArrayTexture)&&(ue=i.TEXTURE_2D_ARRAY),x.isData3DTexture&&(ue=i.TEXTURE_3D);let oe=we(A,x),_e=x.source;t.bindTexture(ue,A.__webglTexture,i.TEXTURE0+G);let Te=n.get(_e);if(_e.version!==Te.__version||oe===!0){if(t.activeTexture(i.TEXTURE0+G),(typeof ImageBitmap<"u"&&x.image instanceof ImageBitmap)===!1){let be=yt.getPrimaries(yt.workingColorSpace),nt=x.colorSpace===Yn?null:yt.getPrimaries(x.colorSpace),Xe=x.colorSpace===Yn||be===nt?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,x.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,x.premultiplyAlpha),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Xe)}t.pixelStorei(i.UNPACK_ALIGNMENT,x.unpackAlignment);let ie=v(x.image,!1,r.maxTextureSize);ie=Me(x,ie);let le=s.convert(x.format,x.colorSpace),Be=s.convert(x.type),U=M(x.internalFormat,le,Be,x.normalized,x.colorSpace,x.isVideoTexture);Pe(ue,x);let ne,Ee=x.mipmaps,Se=x.isVideoTexture!==!0,Ue=Te.__version===void 0||oe===!0,ze=_e.dataReady,Qe=E(x,ie);if(x.isDepthTexture)U=m(x.format===ai,x.type),Ue&&(Se?t.texStorage2D(i.TEXTURE_2D,1,U,ie.width,ie.height):t.texImage2D(i.TEXTURE_2D,0,U,ie.width,ie.height,0,le,Be,null));else if(x.isDataTexture)if(Ee.length>0){Se&&Ue&&t.texStorage2D(i.TEXTURE_2D,Qe,U,Ee[0].width,Ee[0].height);for(let be=0,nt=Ee.length;be<nt;be++)ne=Ee[be],Se?ze&&t.texSubImage2D(i.TEXTURE_2D,be,0,0,ne.width,ne.height,le,Be,ne.data):t.texImage2D(i.TEXTURE_2D,be,U,ne.width,ne.height,0,le,Be,ne.data);x.generateMipmaps=!1}else Se?(Ue&&t.texStorage2D(i.TEXTURE_2D,Qe,U,ie.width,ie.height),ze&&Ae(x,ie,le,Be)):t.texImage2D(i.TEXTURE_2D,0,U,ie.width,ie.height,0,le,Be,ie.data);else if(x.isCompressedTexture)if(x.isCompressedArrayTexture){Se&&Ue&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Qe,U,Ee[0].width,Ee[0].height,ie.depth);for(let be=0,nt=Ee.length;be<nt;be++)if(ne=Ee[be],x.format!==qn)if(le!==null)if(Se){if(ze)if(x.layerUpdates.size>0){let Xe=xc(ne.width,ne.height,x.format,x.type);for(let De of x.layerUpdates){let st=ne.data.subarray(De*Xe/ne.data.BYTES_PER_ELEMENT,(De+1)*Xe/ne.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,be,0,0,De,ne.width,ne.height,1,le,st)}}else t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,be,0,0,0,ne.width,ne.height,ie.depth,le,ne.data)}else t.compressedTexImage3D(i.TEXTURE_2D_ARRAY,be,U,ne.width,ne.height,ie.depth,0,ne.data,0,0);else ot("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else Se?ze&&t.texSubImage3D(i.TEXTURE_2D_ARRAY,be,0,0,0,ne.width,ne.height,ie.depth,le,Be,ne.data):t.texImage3D(i.TEXTURE_2D_ARRAY,be,U,ne.width,ne.height,ie.depth,0,le,Be,ne.data);x.layerUpdates.size>0&&x.clearLayerUpdates()}else{Se&&Ue&&t.texStorage2D(i.TEXTURE_2D,Qe,U,Ee[0].width,Ee[0].height);for(let be=0,nt=Ee.length;be<nt;be++)ne=Ee[be],x.format!==qn?le!==null?Se?ze&&t.compressedTexSubImage2D(i.TEXTURE_2D,be,0,0,ne.width,ne.height,le,ne.data):t.compressedTexImage2D(i.TEXTURE_2D,be,U,ne.width,ne.height,0,ne.data):ot("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):Se?ze&&t.texSubImage2D(i.TEXTURE_2D,be,0,0,ne.width,ne.height,le,Be,ne.data):t.texImage2D(i.TEXTURE_2D,be,U,ne.width,ne.height,0,le,Be,ne.data)}else if(x.isDataArrayTexture)if(Se){if(Ue&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Qe,U,ie.width,ie.height,ie.depth),ze)if(x.layerUpdates.size>0){let be=xc(ie.width,ie.height,x.format,x.type);for(let nt of x.layerUpdates){let Xe=ie.data.subarray(nt*be/ie.data.BYTES_PER_ELEMENT,(nt+1)*be/ie.data.BYTES_PER_ELEMENT);t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,nt,ie.width,ie.height,1,le,Be,Xe)}x.clearLayerUpdates()}else t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,ie.width,ie.height,ie.depth,le,Be,ie.data)}else t.texImage3D(i.TEXTURE_2D_ARRAY,0,U,ie.width,ie.height,ie.depth,0,le,Be,ie.data);else if(x.isData3DTexture)Se?(Ue&&t.texStorage3D(i.TEXTURE_3D,Qe,U,ie.width,ie.height,ie.depth),ze&&t.texSubImage3D(i.TEXTURE_3D,0,0,0,0,ie.width,ie.height,ie.depth,le,Be,ie.data)):t.texImage3D(i.TEXTURE_3D,0,U,ie.width,ie.height,ie.depth,0,le,Be,ie.data);else if(x.isFramebufferTexture){if(Ue)if(Se)t.texStorage2D(i.TEXTURE_2D,Qe,U,ie.width,ie.height);else{let be=ie.width,nt=ie.height;for(let Xe=0;Xe<Qe;Xe++)t.texImage2D(i.TEXTURE_2D,Xe,U,be,nt,0,le,Be,null),be>>=1,nt>>=1}}else if(x.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let be=i.canvas;if(be.getAttribute("content")!=="drawable"&&be.setAttribute("content","drawable"),ie.hasAttribute("drawable")||ie.setAttribute("drawable",""),ie.parentNode!==be){be.appendChild(ie),h.add(x),be.onpaint=st=>{let xt=st.changedElements;for(let En of h)xt.includes(En.image)&&(En.needsUpdate=!0)},be.requestPaint();return}let nt;try{nt=be.getElementImageDefaultSize(ie)}catch(st){if(st.name!=="InvalidStateError")throw st;be.requestPaint();return}let Xe=Math.ceil(nt.width),De=Math.ceil(nt.height);if(Xe===0||De===0)return;(Ue||A.__width!==Xe||A.__height!==De)&&(t.texImage2D(i.TEXTURE_2D,0,i.RGBA8,Xe,De,0,i.RGBA,i.UNSIGNED_BYTE,null),A.__width=Xe,A.__height=De),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,ie,{width:Xe,height:De}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(Ee.length>0){if(Se&&Ue){let be=Ne(Ee[0]);t.texStorage2D(i.TEXTURE_2D,Qe,U,be.width,be.height)}for(let be=0,nt=Ee.length;be<nt;be++)ne=Ee[be],Se?ze&&t.texSubImage2D(i.TEXTURE_2D,be,0,0,le,Be,ne):t.texImage2D(i.TEXTURE_2D,be,U,le,Be,ne);x.generateMipmaps=!1}else if(Se){if(Ue){let be=Ne(ie);t.texStorage2D(i.TEXTURE_2D,Qe,U,be.width,be.height)}ze&&t.texSubImage2D(i.TEXTURE_2D,0,0,0,le,Be,ie)}else t.texImage2D(i.TEXTURE_2D,0,U,le,Be,ie);b(x)&&x.mipmapsAutoUpdate===!0&&S(ue),Te.__version=_e.version,x.onUpdate&&x.onUpdate(x)}A.__version=x.version}function Ve(A,x,G){if(x.image.length!==6)return;let ue=we(A,x),oe=x.source;t.bindTexture(i.TEXTURE_CUBE_MAP,A.__webglTexture,i.TEXTURE0+G);let _e=n.get(oe);if(oe.version!==_e.__version||ue===!0){t.activeTexture(i.TEXTURE0+G);let Te=yt.getPrimaries(yt.workingColorSpace),se=x.colorSpace===Yn?null:yt.getPrimaries(x.colorSpace),ie=x.colorSpace===Yn||Te===se?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,x.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,x.premultiplyAlpha),t.pixelStorei(i.UNPACK_ALIGNMENT,x.unpackAlignment),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,ie);let le=x.isCompressedTexture||x.image[0].isCompressedTexture,Be=x.image[0]&&x.image[0].isDataTexture,U=[];for(let De=0;De<6;De++)!le&&!Be?U[De]=v(x.image[De],!0,r.maxCubemapSize):U[De]=Be?x.image[De].image:x.image[De],U[De]=Me(x,U[De]);let ne=U[0],Ee=s.convert(x.format,x.colorSpace),Se=s.convert(x.type),Ue=M(x.internalFormat,Ee,Se,x.normalized,x.colorSpace),ze=x.isVideoTexture!==!0,Qe=_e.__version===void 0||ue===!0,be=oe.dataReady,nt=E(x,ne);Pe(i.TEXTURE_CUBE_MAP,x);let Xe;if(x.isDepthTexture){if(Ue=m(x.format===ai,x.type),Qe)if(ze)t.texStorage2D(i.TEXTURE_CUBE_MAP,1,Ue,ne.width,ne.height);else for(let De=0;De<6;De++)t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,0,Ue,ne.width,ne.height,0,Ee,Se,null)}else if(le){ze&&Qe&&t.texStorage2D(i.TEXTURE_CUBE_MAP,nt,Ue,ne.width,ne.height);for(let De=0;De<6;De++){Xe=U[De].mipmaps;for(let st=0;st<Xe.length;st++){let xt=Xe[st];x.format!==qn?Ee!==null?ze?be&&t.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,st,0,0,xt.width,xt.height,Ee,xt.data):t.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,st,Ue,xt.width,xt.height,0,xt.data):ot("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):ze?be&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,st,0,0,xt.width,xt.height,Ee,Se,xt.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,st,Ue,xt.width,xt.height,0,Ee,Se,xt.data)}}}else{if(Xe=x.mipmaps,ze&&Qe){Xe.length>0&&nt++;let De=Ne(U[0]);t.texStorage2D(i.TEXTURE_CUBE_MAP,nt,Ue,De.width,De.height)}for(let De=0;De<6;De++)if(Be){ze?be&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,0,0,0,U[De].width,U[De].height,Ee,Se,U[De].data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,0,Ue,U[De].width,U[De].height,0,Ee,Se,U[De].data);for(let st=0;st<Xe.length;st++){let En=Xe[st].image[De].image;ze?be&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,st+1,0,0,En.width,En.height,Ee,Se,En.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,st+1,Ue,En.width,En.height,0,Ee,Se,En.data)}}else{ze?be&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,0,0,0,Ee,Se,U[De]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,0,Ue,Ee,Se,U[De]);for(let st=0;st<Xe.length;st++){let xt=Xe[st];ze?be&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,st+1,0,0,Ee,Se,xt.image[De]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+De,st+1,Ue,Ee,Se,xt.image[De])}}}b(x)&&x.mipmapsAutoUpdate===!0&&S(i.TEXTURE_CUBE_MAP),_e.__version=oe.version,x.onUpdate&&x.onUpdate(x)}A.__version=x.version}function I(A,x,G,ue,oe,_e){let Te=s.convert(G.format,G.colorSpace),se=s.convert(G.type),ie=M(G.internalFormat,Te,se,G.normalized,G.colorSpace),le=n.get(x),Be=n.get(G);if(Be.__renderTarget=x,!le.__hasExternalTextures){let U=Math.max(1,x.width>>_e),ne=Math.max(1,x.height>>_e);oe===i.TEXTURE_3D||oe===i.TEXTURE_2D_ARRAY?t.texImage3D(oe,_e,ie,U,ne,x.depth,0,Te,se,null):t.texImage2D(oe,_e,ie,U,ne,0,Te,se,null)}t.bindFramebuffer(i.FRAMEBUFFER,A),ge(x)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ue,oe,Be.__webglTexture,0,ye(x)):(oe===i.TEXTURE_2D||oe>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&oe<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,ue,oe,Be.__webglTexture,_e),t.bindFramebuffer(i.FRAMEBUFFER,null)}function q(A,x,G){if(i.bindRenderbuffer(i.RENDERBUFFER,A),x.depthBuffer){let ue=x.depthTexture,oe=ue&&ue.isDepthTexture?ue.type:null,_e=m(x.stencilBuffer,oe),Te=x.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;ge(x)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,ye(x),_e,x.width,x.height):G?i.renderbufferStorageMultisample(i.RENDERBUFFER,ye(x),_e,x.width,x.height):i.renderbufferStorage(i.RENDERBUFFER,_e,x.width,x.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,Te,i.RENDERBUFFER,A)}else{let ue=x.textures;for(let oe=0;oe<ue.length;oe++){let _e=ue[oe],Te=s.convert(_e.format,_e.colorSpace),se=s.convert(_e.type),ie=M(_e.internalFormat,Te,se,_e.normalized,_e.colorSpace);ge(x)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,ye(x),ie,x.width,x.height):G?i.renderbufferStorageMultisample(i.RENDERBUFFER,ye(x),ie,x.width,x.height):i.renderbufferStorage(i.RENDERBUFFER,ie,x.width,x.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function Y(A,x,G){let ue=x.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(i.FRAMEBUFFER,A),!(x.depthTexture&&x.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let oe=n.get(x.depthTexture);oe.__renderTarget=x;let _e=ue?x.depthTexture.image[0]:x.depthTexture.image;(!oe.__webglTexture||_e.width!==x.width||_e.height!==x.height)&&(_e.width=x.width,_e.height=x.height,x.depthTexture.needsUpdate=!0),ue?W(x.depthTexture,0):xe(x.depthTexture,0);let Te=oe.__webglTexture,se=ye(x),ie=ue?i.TEXTURE_CUBE_MAP_POSITIVE_X+G:i.TEXTURE_2D,le=x.depthTexture.format===ai?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(x.depthTexture.format===ei)ge(x)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,le,ie,Te,0,se):i.framebufferTexture2D(i.FRAMEBUFFER,le,ie,Te,0);else if(x.depthTexture.format===ai)ge(x)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,le,ie,Te,0,se):i.framebufferTexture2D(i.FRAMEBUFFER,le,ie,Te,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function Z(A){let x=n.get(A),G=A.isWebGLCubeRenderTarget===!0;if(x.__boundDepthTexture!==A.depthTexture){let ue=A.depthTexture;if(x.__depthDisposeCallback&&x.__depthDisposeCallback(),ue){let oe=()=>{delete x.__boundDepthTexture,delete x.__depthDisposeCallback,ue.removeEventListener("dispose",oe)};ue.addEventListener("dispose",oe),x.__depthDisposeCallback=oe}x.__boundDepthTexture=ue}if(A.depthTexture&&!x.__autoAllocateDepthBuffer)if(G)for(let ue=0;ue<6;ue++)Y(x.__webglFramebuffer[ue],A,ue);else A.texture.mipmaps.length>0?Y(x.__webglFramebuffer[0],A,0):Y(x.__webglFramebuffer,A,0);else if(G){x.__webglDepthbuffer=[];for(let ue=0;ue<6;ue++)if(t.bindFramebuffer(i.FRAMEBUFFER,x.__webglFramebuffer[ue]),x.__webglDepthbuffer[ue]===void 0)x.__webglDepthbuffer[ue]=i.createRenderbuffer(),q(x.__webglDepthbuffer[ue],A,!1);else{let oe=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,_e=x.__webglDepthbuffer[ue];i.bindRenderbuffer(i.RENDERBUFFER,_e),i.framebufferRenderbuffer(i.FRAMEBUFFER,oe,i.RENDERBUFFER,_e)}}else if(A.texture.mipmaps.length>0?t.bindFramebuffer(i.FRAMEBUFFER,x.__webglFramebuffer[0]):t.bindFramebuffer(i.FRAMEBUFFER,x.__webglFramebuffer),x.__webglDepthbuffer===void 0)x.__webglDepthbuffer=i.createRenderbuffer(),q(x.__webglDepthbuffer,A,!1);else{let oe=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,_e=x.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,_e),i.framebufferRenderbuffer(i.FRAMEBUFFER,oe,i.RENDERBUFFER,_e)}t.bindFramebuffer(i.FRAMEBUFFER,null)}function V(A,x,G){let ue=n.get(A);x!==void 0&&I(ue.__webglFramebuffer,A,A.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),G!==void 0&&Z(A)}function fe(A){let x=A.texture,G=n.get(A),ue=n.get(x);A.addEventListener("dispose",k),w(A);let oe=A.textures,_e=A.isWebGLCubeRenderTarget===!0,Te=oe.length>1;if(Te||(ue.__webglTexture===void 0&&(ue.__webglTexture=i.createTexture()),ue.__version=x.version,a.memory.textures++),_e){G.__webglFramebuffer=[];for(let se=0;se<6;se++)if(x.mipmaps.length>0){G.__webglFramebuffer[se]=[];for(let ie=0;ie<x.mipmaps.length;ie++)G.__webglFramebuffer[se][ie]=i.createFramebuffer()}else G.__webglFramebuffer[se]=i.createFramebuffer()}else{if(x.mipmaps.length>0){G.__webglFramebuffer=[];for(let se=0;se<x.mipmaps.length;se++)G.__webglFramebuffer[se]=i.createFramebuffer()}else G.__webglFramebuffer=i.createFramebuffer();if(Te)for(let se=0,ie=oe.length;se<ie;se++){let le=n.get(oe[se]);le.__webglTexture===void 0&&(le.__webglTexture=i.createTexture(),a.memory.textures++)}if(A.samples>0&&ge(A)===!1){G.__webglMultisampledFramebuffer=i.createFramebuffer(),G.__webglColorRenderbuffer=[],t.bindFramebuffer(i.FRAMEBUFFER,G.__webglMultisampledFramebuffer);for(let se=0;se<oe.length;se++){let ie=oe[se];G.__webglColorRenderbuffer[se]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,G.__webglColorRenderbuffer[se]);let le=s.convert(ie.format,ie.colorSpace),Be=s.convert(ie.type),U=M(ie.internalFormat,le,Be,ie.normalized,ie.colorSpace,A.isXRRenderTarget===!0),ne=ye(A);i.renderbufferStorageMultisample(i.RENDERBUFFER,ne,U,A.width,A.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+se,i.RENDERBUFFER,G.__webglColorRenderbuffer[se])}i.bindRenderbuffer(i.RENDERBUFFER,null),A.depthBuffer&&(G.__webglDepthRenderbuffer=i.createRenderbuffer(),q(G.__webglDepthRenderbuffer,A,!0)),t.bindFramebuffer(i.FRAMEBUFFER,null)}}if(_e){t.bindTexture(i.TEXTURE_CUBE_MAP,ue.__webglTexture),Pe(i.TEXTURE_CUBE_MAP,x);for(let se=0;se<6;se++)if(x.mipmaps.length>0)for(let ie=0;ie<x.mipmaps.length;ie++)I(G.__webglFramebuffer[se][ie],A,x,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+se,ie);else I(G.__webglFramebuffer[se],A,x,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+se,0);b(x)?S(i.TEXTURE_CUBE_MAP):x.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,x.mipmaps.length-1),t.unbindTexture()}else if(Te){for(let se=0,ie=oe.length;se<ie;se++){let le=oe[se],Be=n.get(le),U=i.TEXTURE_2D;(A.isWebGL3DRenderTarget||A.isWebGLArrayRenderTarget)&&(U=A.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(U,Be.__webglTexture),Pe(U,le),I(G.__webglFramebuffer,A,le,i.COLOR_ATTACHMENT0+se,U,0),b(le)&&S(U)}t.unbindTexture()}else{let se=i.TEXTURE_2D;if((A.isWebGL3DRenderTarget||A.isWebGLArrayRenderTarget)&&(se=A.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(se,ue.__webglTexture),Pe(se,x),x.mipmaps.length>0)for(let ie=0;ie<x.mipmaps.length;ie++)I(G.__webglFramebuffer[ie],A,x,i.COLOR_ATTACHMENT0,se,ie);else I(G.__webglFramebuffer,A,x,i.COLOR_ATTACHMENT0,se,0);b(x)?S(se):x.mipmaps.length>0&&i.texParameteri(se,i.TEXTURE_MAX_LEVEL,x.mipmaps.length-1),t.unbindTexture()}A.depthBuffer&&Z(A)}function P(A){let x=A.textures;for(let G=0,ue=x.length;G<ue;G++){let oe=x[G];if(b(oe)&&oe.mipmapsAutoUpdate===!0){let _e=C(A),Te=n.get(oe).__webglTexture;t.bindTexture(_e,Te),S(_e),t.unbindTexture()}}}let de=[];function ve(A){if(A.samples>0){if(ge(A)===!1){let x=A.textures,G=A.width,ue=A.height,oe=i.COLOR_BUFFER_BIT,_e=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,Te=n.get(A),se=x.length>1;if(se)for(let le=0;le<x.length;le++)t.bindFramebuffer(i.FRAMEBUFFER,Te.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+le,i.RENDERBUFFER,null),t.bindFramebuffer(i.FRAMEBUFFER,Te.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+le,i.TEXTURE_2D,null,0);t.bindFramebuffer(i.READ_FRAMEBUFFER,Te.__webglMultisampledFramebuffer),A.texture.mipmaps.length>0?t.bindFramebuffer(i.DRAW_FRAMEBUFFER,Te.__webglFramebuffer[0]):t.bindFramebuffer(i.DRAW_FRAMEBUFFER,Te.__webglFramebuffer);for(let le=0;le<x.length;le++){if(A.resolveDepthBuffer&&(A.depthBuffer&&(oe|=i.DEPTH_BUFFER_BIT),A.stencilBuffer&&A.resolveStencilBuffer&&(oe|=i.STENCIL_BUFFER_BIT)),se){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,Te.__webglColorRenderbuffer[le]);let Be=n.get(x[le]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,Be,0)}i.blitFramebuffer(0,0,G,ue,0,0,G,ue,oe,i.NEAREST),l===!0&&(de.length=0,de.push(i.COLOR_ATTACHMENT0+le),A.depthBuffer&&A.storeMultisampledDepthBuffer===!1&&de.push(_e),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,de))}if(t.bindFramebuffer(i.READ_FRAMEBUFFER,null),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),se)for(let le=0;le<x.length;le++){t.bindFramebuffer(i.FRAMEBUFFER,Te.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+le,i.RENDERBUFFER,Te.__webglColorRenderbuffer[le]);let Be=n.get(x[le]).__webglTexture;t.bindFramebuffer(i.FRAMEBUFFER,Te.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+le,i.TEXTURE_2D,Be,0)}t.bindFramebuffer(i.DRAW_FRAMEBUFFER,Te.__webglMultisampledFramebuffer)}else if(A.depthBuffer&&A.storeMultisampledDepthBuffer===!1&&l){let x=A.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[x])}}}function ye(A){return Math.min(r.maxSamples,A.samples)}function ge(A){let x=n.get(A);return A.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&x.__useRenderToTexture!==!1}function We(A){let x=a.render.frame;u.get(A)!==x&&(u.set(A,x),A.update())}function Me(A,x){let G=A.colorSpace,ue=A.format,oe=A.type;return A.isCompressedTexture===!0||A.isVideoTexture===!0||G!==er&&G!==Yn&&(yt.getTransfer(G)===Rt?(ue!==qn||oe!==bn)&&ot("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):rt("WebGLTextures: Unsupported texture color space:",G)),x}function Ne(A){return typeof HTMLImageElement<"u"&&A instanceof HTMLImageElement?(c.width=A.naturalWidth||A.width,c.height=A.naturalHeight||A.height):typeof VideoFrame<"u"&&A instanceof VideoFrame?(c.width=A.displayWidth,c.height=A.displayHeight):(c.width=A.width,c.height=A.height),c}this.allocateTextureUnit=Le,this.resetTextureUnits=pe,this.getTextureUnits=he,this.setTextureUnits=Ie,this.setTexture2D=xe,this.setTexture2DArray=me,this.setTexture3D=ke,this.setTextureCube=W,this.rebindTextures=V,this.setupRenderTarget=fe,this.updateRenderTargetMipmap=P,this.updateMultisampleRenderTarget=ve,this.setupDepthRenderbuffer=Z,this.setupFrameBufferTexture=I,this.useMultisampledRTT=ge,this.dispose=L}function Vg(i,e){function t(n,r=Yn){let s,a=yt.getTransfer(r);if(n===bn)return i.UNSIGNED_BYTE;if(n===uo)return i.UNSIGNED_SHORT_4_4_4_4;if(n===fo)return i.UNSIGNED_SHORT_5_5_5_1;if(n===ic)return i.UNSIGNED_INT_5_9_9_9_REV;if(n===sc)return i.UNSIGNED_INT_10F_11F_11F_REV;if(n===tc)return i.BYTE;if(n===nc)return i.SHORT;if(n===Ds)return i.UNSIGNED_SHORT;if(n===ho)return i.INT;if(n===Wn)return i.UNSIGNED_INT;if(n===Pn)return i.FLOAT;if(n===Xn)return i.HALF_FLOAT;if(n===rc)return i.ALPHA;if(n===ac)return i.RGB;if(n===qn)return i.RGBA;if(n===ei)return i.DEPTH_COMPONENT;if(n===ai)return i.DEPTH_STENCIL;if(n===po)return i.RED;if(n===mo)return i.RED_INTEGER;if(n===Bi)return i.RG;if(n===go)return i.RG_INTEGER;if(n===_o)return i.RGBA_INTEGER;if(n===Dr||n===Ur||n===Fr||n===Or)if(a===Rt)if(s=e.get("WEBGL_compressed_texture_s3tc_srgb"),s!==null){if(n===Dr)return s.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===Ur)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===Fr)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===Or)return s.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(s=e.get("WEBGL_compressed_texture_s3tc"),s!==null){if(n===Dr)return s.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===Ur)return s.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===Fr)return s.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===Or)return s.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===xo||n===vo||n===yo||n===Mo)if(s=e.get("WEBGL_compressed_texture_pvrtc"),s!==null){if(n===xo)return s.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===vo)return s.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===yo)return s.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===Mo)return s.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===So||n===bo||n===Eo||n===To||n===wo||n===Br||n===Ao)if(s=e.get("WEBGL_compressed_texture_etc"),s!==null){if(n===So||n===bo)return a===Rt?s.COMPRESSED_SRGB8_ETC2:s.COMPRESSED_RGB8_ETC2;if(n===Eo)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:s.COMPRESSED_RGBA8_ETC2_EAC;if(n===To)return s.COMPRESSED_R11_EAC;if(n===wo)return s.COMPRESSED_SIGNED_R11_EAC;if(n===Br)return s.COMPRESSED_RG11_EAC;if(n===Ao)return s.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===Ro||n===Co||n===Io||n===Po||n===Lo||n===No||n===Do||n===Uo||n===Fo||n===Oo||n===Bo||n===zo||n===ko||n===Go)if(s=e.get("WEBGL_compressed_texture_astc"),s!==null){if(n===Ro)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:s.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===Co)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:s.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===Io)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:s.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===Po)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:s.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===Lo)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:s.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===No)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:s.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===Do)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:s.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===Uo)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:s.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===Fo)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:s.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===Oo)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:s.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===Bo)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:s.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===zo)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:s.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===ko)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:s.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===Go)return a===Rt?s.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:s.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===Ho||n===Vo||n===Wo)if(s=e.get("EXT_texture_compression_bptc"),s!==null){if(n===Ho)return a===Rt?s.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:s.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===Vo)return s.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===Wo)return s.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===Xo||n===qo||n===zr||n===Yo)if(s=e.get("EXT_texture_compression_rgtc"),s!==null){if(n===Xo)return s.COMPRESSED_RED_RGTC1_EXT;if(n===qo)return s.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===zr)return s.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===Yo)return s.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===is?i.UNSIGNED_INT_24_8:i[n]!==void 0?i[n]:null}return{convert:t}}function Yg(i,e){function t(g,p){g.matrixAutoUpdate===!0&&g.updateMatrix(),p.value.copy(g.matrix)}function n(g,p){p.color.getRGB(g.fogColor.value,mc(i)),p.isFog?(g.fogNear.value=p.near,g.fogFar.value=p.far):p.isFogExp2&&(g.fogDensity.value=p.density)}function r(g,p,v,b,S){p.isNodeMaterial?p.uniformsNeedUpdate=!1:p.isMeshBasicMaterial?s(g,p):p.isMeshLambertMaterial?(s(g,p),p.envMap&&(g.envMapIntensity.value=p.envMapIntensity)):p.isMeshToonMaterial?(s(g,p),h(g,p)):p.isMeshPhongMaterial?(s(g,p),u(g,p),p.envMap&&(g.envMapIntensity.value=p.envMapIntensity)):p.isMeshStandardMaterial?(s(g,p),d(g,p),p.isMeshPhysicalMaterial&&f(g,p,S)):p.isMeshMatcapMaterial?(s(g,p),_(g,p)):p.isMeshDepthMaterial?s(g,p):p.isMeshDistanceMaterial?(s(g,p),y(g,p)):p.isMeshNormalMaterial?s(g,p):p.isLineBasicMaterial?(a(g,p),p.isLineDashedMaterial&&o(g,p)):p.isPointsMaterial?l(g,p,v,b):p.isSpriteMaterial?c(g,p):p.isShadowMaterial?(g.color.value.copy(p.color),g.opacity.value=p.opacity):p.isShaderMaterial&&(p.uniformsNeedUpdate=!1)}function s(g,p){g.opacity.value=p.opacity,p.color&&g.diffuse.value.copy(p.color),p.emissive&&g.emissive.value.copy(p.emissive).multiplyScalar(p.emissiveIntensity),p.map&&(g.map.value=p.map,t(p.map,g.mapTransform)),p.alphaMap&&(g.alphaMap.value=p.alphaMap,t(p.alphaMap,g.alphaMapTransform)),p.bumpMap&&(g.bumpMap.value=p.bumpMap,t(p.bumpMap,g.bumpMapTransform),g.bumpScale.value=p.bumpScale,p.side===Qt&&(g.bumpScale.value*=-1)),p.normalMap&&(g.normalMap.value=p.normalMap,t(p.normalMap,g.normalMapTransform),g.normalScale.value.copy(p.normalScale),p.side===Qt&&g.normalScale.value.negate()),p.displacementMap&&(g.displacementMap.value=p.displacementMap,t(p.displacementMap,g.displacementMapTransform),g.displacementScale.value=p.displacementScale,g.displacementBias.value=p.displacementBias),p.emissiveMap&&(g.emissiveMap.value=p.emissiveMap,t(p.emissiveMap,g.emissiveMapTransform)),p.specularMap&&(g.specularMap.value=p.specularMap,t(p.specularMap,g.specularMapTransform)),p.alphaTest>0&&(g.alphaTest.value=p.alphaTest);let v=e.get(p),b=v.envMap,S=v.envMapRotation;b&&(g.envMap.value=b,g.envMapRotation.value.setFromMatrix4(qg.makeRotationFromEuler(S)).transpose(),b.isCubeTexture&&b.isRenderTargetTexture===!1&&g.envMapRotation.value.premultiply(Du),g.reflectivity.value=p.reflectivity,g.ior.value=p.ior,g.refractionRatio.value=p.refractionRatio),p.lightMap&&(g.lightMap.value=p.lightMap,g.lightMapIntensity.value=p.lightMapIntensity,t(p.lightMap,g.lightMapTransform)),p.aoMap&&(g.aoMap.value=p.aoMap,g.aoMapIntensity.value=p.aoMapIntensity,t(p.aoMap,g.aoMapTransform))}function a(g,p){g.diffuse.value.copy(p.color),g.opacity.value=p.opacity,p.map&&(g.map.value=p.map,t(p.map,g.mapTransform))}function o(g,p){g.dashSize.value=p.dashSize,g.totalSize.value=p.dashSize+p.gapSize,g.scale.value=p.scale}function l(g,p,v,b){g.diffuse.value.copy(p.color),g.opacity.value=p.opacity,g.size.value=p.size*v,g.scale.value=b*.5,p.map&&(g.map.value=p.map,t(p.map,g.uvTransform)),p.alphaMap&&(g.alphaMap.value=p.alphaMap,t(p.alphaMap,g.alphaMapTransform)),p.alphaTest>0&&(g.alphaTest.value=p.alphaTest)}function c(g,p){g.diffuse.value.copy(p.color),g.opacity.value=p.opacity,g.rotation.value=p.rotation,p.map&&(g.map.value=p.map,t(p.map,g.mapTransform)),p.alphaMap&&(g.alphaMap.value=p.alphaMap,t(p.alphaMap,g.alphaMapTransform)),p.alphaTest>0&&(g.alphaTest.value=p.alphaTest)}function u(g,p){g.specular.value.copy(p.specular),g.shininess.value=Math.max(p.shininess,1e-4)}function h(g,p){p.gradientMap&&(g.gradientMap.value=p.gradientMap)}function d(g,p){g.metalness.value=p.metalness,p.metalnessMap&&(g.metalnessMap.value=p.metalnessMap,t(p.metalnessMap,g.metalnessMapTransform)),g.roughness.value=p.roughness,p.roughnessMap&&(g.roughnessMap.value=p.roughnessMap,t(p.roughnessMap,g.roughnessMapTransform)),p.envMap&&(g.envMapIntensity.value=p.envMapIntensity)}function f(g,p,v){g.ior.value=p.ior,p.diffuseRoughness>0&&(g.diffuseRoughness.value=p.diffuseRoughness,p.diffuseRoughnessMap&&(g.diffuseRoughnessMap.value=p.diffuseRoughnessMap,t(p.diffuseRoughnessMap,g.diffuseRoughnessMapTransform))),p.sheen>0&&(g.sheenColor.value.copy(p.sheenColor).multiplyScalar(p.sheen),g.sheenRoughness.value=p.sheenRoughness,p.sheenColorMap&&(g.sheenColorMap.value=p.sheenColorMap,t(p.sheenColorMap,g.sheenColorMapTransform)),p.sheenRoughnessMap&&(g.sheenRoughnessMap.value=p.sheenRoughnessMap,t(p.sheenRoughnessMap,g.sheenRoughnessMapTransform))),p.clearcoat>0&&(g.clearcoat.value=p.clearcoat,g.clearcoatRoughness.value=p.clearcoatRoughness,p.clearcoatMap&&(g.clearcoatMap.value=p.clearcoatMap,t(p.clearcoatMap,g.clearcoatMapTransform)),p.clearcoatRoughnessMap&&(g.clearcoatRoughnessMap.value=p.clearcoatRoughnessMap,t(p.clearcoatRoughnessMap,g.clearcoatRoughnessMapTransform)),p.clearcoatNormalMap&&(g.clearcoatNormalMap.value=p.clearcoatNormalMap,t(p.clearcoatNormalMap,g.clearcoatNormalMapTransform),g.clearcoatNormalScale.value.copy(p.clearcoatNormalScale),p.side===Qt&&g.clearcoatNormalScale.value.negate())),p.dispersion>0&&(g.dispersion.value=p.dispersion),p.retroreflectivity>0&&(g.retroreflectivity.value=p.retroreflectivity),p.iridescence>0&&(g.iridescence.value=p.iridescence,g.iridescenceIOR.value=p.iridescenceIOR,g.iridescenceThicknessMinimum.value=p.iridescenceThicknessMinimum,g.iridescenceThicknessMaximum.value=p.iridescenceThicknessMaximum,p.iridescenceMap&&(g.iridescenceMap.value=p.iridescenceMap,t(p.iridescenceMap,g.iridescenceMapTransform)),p.iridescenceThicknessMap&&(g.iridescenceThicknessMap.value=p.iridescenceThicknessMap,t(p.iridescenceThicknessMap,g.iridescenceThicknessMapTransform))),p.transmission>0&&(g.transmission.value=p.transmission,g.transmissionSamplerMap.value=v.texture,g.transmissionSamplerSize.value.set(v.width,v.height),p.transmissionMap&&(g.transmissionMap.value=p.transmissionMap,t(p.transmissionMap,g.transmissionMapTransform)),g.thickness.value=p.thickness,p.thicknessMap&&(g.thicknessMap.value=p.thicknessMap,t(p.thicknessMap,g.thicknessMapTransform)),g.attenuationDistance.value=p.attenuationDistance,g.attenuationColor.value.copy(p.attenuationColor)),p.anisotropy>0&&(g.anisotropyVector.value.set(p.anisotropy*Math.cos(p.anisotropyRotation),p.anisotropy*Math.sin(p.anisotropyRotation)),p.anisotropyMap&&(g.anisotropyMap.value=p.anisotropyMap,t(p.anisotropyMap,g.anisotropyMapTransform))),g.specularIntensity.value=p.specularIntensity,g.specularColor.value.copy(p.specularColor),p.specularColorMap&&(g.specularColorMap.value=p.specularColorMap,t(p.specularColorMap,g.specularColorMapTransform)),p.specularIntensityMap&&(g.specularIntensityMap.value=p.specularIntensityMap,t(p.specularIntensityMap,g.specularIntensityMapTransform))}function _(g,p){p.matcap&&(g.matcap.value=p.matcap)}function y(g,p){let v=e.get(p).light;g.referencePosition.value.setFromMatrixPosition(v.matrixWorld),g.nearDistance.value=v.shadow.camera.near,g.farDistance.value=v.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:r}}function Zg(i,e,t,n){let r={},s={};function a(v,b){let S=b.program;n.uniformBlockBinding(v,S,r[v.id])}function o(v,b){let S=r[v.id];S===void 0&&(_(v),S=l(v),r[v.id]=S,v.addEventListener("dispose",g));let C=b.program;n.updateUBOMapping(v,C);let M=e.render.frame;s[v.id]!==M&&(c(v),s[v.id]=M)}function l(v){let b=i.createBuffer(),S=v.__size,C=v.usage;return i.bindBuffer(i.UNIFORM_BUFFER,b),i.bufferData(i.UNIFORM_BUFFER,S,C),i.bindBuffer(i.UNIFORM_BUFFER,null),b}function c(v){let b=r[v.id],S=v.uniforms,C=v.__cache;i.bindBuffer(i.UNIFORM_BUFFER,b);for(let M=0,m=S.length;M<m;M++){let E=S[M];if(Array.isArray(E))for(let w=0,R=E.length;w<R;w++)u(E[w],M,w,C);else u(E,M,0,C)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function u(v,b,S,C){if(d(v,b,S,C)===!0){let M=v.__offset,m=v.value;if(Array.isArray(m)){let E=0;for(let w=0;w<m.length;w++){let R=m[w],D=y(R,!0);h(R,v.__data,E),E+=D.storage/Float32Array.BYTES_PER_ELEMENT}}else h(m,v.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,M,v.__data)}}function h(v,b,S){typeof v=="number"||typeof v=="boolean"?b[S]=v:v.isMatrix3?(b[S]=v.elements[0],b[S+1]=v.elements[1],b[S+2]=v.elements[2],b[S+3]=0,b[S+4]=v.elements[3],b[S+5]=v.elements[4],b[S+6]=v.elements[5],b[S+7]=0,b[S+8]=v.elements[6],b[S+9]=v.elements[7],b[S+10]=v.elements[8],b[S+11]=0):ArrayBuffer.isView(v)?b.set(v.subarray(0,b.length-S),S):v.toArray(b,S)}function d(v,b,S,C){let M=v.value,m=b+"_"+S;if(Array.isArray(M)){C[m]===void 0&&(C[m]=[]);let E=C[m],w=!1;for(let R=0;R<M.length;R++)f(M[R],E,R)===!0&&(w=!0);return w}return f(M,C,m)}function f(v,b,S){if(b[S]===void 0)return typeof v=="number"||typeof v=="boolean"?b[S]=v:ArrayBuffer.isView(v)?b[S]=v.slice():b[S]=v.clone(),!0;{let C=b[S];if(typeof v=="number"||typeof v=="boolean"){if(C!==v)return b[S]=v,!0}else{if(ArrayBuffer.isView(v))return!0;if(C.equals(v)===!1)return C.copy(v),!0}}return!1}function _(v){let b=v.uniforms,S=0,C=16;for(let m=0,E=b.length;m<E;m++){let w=Array.isArray(b[m])?b[m]:[b[m]];for(let R=0,D=w.length;R<D;R++){let k=w[R],N=Array.isArray(k.value)?k.value:[k.value],H=Array.isArray(b[m])||Array.isArray(k.value),L=S;for(let O=0,X=N.length;O<X;O++){let J=N[O],pe=y(J,H),he=S%C,Ie=he%pe.boundary,Le=he+Ie;S+=Ie,Le!==0&&C-Le<pe.storage&&(S+=C-Le),O===0&&(L=S),S+=pe.storage}let K=k.type==="int"?Int32Array:k.type==="uint"?Uint32Array:Float32Array;k.__data=new K((S-L)/Float32Array.BYTES_PER_ELEMENT),k.__offset=L}}let M=S%C;return M>0&&(S+=C-M),v.__size=S,v.__cache={},this}function y(v,b){let S={boundary:0,storage:0};return typeof v=="number"||typeof v=="boolean"?(S.boundary=4,S.storage=4):v.isVector2?(S.boundary=8,S.storage=8):v.isVector3||v.isColor?(S.boundary=16,S.storage=12):v.isVector4?(S.boundary=16,S.storage=16):v.isMatrix3?(S.boundary=16,S.storage=48):v.isMatrix4?(S.boundary=16,S.storage=64):v.isTexture?ot("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(v)?(S.boundary=16,S.storage=v.byteLength):ot("WebGLRenderer: Unsupported uniform value type.",v),b===!0&&(S.boundary=16,S.storage=Math.ceil(S.storage/16)*16),S}function g(v){let b=v.target;b.removeEventListener("dispose",g),i.deleteBuffer(r[b.id]),delete r[b.id],delete s[b.id]}function p(){for(let v in r)i.deleteBuffer(r[v]);r={},s={}}return{bind:a,update:o,dispose:p}}function Kg(){return oi===null&&(oi=new cr(Jg,16,16,Bi,Xn),oi.name="DFG_LUT",oi.minFilter=mn,oi.magFilter=mn,oi.wrapS=jn,oi.wrapT=jn,oi.generateMipmaps=!1,oi.needsUpdate=!0),oi}var hf,uf,df,ff,pf,mf,gf,_f,xf,vf,yf,Mf,Sf,bf,Ef,Tf,wf,Af,Rf,Cf,If,Pf,Lf,Nf,Df,Uf,Ff,Of,Bf,zf,kf,Gf,Hf,Vf,Wf,Xf,qf,Yf,Zf,Jf,Kf,$f,jf,Qf,ep,tp,np,ip,sp,rp,ap,op,lp,cp,hp,up,dp,fp,pp,mp,gp,_p,xp,vp,yp,Mp,Sp,bp,Ep,Tp,wp,Ap,Rp,Cp,Ip,Pp,Lp,Np,Dp,Up,Fp,Op,Bp,zp,kp,Gp,Hp,Vp,Wp,Xp,qp,Yp,Zp,Jp,Kp,$p,jp,Qp,em,tm,nm,im,sm,rm,am,om,lm,cm,hm,um,dm,fm,pm,mm,gm,_m,xm,vm,ym,Mm,Sm,bm,Em,Tm,wm,Am,Rm,Cm,Im,Pm,Lm,Nm,Dm,Um,Fm,Om,Bm,zm,km,Gm,Hm,dt,Vr,$o,Vm,ru,Wm,Sc,Ye,li,Jo,qm,Tu,au,jm,Qm,wu,Au,e0,t0,n0,Os,f0,Ru,Cu,Iu,Pu,Lu,Nu,ou,lu,cu,hu,uu,bc,Ec,Tc,yc,Fs,ng,ig,pu,og,Ko,fg,mg,_g,vg,Mg,Eg,Ac,Rc,Lg,Fg,Og,Bg,zg,bu,Gr,Mc,Wg,Xg,Cc,Ic,qg,Du,Jg,oi,Qo,ks=Zr(()=>{vc();vc();hf=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,uf=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,df=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,ff=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,pf=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,mf=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,gf=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,_f=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,xf=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,vf=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,yf=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,Mf=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Sf=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,bf=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,Ef=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,Tf=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,wf=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,Af=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,Rf=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,Cf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,If=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,Pf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,Lf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,Nf=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,Df=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,Uf=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,Ff=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,Of=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,Bf=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,zf="gl_FragColor = linearToOutputTexel( gl_FragColor );",kf=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,Gf=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,Hf=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,Vf=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,Wf=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,Xf=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,qf=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,Yf=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,Zf=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,Jf=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,Kf=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,$f=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,jf=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,Qf=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,ep=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,tp=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,np=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,ip=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,sp=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,rp=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,ap=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,op=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,lp=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,cp=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,hp=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,up=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,dp=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,fp=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,pp=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,mp=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,gp=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,_p=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,xp=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,vp=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,yp=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Mp=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,Sp=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,bp=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,Ep=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Tp=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,wp=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Ap=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,Rp=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,Cp=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Ip=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Pp=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,Lp=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,Np=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,Dp=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,Up=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,Fp=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,Op=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,Bp=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,zp=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,kp=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,Gp=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,Hp=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,Vp=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,Wp=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,Xp=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,qp=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,Yp=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,Zp=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,Jp=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,Kp=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,$p=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,jp=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,Qp=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,em=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,tm=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,nm=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,im=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,sm=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,rm=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,am=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,om=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,lm=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,cm=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,hm=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,um=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,dm=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,fm=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,pm=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,mm=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,gm=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,_m=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,xm=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,vm=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,ym=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Mm=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Sm=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,bm=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,Em=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Tm=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,wm=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Am=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,Rm=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Cm=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,Im=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,Pm=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Lm=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Nm=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,Dm=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Um=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Fm=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Om=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,Bm=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,zm=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,km=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Gm=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Hm=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,dt={alphahash_fragment:hf,alphahash_pars_fragment:uf,alphamap_fragment:df,alphamap_pars_fragment:ff,alphatest_fragment:pf,alphatest_pars_fragment:mf,aomap_fragment:gf,aomap_pars_fragment:_f,batching_pars_vertex:xf,batching_vertex:vf,begin_vertex:yf,beginnormal_vertex:Mf,bsdfs:Sf,iridescence_fragment:bf,bumpmap_pars_fragment:Ef,clipping_planes_fragment:Tf,clipping_planes_pars_fragment:wf,clipping_planes_pars_vertex:Af,clipping_planes_vertex:Rf,color_fragment:Cf,color_pars_fragment:If,color_pars_vertex:Pf,color_vertex:Lf,common:Nf,defaultnormal_vertex:Df,displacementmap_pars_vertex:Uf,displacementmap_vertex:Ff,emissivemap_fragment:Of,emissivemap_pars_fragment:Bf,colorspace_fragment:zf,colorspace_pars_fragment:kf,envmap_fragment:Gf,envmap_common_pars_fragment:Hf,envmap_pars_fragment:Vf,envmap_pars_vertex:Wf,envmap_physical_pars_fragment:tp,envmap_vertex:Xf,fog_vertex:qf,fog_pars_vertex:Yf,fog_fragment:Zf,fog_pars_fragment:Jf,gradientmap_pars_fragment:Kf,lightmap_pars_fragment:$f,lights_lambert_fragment:jf,lights_lambert_pars_fragment:Qf,lights_pars_begin:ep,lights_toon_fragment:np,lights_toon_pars_fragment:ip,lights_phong_fragment:sp,lights_phong_pars_fragment:rp,lights_physical_fragment:ap,lights_physical_pars_fragment:op,lights_fragment_begin:lp,lights_fragment_maps:cp,lights_fragment_end:hp,lightprobes_pars_fragment:up,logdepthbuf_fragment:dp,logdepthbuf_pars_fragment:fp,logdepthbuf_pars_vertex:pp,logdepthbuf_vertex:mp,map_fragment:gp,map_pars_fragment:_p,map_particle_fragment:xp,map_particle_pars_fragment:vp,metalnessmap_fragment:yp,metalnessmap_pars_fragment:Mp,morphinstance_vertex:Sp,morphcolor_vertex:bp,morphnormal_vertex:Ep,morphtarget_pars_vertex:Tp,morphtarget_vertex:wp,normal_fragment_begin:Ap,normal_fragment_maps:Rp,normal_pars_fragment:Cp,normal_pars_vertex:Ip,normal_vertex:Pp,normalmap_pars_fragment:Lp,clearcoat_normal_fragment_begin:Np,clearcoat_normal_fragment_maps:Dp,clearcoat_pars_fragment:Up,iridescence_pars_fragment:Fp,opaque_fragment:Op,packing:Bp,premultiplied_alpha_fragment:zp,project_vertex:kp,dithering_fragment:Gp,dithering_pars_fragment:Hp,roughnessmap_fragment:Vp,roughnessmap_pars_fragment:Wp,shadowmap_pars_fragment:Xp,shadowmap_pars_vertex:qp,shadowmap_vertex:Yp,shadowmask_pars_fragment:Zp,skinbase_vertex:Jp,skinning_pars_vertex:Kp,skinning_vertex:$p,skinnormal_vertex:jp,specularmap_fragment:Qp,specularmap_pars_fragment:em,tonemapping_fragment:tm,tonemapping_pars_fragment:nm,transmission_fragment:im,transmission_pars_fragment:sm,uv_pars_fragment:rm,uv_pars_vertex:am,uv_vertex:om,worldpos_vertex:lm,background_vert:cm,background_frag:hm,backgroundCube_vert:um,backgroundCube_frag:dm,cube_vert:fm,cube_frag:pm,depth_vert:mm,depth_frag:gm,distance_vert:_m,distance_frag:xm,equirect_vert:vm,equirect_frag:ym,linedashed_vert:Mm,linedashed_frag:Sm,meshbasic_vert:bm,meshbasic_frag:Em,meshlambert_vert:Tm,meshlambert_frag:wm,meshmatcap_vert:Am,meshmatcap_frag:Rm,meshnormal_vert:Cm,meshnormal_frag:Im,meshphong_vert:Pm,meshphong_frag:Lm,meshphysical_vert:Nm,meshphysical_frag:Dm,meshtoon_vert:Um,meshtoon_frag:Fm,points_vert:Om,points_frag:Bm,shadow_vert:zm,shadow_frag:km,sprite_vert:Gm,sprite_frag:Hm},Vr=class extends An{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let n={width:e,height:e,depth:1},r=[n,n,n,n,n,n];this.texture=new ur(r),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},r=new Ii(5,5,5),s=new Sn({name:"CubemapFromEquirect",uniforms:ss(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:Qt,blending:ts});s.uniforms.tEquirect.value=t;let a=new et(r,s),o=t.minFilter;return t.minFilter===yi&&(t.minFilter=mn),new Ps(1,10,this).update(e,a),t.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(e,t=!0,n=!0,r=!0){let s=e.getRenderTarget();for(let a=0;a<6;a++)e.setRenderTarget(this,a),e.clear(t,n,r);e.setRenderTarget(s)}},$o=class{constructor(e,t){this._renderer=e,this._name=t,this._cubeCamera=new Ps(1,10,null),this._boxMesh=new et(new Ii(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(e,t){let n;return e.mapping===vi||e.mapping===Oi?(this._cubemapMaterial===null&&(this._cubemapMaterial=su(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=iu(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=e,this.render(t,0,n),t}render(e,t,n){let r=this._boxMesh,s=this._cubeCamera;r.material=n,s.renderTarget=e,s.activeMipmapLevel=t;let a=e.width>>t;e.viewport.set(0,0,a,a),s.update(this._renderer,r),e.viewport.set(0,0,e.width,e.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=su(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=iu(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};Vm=256,ru=256,Wm=512,Sc=class{constructor(e){this._cubeMapGenerator=new $o(e,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(e,t,n=null){let r=t*9-1,s=(r<0?Math.max(r+1,0):Math.pow(2,r))/64,a=Math.min(Math.max(Zo(6/s),16),Vm),o=Math.min(2*a,ru),l=2/o,c=2/a,u=Math.max(Math.sqrt(Math.max(s*s-c*c/3-l*l/6,0)),.25*c);n!==null&&n.width!==a&&(n.dispose(),n=null),n===null&&(n=jo(a,!1,!1),n.texture.minFilter=mn);let h=this._getSourceTarget(e);this._blurMaterial===null&&(this._blurMaterial=Xm());let d=this._blurMaterial.uniforms;return d.envMap.value=h.texture,d.falloff.value=-.5/(u*u),d.level.value=Math.log2(h.width/o),d.sourceSize.value=o,d.radius.value=a>16?Math.ceil(4*u/l):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(e){let t=e.image,r=e.mapping===vi||e.mapping===Oi?t[0].width||t[0].image.width:t.width/8,s=Math.min(Math.max(Zo(r),ru),Wm);return this._sourceTarget!==null&&this._sourceTarget.width!==s&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=jo(s,!0,!1)),this._cubeMapGenerator.fromTexture(e,this._sourceTarget),this._sourceTarget}};Ye={common:{diffuse:{value:new it(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new ht},alphaMap:{value:null},alphaMapTransform:{value:new ht},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new ht}},envmap:{envMap:{value:null},envMapRotation:{value:new ht},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new ht}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new ht}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new ht},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new ht},normalScale:{value:new Oe(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new ht},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new ht}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new ht}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new ht}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new it(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new it(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new ht},alphaTest:{value:0},uvTransform:{value:new ht}},sprite:{diffuse:{value:new it(16777215)},opacity:{value:1},center:{value:new Oe(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new ht},alphaMap:{value:null},alphaMapTransform:{value:new ht},alphaTest:{value:0}}},li={basic:{uniforms:hn([Ye.common,Ye.specularmap,Ye.envmap,Ye.aomap,Ye.lightmap,Ye.fog]),vertexShader:dt.meshbasic_vert,fragmentShader:dt.meshbasic_frag},lambert:{uniforms:hn([Ye.common,Ye.specularmap,Ye.envmap,Ye.aomap,Ye.lightmap,Ye.emissivemap,Ye.bumpmap,Ye.normalmap,Ye.displacementmap,Ye.fog,Ye.lights,{emissive:{value:new it(0)},envMapIntensity:{value:1}}]),vertexShader:dt.meshlambert_vert,fragmentShader:dt.meshlambert_frag},phong:{uniforms:hn([Ye.common,Ye.specularmap,Ye.envmap,Ye.aomap,Ye.lightmap,Ye.emissivemap,Ye.bumpmap,Ye.normalmap,Ye.displacementmap,Ye.fog,Ye.lights,{emissive:{value:new it(0)},specular:{value:new it(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:dt.meshphong_vert,fragmentShader:dt.meshphong_frag},standard:{uniforms:hn([Ye.common,Ye.envmap,Ye.aomap,Ye.lightmap,Ye.emissivemap,Ye.bumpmap,Ye.normalmap,Ye.displacementmap,Ye.roughnessmap,Ye.metalnessmap,Ye.fog,Ye.lights,{emissive:{value:new it(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:dt.meshphysical_vert,fragmentShader:dt.meshphysical_frag},toon:{uniforms:hn([Ye.common,Ye.aomap,Ye.lightmap,Ye.emissivemap,Ye.bumpmap,Ye.normalmap,Ye.displacementmap,Ye.gradientmap,Ye.fog,Ye.lights,{emissive:{value:new it(0)}}]),vertexShader:dt.meshtoon_vert,fragmentShader:dt.meshtoon_frag},matcap:{uniforms:hn([Ye.common,Ye.bumpmap,Ye.normalmap,Ye.displacementmap,Ye.fog,{matcap:{value:null}}]),vertexShader:dt.meshmatcap_vert,fragmentShader:dt.meshmatcap_frag},points:{uniforms:hn([Ye.points,Ye.fog]),vertexShader:dt.points_vert,fragmentShader:dt.points_frag},dashed:{uniforms:hn([Ye.common,Ye.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:dt.linedashed_vert,fragmentShader:dt.linedashed_frag},depth:{uniforms:hn([Ye.common,Ye.displacementmap]),vertexShader:dt.depth_vert,fragmentShader:dt.depth_frag},normal:{uniforms:hn([Ye.common,Ye.bumpmap,Ye.normalmap,Ye.displacementmap,{opacity:{value:1}}]),vertexShader:dt.meshnormal_vert,fragmentShader:dt.meshnormal_frag},sprite:{uniforms:hn([Ye.sprite,Ye.fog]),vertexShader:dt.sprite_vert,fragmentShader:dt.sprite_frag},background:{uniforms:{uvTransform:{value:new ht},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:dt.background_vert,fragmentShader:dt.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new ht}},vertexShader:dt.backgroundCube_vert,fragmentShader:dt.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:dt.cube_vert,fragmentShader:dt.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:dt.equirect_vert,fragmentShader:dt.equirect_frag},distance:{uniforms:hn([Ye.common,Ye.displacementmap,{referencePosition:{value:new z},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:dt.distance_vert,fragmentShader:dt.distance_frag},shadow:{uniforms:hn([Ye.lights,Ye.fog,{color:{value:new it(0)},opacity:{value:1}}]),vertexShader:dt.shadow_vert,fragmentShader:dt.shadow_frag}};li.physical={uniforms:hn([li.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new ht},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new ht},clearcoatNormalScale:{value:new Oe(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new ht},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new ht},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new ht},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new ht},sheen:{value:0},sheenColor:{value:new it(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new ht},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new ht},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new ht},transmissionSamplerSize:{value:new Oe},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new ht},attenuationDistance:{value:0},attenuationColor:{value:new it(0)},specularColor:{value:new it(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new ht},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new ht},anisotropyVector:{value:new Oe},anisotropyMap:{value:null},anisotropyMapTransform:{value:new ht}}]),vertexShader:dt.meshphysical_vert,fragmentShader:dt.meshphysical_frag};Jo={r:0,b:0,g:0},qm=new Tt,Tu=new ht;Tu.set(-1,0,0,0,1,0,0,0,1);au=256,jm=3,Qm=20,wu=256,Au=16,e0=3,t0=new z,n0=new it,Os=class i{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new $o(e,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,n=.1,r=100,s={}){let{size:a=256,position:o=t0}=s,l=this._renderer;this._setSize(a);let c=this._allocateTarget(),u=this._getSourceTarget(!0);t>0&&(u.texture.mipmapsAutoUpdate=!1);let h=l.autoClear,d=l.autoClearColor,f=l.autoClearDepth,_=l.autoClearStencil,y=e.background;l.autoClear=!0,l.autoClearColor=!0,l.autoClearDepth=!0,l.autoClearStencil=!0,y===null&&(e.background=l.getClearColor(n0));let g=new Ps(n,r,u);return g.position.copy(o),g.update(l,e),l.autoClear=h,l.autoClearColor=d,l.autoClearDepth=f,l.autoClearStencil=_,e.background=y,t>0&&(u.texture.mipmapsAutoUpdate=!0,this._blur(c,t)),this._applyPMREM(c),c}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(au,Zo(e))}_fromTexture(e,t){e.mapping===vi||e.mapping===Oi?this._setSize(e.image.length===0?au:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let n=t||this._allocateTarget();return this._cubeMapGenerator.fromTexture(e,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let e=this._cubeSize,t=jo(e,!1,!1),n=Math.log2(e)-jm;for(let r=0;r<=n;r++)t.texture.mipmaps.push({width:e>>r,height:e>>r});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==t||e&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=jo(t,!0,e)),this._sourceTarget}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=i0(),this._integrationMaterial=s0());let t=this._cubeSize,n=e.texture.mipmaps.length-1,r=this._ggxMaterial.uniforms;r.envMap.value=this._sourceTarget.texture;let s=this._integrationMaterial.uniforms;s.envMap.value=this._sourceTarget.texture,s.sourceLod.value=Math.log2(t/Au);for(let a=0;a<=n;a++){let o=i.lodToRoughness(a,n);if(a>n-e0)s.roughness.value=o,this._cubeMapGenerator.render(e,a,this._integrationMaterial);else{let l=o>0?Math.log2(t)+.5*Math.log2(6/(wu*Math.pow(o,4)))+.5:0;r.roughness.value=o,r.lodBias.value=l,this._cubeMapGenerator.render(e,a,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=r0());let n=this._blurMaterial,r=n.uniforms,s=this._sourceTarget;r.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,r.envMap.value=s.texture,this._cubeMapGenerator.render(e,0,n),r.envMap.value=e.texture,this._cubeMapGenerator.render(s,0,n)}};f0={[Yl]:"LINEAR_TONE_MAPPING",[Zl]:"REINHARD_TONE_MAPPING",[Jl]:"CINEON_TONE_MAPPING",[Kl]:"ACES_FILMIC_TONE_MAPPING",[jl]:"AGX_TONE_MAPPING",[Pr]:"NEUTRAL_TONE_MAPPING",[$l]:"CUSTOM_TONE_MAPPING"};Ru=new en,Cu=new _i(1,1),Iu=new dr(1),Pu=new ir,Lu=new Oa,Nu=new ur,ou=[],lu=[],cu=new Float32Array(16),hu=new Float32Array(9),uu=new Float32Array(4);bc=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.setValue=D0(t.type)}},Ec=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=eg(t.type)}},Tc=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,n){let r=this.seq;for(let s=0,a=r.length;s!==a;++s){let o=r[s];o.setValue(e,t[o.id],n)}}},yc=/(\w+)(\])?(\[|\.)?/g;Fs=class{constructor(e,t){this.seq=[],this.map={};let n=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let a=0;a<n;++a){let o=e.getActiveUniform(t,a),l=e.getUniformLocation(t,o.name);tg(o,l,this)}let r=[],s=[];for(let a of this.seq)a.type===e.SAMPLER_2D_SHADOW||a.type===e.SAMPLER_CUBE_SHADOW||a.type===e.SAMPLER_2D_ARRAY_SHADOW?r.push(a):s.push(a);r.length>0&&(this.seq=r.concat(s))}setValue(e,t,n,r){let s=this.map[t];s!==void 0&&s.setValue(e,n,r)}setOptional(e,t,n){let r=t[n];r!==void 0&&this.setValue(e,n,r)}static upload(e,t,n,r){for(let s=0,a=t.length;s!==a;++s){let o=t[s],l=n[o.id];l.needsUpdate!==!1&&o.setValue(e,l.value,r)}}static seqWithValue(e,t){let n=[];for(let r=0,s=e.length;r!==s;++r){let a=e[r];a.id in t&&n.push(a)}return n}};ng=37297,ig=0;pu=new ht;og={[Yl]:"Linear",[Zl]:"Reinhard",[Jl]:"Cineon",[Kl]:"ACESFilmic",[jl]:"AgX",[Pr]:"Neutral",[$l]:"Custom"};Ko=new z;fg=/^[ \t]*#include +<([\w\d./]+)>/gm;mg=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;_g={[Ir]:"SHADOWMAP_TYPE_PCF",[Ls]:"SHADOWMAP_TYPE_VSM"};vg={[Oi]:"ENVMAP_MODE_REFRACTION"};Mg={[lo]:"ENVMAP_BLENDING_MULTIPLY",[Nh]:"ENVMAP_BLENDING_MIX",[Dh]:"ENVMAP_BLENDING_ADD"};Eg=0,Ac=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,n){let r=this._getShaderCacheForMaterial(e);return r.has(t)===!1&&(r.add(t),t.usedTimes++),r.has(n)===!1&&(r.add(n),n.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let n of t)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,n=t.get(e);return n===void 0&&(n=new Set,t.set(e,n)),n}_getShaderStage(e){let t=this.shaderCache,n=t.get(e);return n===void 0&&(n=new Rc(e),t.set(e,n)),n}},Rc=class{constructor(e){this.id=Eg++,this.code=e,this.usedTimes=0}};Lg=0;Fg=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,Og=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,Bg=[new z(1,0,0),new z(-1,0,0),new z(0,1,0),new z(0,-1,0),new z(0,0,1),new z(0,0,-1)],zg=[new z(0,-1,0),new z(0,-1,0),new z(0,0,1),new z(0,0,-1),new z(0,-1,0),new z(0,-1,0)],bu=new Tt,Gr=new z,Mc=new z;Wg=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,Xg=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,Cc=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let n=new fr(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=n}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,n=new Sn({vertexShader:Wg,fragmentShader:Xg,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new et(new jt(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},Ic=class extends ti{constructor(e,t){super();let n=this,r=null,s=1,a=null,o="local-floor",l=1,c=null,u=null,h=null,d=null,f=null,_=null,y=typeof XRWebGLBinding<"u",g=new Cc,p={},v=t.getContextAttributes(),b=null,S=null,C=[],M=[],m=new Oe,E=null,w=null,R=new fn;R.viewport=new It;let D=new fn;D.viewport=new It;let k=[R,D],N=new ao,H=null,L=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function($){let xe=C[$];return xe===void 0&&(xe=new ws,C[$]=xe),xe.getTargetRaySpace()},this.getControllerGrip=function($){let xe=C[$];return xe===void 0&&(xe=new ws,C[$]=xe),xe.getGripSpace()},this.getHand=function($){let xe=C[$];return xe===void 0&&(xe=new ws,C[$]=xe),xe.getHandSpace()};function K($){let xe=M.indexOf($.inputSource);if(xe===-1)return;let me=C[xe];me!==void 0&&(me.update($.inputSource,$.frame,c||a),me.dispatchEvent({type:$.type,data:$.inputSource}))}function O(){r.removeEventListener("select",K),r.removeEventListener("selectstart",K),r.removeEventListener("selectend",K),r.removeEventListener("squeeze",K),r.removeEventListener("squeezestart",K),r.removeEventListener("squeezeend",K),r.removeEventListener("end",O),r.removeEventListener("inputsourceschange",X);for(let $=0;$<C.length;$++){let xe=M[$];xe!==null&&(M[$]=null,C[$].disconnect(xe))}H=null,L=null,g.reset();for(let $ in p)delete p[$];if(e.setRenderTarget(b),f=null,d=null,h=null,r=null,S=null,Le.stop(),n.isPresenting=!1,e.setPixelRatio(E),e.setSize(m.width,m.height,!1),w!==null){let $=w.camera;$.fov=w.fov,$.zoom=w.zoom,$.updateProjectionMatrix(),w=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function($){s=$,n.isPresenting===!0&&ot("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function($){o=$,n.isPresenting===!0&&ot("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return c||a},this.setReferenceSpace=function($){c=$},this.getBaseLayer=function(){return d!==null?d:f},this.getBinding=function(){return h===null&&y&&(h=new XRWebGLBinding(r,t)),h},this.getFrame=function(){return _},this.getSession=function(){return r},this.setSession=async function($){if(r=$,r!==null){if(b=e.getRenderTarget(),r.addEventListener("select",K),r.addEventListener("selectstart",K),r.addEventListener("selectend",K),r.addEventListener("squeeze",K),r.addEventListener("squeezestart",K),r.addEventListener("squeezeend",K),r.addEventListener("end",O),r.addEventListener("inputsourceschange",X),v.xrCompatible!==!0&&await t.makeXRCompatible(),E=e.getPixelRatio(),e.getSize(m),y&&"createProjectionLayer"in XRWebGLBinding.prototype){let me=null,ke=null,W=null;v.depth&&(W=v.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,me=v.stencil?ai:ei,ke=v.stencil?is:Wn);let Ze={colorFormat:t.RGBA8,depthFormat:W,scaleFactor:s};h=this.getBinding(),d=h.createProjectionLayer(Ze),r.updateRenderState({layers:[d]}),e.setPixelRatio(1),e.setSize(d.textureWidth,d.textureHeight,!1),S=new An(d.textureWidth,d.textureHeight,{format:qn,type:bn,depthTexture:new _i(d.textureWidth,d.textureHeight,ke,void 0,void 0,void 0,void 0,void 0,void 0,me),stencilBuffer:v.stencil,colorSpace:e.outputColorSpace,samples:v.antialias?4:0,resolveDepthBuffer:d.ignoreDepthValues===!1,resolveStencilBuffer:d.ignoreDepthValues===!1,storeMultisampledDepthBuffer:d.ignoreDepthValues===!1,storeMultisampledStencilBuffer:d.ignoreDepthValues===!1})}else{let me={antialias:v.antialias,alpha:!0,depth:v.depth,stencil:v.stencil,framebufferScaleFactor:s};f=new XRWebGLLayer(r,t,me),r.updateRenderState({baseLayer:f}),e.setPixelRatio(1),e.setSize(f.framebufferWidth,f.framebufferHeight,!1),S=new An(f.framebufferWidth,f.framebufferHeight,{format:qn,type:bn,colorSpace:e.outputColorSpace,stencilBuffer:v.stencil,resolveDepthBuffer:f.ignoreDepthValues===!1,resolveStencilBuffer:f.ignoreDepthValues===!1,storeMultisampledDepthBuffer:f.ignoreDepthValues===!1,storeMultisampledStencilBuffer:f.ignoreDepthValues===!1})}S.isXRRenderTarget=!0,this.setFoveation(l),c=null,a=await r.requestReferenceSpace(o),Le.setContext(r),Le.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(r!==null)return r.environmentBlendMode},this.getDepthTexture=function(){return g.getDepthTexture()};function X($){for(let xe=0;xe<$.removed.length;xe++){let me=$.removed[xe],ke=M.indexOf(me);ke>=0&&(M[ke]=null,C[ke].disconnect(me))}for(let xe=0;xe<$.added.length;xe++){let me=$.added[xe],ke=M.indexOf(me);if(ke===-1){for(let Ze=0;Ze<C.length;Ze++)if(Ze>=M.length){M.push(me),ke=Ze;break}else if(M[Ze]===null){M[Ze]=me,ke=Ze;break}if(ke===-1)break}let W=C[ke];W&&W.connect(me)}}function J($,xe){xe===null?$.matrixWorld.copy($.matrix):$.matrixWorld.multiplyMatrices(xe.matrixWorld,$.matrix),$.matrixWorldInverse.copy($.matrixWorld).invert()}this.updateCamera=function($){if(r===null)return;let xe=$.near,me=$.far;g.texture!==null&&(g.depthNear>0&&(xe=g.depthNear),g.depthFar>0&&(me=g.depthFar)),N.near=D.near=R.near=xe,N.far=D.far=R.far=me,(H!==N.near||L!==N.far)&&(r.updateRenderState({depthNear:N.near,depthFar:N.far}),H=N.near,L=N.far),N.layers.mask=$.layers.mask|6,R.layers.mask=N.layers.mask&-5,D.layers.mask=N.layers.mask&-3;let ke=$.parent,W=N.cameras;J(N,ke);for(let Ze=0;Ze<W.length;Ze++)J(W[Ze],ke);N.projectionMatrix.copy(R.projectionMatrix),N.projectionMatrixInverse.copy(R.projectionMatrixInverse),w===null&&$.isPerspectiveCamera&&(w={camera:$,fov:$.fov,zoom:$.zoom}),pe($,N,ke)};function pe($,xe,me){me===null?$.matrix.copy(xe.matrixWorld):($.matrix.copy(me.matrixWorld),$.matrix.invert(),$.matrix.multiply(xe.matrixWorld)),$.matrix.decompose($.position,$.quaternion,$.scale),$.updateMatrixWorld(!0),$.projectionMatrix.copy(xe.projectionMatrix),$.projectionMatrixInverse.copy(xe.projectionMatrixInverse),$.isPerspectiveCamera&&($.fov=Da*2*Math.atan(1/$.projectionMatrix.elements[5]),$.zoom=1)}this.getCamera=function(){return N},this.getFoveation=function(){if(!(d===null&&f===null))return l},this.setFoveation=function($){l=$,d!==null&&(d.fixedFoveation=$),f!==null&&f.fixedFoveation!==void 0&&(f.fixedFoveation=$)},this.hasDepthSensing=function(){return g.texture!==null},this.getDepthSensingMesh=function(){return g.getMesh(N)},this.getCameraTexture=function($){return p[$]};let he=null;function Ie($,xe){if(u=xe.getViewerPose(c||a),_=xe,u!==null){let me=u.views;f!==null&&(e.setRenderTargetFramebuffer(S,f.framebuffer),e.setRenderTarget(S));let ke=!1;me.length!==N.cameras.length&&(N.cameras.length=0,ke=!0);for(let Q=0;Q<me.length;Q++){let Pe=me[Q],we=null;if(f!==null)we=f.getViewport(Pe);else{let Ae=h.getViewSubImage(d,Pe);we=Ae.viewport,Q===0&&(e.setRenderTargetTextures(S,Ae.colorTexture,Ae.depthStencilTexture),e.setRenderTarget(S))}let ae=k[Q];ae===void 0&&(ae=new fn,ae.layers.enable(Q),ae.viewport=new It,k[Q]=ae),ae.matrix.fromArray(Pe.transform.matrix),ae.matrix.decompose(ae.position,ae.quaternion,ae.scale),ae.projectionMatrix.fromArray(Pe.projectionMatrix),ae.projectionMatrixInverse.copy(ae.projectionMatrix).invert(),ae.viewport.set(we.x,we.y,we.width,we.height),Q===0&&(N.matrix.copy(ae.matrix),N.matrix.decompose(N.position,N.quaternion,N.scale)),ke===!0&&N.cameras.push(ae)}let W=r.enabledFeatures;if(W&&W.includes("depth-sensing")&&r.depthUsage=="gpu-optimized"&&y){h=n.getBinding();let Q=h.getDepthInformation(me[0]);Q&&Q.isValid&&Q.texture&&g.init(Q,r.renderState)}if(W&&W.includes("camera-access")&&y){e.state.unbindTexture(),h=n.getBinding();for(let Q=0;Q<me.length;Q++){let Pe=me[Q].camera;if(Pe){let we=p[Pe];we||(we=new fr,p[Pe]=we);let ae=h.getCameraImage(Pe);we.sourceTexture=ae}}}}for(let me=0;me<C.length;me++){let ke=M[me],W=C[me];ke!==null&&W!==void 0&&W.update(ke,xe,c||a)}he&&he($,xe),xe.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:xe}),_=null}let Le=new Eu;Le.setAnimationLoop(Ie),this.setAnimationLoop=function($){he=$},this.dispose=function(){}}},qg=new Tt,Du=new ht;Du.set(-1,0,0,0,1,0,0,0,1);Jg=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),oi=null;Qo=class{constructor(e={}){let{canvas:t=Xh(),context:n=null,depth:r=!0,stencil:s=!1,alpha:a=!1,antialias:o=!1,premultipliedAlpha:l=!0,preserveDrawingBuffer:c=!1,powerPreference:u="default",failIfMajorPerformanceCaveat:h=!1,reversedDepthBuffer:d=!1,outputBufferType:f=bn}=e;this.isWebGLRenderer=!0;let _;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");_=n.getContextAttributes().alpha}else _=a;let y=f,g=new Set([_o,go,mo]),p=new Set([bn,Wn,Ds,is,uo,fo]),v=new Uint32Array(4),b=new Int32Array(4),S={textures:[],min:[],max:[],resolution:[],intensity:[]},C=null,M=null,m=[],E=[],w=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=ri,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let R=this,D=!1,k=null,N=null,H=null,L=null;this._outputColorSpace=Ot;let K=0,O=0,X=null,J=-1,pe=null,he=new It,Ie=new It,Le=null,$=new it(0),xe=0,me=t.width,ke=t.height,W=1,Ze=null,re=null,Q=new It(0,0,me,ke),Pe=new It(0,0,me,ke),we=!1,ae=new Ci,Ae=new za,Re=!1,Ve=!1,I=new Tt,q=new z,Y=new It,Z={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},V=!1;function fe(){return X===null?W:1}let P=n;function de(T,B){return t.getContext(T,B)}let ve,ye,ge,We,Me,Ne,A,x,G,ue,oe,_e,Te,se,ie,le,Be,U,ne,Ee,Se,Ue,ze;try{let T={alpha:!0,depth:r,stencil:s,antialias:o,premultipliedAlpha:l,preserveDrawingBuffer:c,powerPreference:u,failIfMajorPerformanceCaveat:h};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"188"}`),t.addEventListener("webglcontextlost",nt,!1),t.addEventListener("webglcontextrestored",Xe,!1),t.addEventListener("webglcontextcreationerror",De,!1),P===null){let B="webgl2";if(P=de(B,T),P===null)throw de(B)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Qe()}catch(T){throw t.removeEventListener("webglcontextlost",nt,!1),t.removeEventListener("webglcontextrestored",Xe,!1),t.removeEventListener("webglcontextcreationerror",De,!1),rt("WebGLRenderer: "+T.message),T}function Qe(){ve=new o0(P),ve.init(),Se=new Vg(P,ve),ye=new Km(P,ve,e,Se),ge=new Gg(P,ve),ye.reversedDepthBuffer&&d&&ge.buffers.depth.setReversed(!0),N=P.createFramebuffer(),H=P.createFramebuffer(),L=P.createFramebuffer(),We=new h0(P),Me=new Ag,Ne=new Hg(P,ve,ge,Me,ye,Se,We),A=new a0(R),x=new cf(P),Ue=new Zm(P,x),G=new l0(P,x,We,Ue),ue=new d0(P,G,x,Ue,We),U=new u0(P,ye,Ne),ie=new $m(Me),oe=new wg(R,A,ve,ye,Ue,ie),_e=new Yg(R,Me),Te=new Cg,se=new Ug(ve),Be=new Ym(R,A,ge,ue,_,l),le=new kg(R,ue,ye),ze=new Zg(P,We,ye,ge),ne=new Jm(P,ve,We),Ee=new c0(P,ve,We),We.programs=oe.programs,R.capabilities=ye,R.extensions=ve,R.properties=Me,R.renderLists=Te,R.shadowMap=le,R.state=ge,R.info=We}y!==bn&&(w=new p0(y,t.width,t.height,o,r,s));let be=new Ic(R,P);this.xr=be,this.getContext=function(){return P},this.getContextAttributes=function(){return P.getContextAttributes()},this.forceContextLoss=function(){let T=ve.get("WEBGL_lose_context");T&&T.loseContext()},this.forceContextRestore=function(){let T=ve.get("WEBGL_lose_context");T&&T.restoreContext()},this.getPixelRatio=function(){return W},this.setPixelRatio=function(T){T===void 0||T===W||(W=T,this.setSize(me,ke,!1))},this.getSize=function(T){return T.set(me,ke)},this.setSize=function(T,B,ce=!0){if(be.isPresenting){ot("WebGLRenderer: Can't change size while VR device is presenting.");return}me=T,ke=B,t.width=Math.floor(T*W),t.height=Math.floor(B*W),ce===!0&&(t.style.width=T+"px",t.style.height=B+"px"),w!==null&&w.setSize(t.width,t.height),this.setViewport(0,0,T,B)},this.getDrawingBufferSize=function(T){return T.set(me*W,ke*W).floor()},this.setDrawingBufferSize=function(T,B,ce){me=T,ke=B,W=ce,t.width=Math.floor(T*ce),t.height=Math.floor(B*ce),w!==null&&w.setSize(t.width,t.height),this.setViewport(0,0,T,B)},this.setEffects=function(T){if(y===bn){rt("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(T){for(let B=0;B<T.length;B++)if(T[B].isOutputPass===!0){ot("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}w.setEffects(T||[])},this.getCurrentViewport=function(T){return T.copy(he)},this.getViewport=function(T){return T.copy(Q)},this.setViewport=function(T,B,ce,j){T.isVector4?Q.set(T.x,T.y,T.z,T.w):Q.set(T,B,ce,j),ge.viewport(he.copy(Q).multiplyScalar(fe()).round())},this.getScissor=function(T){return T.copy(Pe)},this.setScissor=function(T,B,ce,j){T.isVector4?Pe.set(T.x,T.y,T.z,T.w):Pe.set(T,B,ce,j),ge.scissor(Ie.copy(Pe).multiplyScalar(fe()).round())},this.getScissorTest=function(){return we},this.setScissorTest=function(T){ge.setScissorTest(we=T)},this.setOpaqueSort=function(T){Ze=T},this.setTransparentSort=function(T){re=T},this.getClearColor=function(T){return T.copy(Be.getClearColor())},this.setClearColor=function(){Be.setClearColor(...arguments)},this.getClearAlpha=function(){return Be.getClearAlpha()},this.setClearAlpha=function(){Be.setClearAlpha(...arguments)},this.clear=function(T=!0,B=!0,ce=!0){let j=0;if(T){let ee=!1;if(X!==null){let Ge=X.texture.format;ee=g.has(Ge)}if(ee){let Ge=X.texture.type,Je=p.has(Ge),He=Be.getClearColor(),qe=Be.getClearAlpha(),tt=He.r,ct=He.g,vt=He.b;Je?(v[0]=tt,v[1]=ct,v[2]=vt,v[3]=qe,P.clearBufferuiv(P.COLOR,0,v)):(b[0]=tt,b[1]=ct,b[2]=vt,b[3]=qe,P.clearBufferiv(P.COLOR,0,b))}else j|=P.COLOR_BUFFER_BIT}B&&(j|=P.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),ce&&(j|=P.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),j!==0&&P.clear(j)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(T){T.setRenderer(this),k=T},this.dispose=function(){t.removeEventListener("webglcontextlost",nt,!1),t.removeEventListener("webglcontextrestored",Xe,!1),t.removeEventListener("webglcontextcreationerror",De,!1),w!==null&&w.dispose(),Be.dispose(),Te.dispose(),se.dispose(),Ne.dispose(),Me.dispose(),A.dispose(),ue.dispose(),G.dispose(),Ue.dispose(),ze.dispose(),oe.dispose(),be.dispose(),be.removeEventListener("sessionstart",_n),be.removeEventListener("sessionend",xn),F.stop()};function nt(T){T.preventDefault(),dc("WebGLRenderer: Context Lost."),D=!0}function Xe(){dc("WebGLRenderer: Context Restored."),D=!1;let T=We.autoReset,B=le.enabled,ce=le.autoUpdate,j=le.needsUpdate,ee=le.type;Qe(),We.autoReset=T,le.enabled=B,le.autoUpdate=ce,le.needsUpdate=j,le.type=ee}function De(T){rt("WebGLRenderer: A WebGL context could not be created. Reason: ",T.statusMessage)}function st(T){let B=T.target;B.removeEventListener("dispose",st),xt(B)}function xt(T){En(T),Me.remove(T)}function En(T){let B=Me.get(T).programs;B!==void 0&&(B.forEach(function(ce){oe.releaseProgram(ce)}),(T.isShaderMaterial||T.isNodeMaterial)&&oe.releaseShaderCache(T))}this.renderBufferDirect=function(T,B,ce,j,ee,Ge){B===null&&(B=Z);let Je=ee.isMesh&&ee.matrixWorld.determinantAffine()<0,He=vn(T,B,ce,j,ee);ge.setMaterial(j,Je);let qe=ce.index,tt=1;if(j.wireframe===!0){if(qe=G.getWireframeAttribute(ce),qe===void 0)return;tt=2}let ct=ce.drawRange,vt=ce.attributes.position,je=ct.start*tt,mt=(ct.start+ct.count)*tt;Ge!==null&&(je=Math.max(je,Ge.start*tt),mt=Math.min(mt,(Ge.start+Ge.count)*tt)),qe!==null?(je=Math.max(je,0),mt=Math.min(mt,qe.count)):vt!=null&&(je=Math.max(je,0),mt=Math.min(mt,vt.count));let Gt=mt-je;if(Gt<0||Gt===1/0)return;Ue.setup(ee,j,He,ce,qe);let Lt,Pt=ne;if(qe!==null&&(Lt=x.get(qe),Pt=Ee,Pt.setIndex(Lt)),ee.isMesh)j.wireframe===!0?(ge.setLineWidth(j.wireframeLinewidth*fe()),Pt.setMode(P.LINES)):Pt.setMode(P.TRIANGLES);else if(ee.isLine){let sn=j.linewidth;sn===void 0&&(sn=1),ge.setLineWidth(sn*fe()),ee.isLineSegments?Pt.setMode(P.LINES):ee.isLineLoop?Pt.setMode(P.LINE_LOOP):Pt.setMode(P.LINE_STRIP)}else ee.isPoints?Pt.setMode(P.POINTS):ee.isSprite&&Pt.setMode(P.TRIANGLES);if(ee.isBatchedMesh)if(ve.get("WEBGL_multi_draw"))Pt.renderMultiDraw(ee._multiDrawStarts,ee._multiDrawCounts,ee._multiDrawCount);else{let sn=ee._multiDrawStarts,Ke=ee._multiDrawCounts,dn=ee._multiDrawCount,At=qe?x.get(qe).bytesPerElement:1,Hi=Me.get(j).currentProgram.getUniforms();for(let rn=0;rn<dn;rn++)Hi.setValue(P,"_gl_DrawID",rn),Pt.render(sn[rn]/At,Ke[rn])}else if(ee.isInstancedMesh)Pt.renderInstances(je,Gt,ee.count);else if(ce.isInstancedBufferGeometry){let sn=ce._maxInstanceCount!==void 0?ce._maxInstanceCount:1/0,Ke=Math.min(ce.instanceCount,sn);Pt.renderInstances(je,Gt,Ke)}else Pt.render(je,Gt)};function qr(T,B,ce,j){k!==null&&T.isNodeMaterial&&k.setObject(j,T),Re===!0&&ie.setState(T,ce,!1),T.transparent===!0&&T.side===si&&T.forceSinglePass===!1?(T.side=Qt,T.needsUpdate=!0,_t(T,B,j),T.side=Fi,T.needsUpdate=!0,_t(T,B,j),T.side=si):_t(T,B,j)}this.compile=function(T,B,ce=null){ce===null&&(ce=T),k!==null&&k.renderStart(T,B,ce),M=se.get(ce),M.init(B),E.push(M),ce.traverseVisible(function(ee){ee.isLight&&ee.layers.test(B.layers)&&(M.pushLight(ee),ee.castShadow&&M.pushShadow(ee))}),T!==ce&&T.traverseVisible(function(ee){ee.isLight&&ee.layers.test(B.layers)&&(M.pushLight(ee),ee.castShadow&&M.pushShadow(ee))}),M.setupLights(),k!==null&&k.updateLights(M.state.lightsArray),Ve=this.localClippingEnabled,Re=ie.init(this.clippingPlanes,Ve),Re===!0&&ie.setGlobalState(this.clippingPlanes,B),k!==null&&le.render(M.state.shadowsArray,ce,B);let j=new Set;return T.traverse(function(ee){if(!(ee.isMesh||ee.isPoints||ee.isLine||ee.isSprite))return;let Ge=ee.material;if(Ge)if(Array.isArray(Ge))for(let Je=0;Je<Ge.length;Je++){let He=Ge[Je];qr(He,ce,B,ee),j.add(He)}else qr(Ge,ce,B,ee),j.add(Ge)}),M=E.pop(),k!==null&&k.renderEnd(),j},this.compileAsync=function(T,B,ce=null){let j=this.compile(T,B,ce);return new Promise(ee=>{function Ge(){if(j.forEach(function(Je){let qe=Me.get(Je).currentProgram;(qe===void 0||qe.isReady())&&j.delete(Je)}),j.size===0){ee(T);return}setTimeout(Ge,10)}ve.get("KHR_parallel_shader_compile")!==null?Ge():setTimeout(Ge,10)})};let Bt=null;function Si(T){Bt&&Bt(T)}function _n(){F.stop()}function xn(){F.start()}let F=new Eu;F.setAnimationLoop(Si),typeof self<"u"&&F.setContext(self),this.setAnimationLoop=function(T){Bt=T,be.setAnimationLoop(T),T===null?F.stop():F.start()},be.addEventListener("sessionstart",_n),be.addEventListener("sessionend",xn),this.render=function(T,B){if(B!==void 0&&B.isCamera!==!0){rt("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(D===!0)return;k!==null&&k.renderStart(T,B);let ce=be.enabled===!0&&be.isPresenting===!0,j=w!==null&&(X===null||ce)&&w.begin(R,X);if(T.matrixWorldAutoUpdate===!0&&T.updateMatrixWorld(),B.parent===null&&B.matrixWorldAutoUpdate===!0&&B.updateMatrixWorld(),be.enabled===!0&&be.isPresenting===!0&&(w===null||w.isCompositing()===!1)&&(be.cameraAutoUpdate===!0&&be.updateCamera(B),B=be.getCamera()),T.isScene===!0&&T.onBeforeRender(R,T,B,X),M=se.get(T,E.length),M.init(B),M.state.textureUnits=Ne.getTextureUnits(),E.push(M),I.multiplyMatrices(B.projectionMatrix,B.matrixWorldInverse),B.isArrayCamera?Ae.setFromArrayCamera(B):ae.setFromProjectionMatrix(I,Dn,B.reversedDepth),Ve=this.localClippingEnabled,Re=ie.init(this.clippingPlanes,Ve),C=Te.get(T,m.length),C.init(),m.push(C),this.info.render.frame++,be.enabled===!0&&be.isPresenting===!0){let Je=R.xr.getDepthSensingMesh();Je!==null&&te(Je,B,-1/0,R.sortObjects)}te(T,B,0,R.sortObjects),C.finish(),k!==null&&k.updateLights(M.state.lightsArray),R.sortObjects===!0&&C.sort(Ze,re),V=be.enabled===!1||be.isPresenting===!1||be.hasDepthSensing()===!1,V&&Be.addToRenderList(C,T),this.info.autoReset===!0&&this.info.reset(),Re===!0&&ie.beginShadows();let ee=M.state.shadowsArray;if(le.render(ee,T,B),Re===!0&&ie.endShadows(),(j&&w.hasRenderPass())===!1){let Je=C.opaque,He=C.transmissive;if(M.setupLights(),B.isArrayCamera){let qe=B.cameras;if(He.length>0)for(let tt=0,ct=qe.length;tt<ct;tt++){let vt=qe[tt];Fe(Je,He,T,vt)}V&&Be.render(T);for(let tt=0,ct=qe.length;tt<ct;tt++){let vt=qe[tt];Ce(C,T,vt,vt.viewport)}}else He.length>0&&Fe(Je,He,T,B),V&&Be.render(T),Ce(C,T,B)}X!==null&&O===0&&(Ne.updateMultisampleRenderTarget(X),Ne.updateRenderTargetMipmap(X)),j&&w.end(R),T.isScene===!0&&T.onAfterRender(R,T,B),Ue.resetDefaultState(),J=-1,pe=null,E.pop(),E.length>0?(M=E[E.length-1],Ne.setTextureUnits(M.state.textureUnits),Re===!0&&ie.setGlobalState(R.clippingPlanes,M.state.camera)):M=null,m.pop(),m.length>0?C=m[m.length-1]:C=null,k!==null&&k.renderEnd()};function te(T,B,ce,j){if(T.visible===!1)return;if(T.layers.test(B.layers)){if(T.isGroup)ce=T.renderOrder;else if(T.isLOD)T.autoUpdate===!0&&T.update(B);else if(T.isLight)M.pushLight(T),T.castShadow&&M.pushShadow(T);else if(T.isSprite){let Je=B.isArrayCamera?Ae:ae;if(!T.frustumCulled||T.intersectsFrustum(Je)){j&&Y.setFromMatrixPosition(T.matrixWorld).applyMatrix4(I);let He=ue.update(T),qe=T.material;qe.visible&&C.push(T,He,qe,ce,Y.z,null,B)}}else if(T.isMesh||T.isLine||T.isPoints){let Je=B.isArrayCamera?Ae:ae;if(!T.frustumCulled||T.intersectsFrustum(Je)){let He=ue.update(T),qe=T.material;if(j&&(T.boundingSphere!==void 0?(T.boundingSphere===null&&T.computeBoundingSphere(),Y.copy(T.boundingSphere.center)):(He.boundingSphere===null&&He.computeBoundingSphere(),Y.copy(He.boundingSphere.center)),Y.applyMatrix4(T.matrixWorld).applyMatrix4(I)),Array.isArray(qe)){let tt=He.groups;for(let ct=0,vt=tt.length;ct<vt;ct++){let je=tt[ct],mt=qe[je.materialIndex];mt&&mt.visible&&C.push(T,He,mt,ce,Y.z,je,B)}}else qe.visible&&C.push(T,He,qe,ce,Y.z,null,B)}}}let Ge=T.children;for(let Je=0,He=Ge.length;Je<He;Je++)te(Ge[Je],B,ce,j)}function Ce(T,B,ce,j){let{opaque:ee,transmissive:Ge,transparent:Je}=T;M.setupLightsView(ce),Re===!0&&ie.setGlobalState(R.clippingPlanes,ce),j&&ge.viewport(he.copy(j)),ee.length>0&&at(ee,B,ce),Ge.length>0&&at(Ge,B,ce),Je.length>0&&at(Je,B,ce),ge.buffers.depth.setTest(!0),ge.buffers.depth.setMask(!0),ge.buffers.color.setMask(!0),ge.setPolygonOffset(!1)}function Fe(T,B,ce,j){if((ce.isScene===!0?ce.overrideMaterial:null)!==null)return;if(M.state.transmissionRenderTarget[j.id]===void 0){let je=ve.has("EXT_color_buffer_half_float")||ve.has("EXT_color_buffer_float");M.state.transmissionRenderTarget[j.id]=new An(1,1,{generateMipmaps:!0,type:je?Xn:bn,minFilter:yi,samples:Math.max(4,ye.samples),stencilBuffer:s,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:yt.workingColorSpace})}let Ge=M.state.transmissionRenderTarget[j.id],Je=j.viewport||he;Ge.setSize(Je.z*R.transmissionResolutionScale,Je.w*R.transmissionResolutionScale);let He=R.getRenderTarget(),qe=R.getActiveCubeFace(),tt=R.getActiveMipmapLevel();R.setRenderTarget(Ge),R.getClearColor($),xe=R.getClearAlpha(),xe<1&&R.setClearColor(16777215,.5),R.clear(),V&&Be.render(ce);let ct=R.toneMapping;R.toneMapping=ri;let vt=j.viewport;if(j.viewport!==void 0&&(j.viewport=void 0),M.setupLightsView(j),Re===!0&&ie.setGlobalState(R.clippingPlanes,j),at(T,ce,j),Ne.updateMultisampleRenderTarget(Ge),Ne.updateRenderTargetMipmap(Ge),ve.has("WEBGL_multisampled_render_to_texture")===!1){let je=!1;for(let mt=0,Gt=B.length;mt<Gt;mt++){let Lt=B[mt],{object:Pt,geometry:sn,material:Ke,group:dn}=Lt;if(Ke.side===si&&Pt.layers.test(j.layers)){let At=Ke.side;Ke.side=Qt,Ke.needsUpdate=!0,pt(Pt,ce,j,sn,Ke,dn),Ke.side=At,Ke.needsUpdate=!0,je=!0}}je===!0&&(Ne.updateMultisampleRenderTarget(Ge),Ne.updateRenderTargetMipmap(Ge))}R.setRenderTarget(He,qe,tt),R.setClearColor($,xe),vt!==void 0&&(j.viewport=vt),R.toneMapping=ct}function at(T,B,ce){let j=B.isScene===!0?B.overrideMaterial:null;for(let ee=0,Ge=T.length;ee<Ge;ee++){let Je=T[ee],{object:He,geometry:qe,group:tt}=Je,ct=Je.material;ct.allowOverride===!0&&j!==null&&(ct=j),He.layers.test(ce.layers)&&pt(He,B,ce,qe,ct,tt)}}function pt(T,B,ce,j,ee,Ge){k!==null&&ee.isNodeMaterial&&k.setObject(T,ee),T.onBeforeRender(R,B,ce,j,ee,Ge),T.modelViewMatrix.multiplyMatrices(ce.matrixWorldInverse,T.matrixWorld),T.normalMatrix.getNormalMatrix(T.modelViewMatrix),ee.onBeforeRender(R,B,ce,j,T,Ge),ee.transparent===!0&&ee.side===si&&ee.forceSinglePass===!1?(ee.side=Qt,ee.needsUpdate=!0,R.renderBufferDirect(ce,B,j,ee,T,Ge),ee.side=Fi,ee.needsUpdate=!0,R.renderBufferDirect(ce,B,j,ee,T,Ge),ee.side=si):R.renderBufferDirect(ce,B,j,ee,T,Ge),T.onAfterRender(R,B,ce,j,ee,Ge)}function Nt(T){let B=0;for(let ce of T)ce.texture!==null&&B++;return B}function _t(T,B,ce){B.isScene!==!0&&(B=Z);let j=Me.get(T),ee=M.state.lights,Ge=M.state.shadowsArray,Je=ee.state.version,He=oe.getParameters(T,ee.state,Ge,B,ce,M.state.lightProbeGridArray),qe=oe.getProgramCacheKey(He),tt=j.programs;j.environment=T.isMeshStandardMaterial||T.isMeshLambertMaterial||T.isMeshPhongMaterial?B.environment:null,j.fog=B.fog;let ct=T.isMeshStandardMaterial||T.isMeshLambertMaterial&&!T.envMap||T.isMeshPhongMaterial&&!T.envMap;j.envMap=A.get(T.envMap||j.environment,ct),j.envMapRotation=j.environment!==null&&T.envMap===null?B.environmentRotation:T.envMapRotation,tt===void 0&&(T.addEventListener("dispose",st),tt=new Map,j.programs=tt,j.programVariants=new Map);let vt=tt.get(qe);if(vt!==void 0){if(j.currentProgram===vt&&j.lightsStateVersion===Je)return Dt(T,He),vt}else He.uniforms=oe.getUniforms(T),k!==null&&T.isNodeMaterial&&k.build(T,ce,He),T.onBeforeCompile(He,R),vt=oe.acquireProgram(He,qe),tt.set(qe,vt),j.uniforms=He.uniforms;let je=j.uniforms;return(!T.isShaderMaterial&&!T.isRawShaderMaterial||T.clipping===!0)&&(je.clippingPlanes=ie.uniform),Dt(T,He),j.needsLights=nn(T),j.lightsStateVersion=Je,j.needsLights&&(je.ambientLightColor.value=ee.state.ambient,je.sunLights.value=ee.state.sun,je.sunLightShadows.value=ee.state.sunShadow,je.directionalLights.value=ee.state.directional,je.directionalLightShadows.value=ee.state.directionalShadow,je.spotLights.value=ee.state.spot,je.spotLightShadows.value=ee.state.spotShadow,je.rectAreaLights.value=ee.state.rectArea,je.ltc_1.value=ee.state.rectAreaLTC1,je.ltc_2.value=ee.state.rectAreaLTC2,je.pointLights.value=ee.state.point,je.pointLightShadows.value=ee.state.pointShadow,je.hemisphereLights.value=ee.state.hemi,je.sunShadowMatrix.value=ee.state.sunShadowMatrix,je.sunShadowCascade.value=ee.state.sunShadowCascade,je.directionalShadowMatrix.value=ee.state.directionalShadowMatrix,je.spotLightMatrix.value=ee.state.spotLightMatrix,je.spotLightMap.value=ee.state.spotLightMap,je.pointShadowMatrix.value=ee.state.pointShadowMatrix),j.numLightProbeGrids=Nt(M.state.lightProbeGridArray),j.currentProgram=vt,j.uniformsList=null,vt}function Jt(T,B,ce,j,ee){let Ge=Me.get(T),Je=Ge.currentProgram.id+","+j+","+ee,He=Ge.programVariants.get(Je);return He===void 0?(He=_t(T,B,ce),Ge.programVariants.set(Je,He)):(Ge.currentProgram=He,Ge.uniformsList=null,Ge.outputColorSpace=j,Ge.toneMapping=ee),He}function Kt(T){if(T.uniformsList===null){let B=T.currentProgram.getUniforms();T.uniformsList=Fs.seqWithValue(B.seq,T.uniforms)}return T.uniformsList}function Dt(T,B){let ce=Me.get(T);ce.outputColorSpace=B.outputColorSpace,ce.batching=B.batching,ce.batchingColor=B.batchingColor,ce.instancing=B.instancing,ce.instancingColor=B.instancingColor,ce.instancingMorph=B.instancingMorph,ce.skinning=B.skinning,ce.morphTargets=B.morphTargets,ce.morphNormals=B.morphNormals,ce.morphColors=B.morphColors,ce.morphTargetsCount=B.morphTargetsCount,ce.numClippingPlanes=B.numClippingPlanes,ce.numIntersection=B.numClipIntersection,ce.vertexAlphas=B.vertexAlphas,ce.vertexTangents=B.vertexTangents,ce.toneMapping=B.toneMapping}function vn(T,B,ce,j,ee){B.isScene!==!0&&(B=Z),Ne.resetTextureUnits();let Ge=B.fog,Je=j.isMeshStandardMaterial||j.isMeshLambertMaterial||j.isMeshPhongMaterial?B.environment:null,He=X===null?R.outputColorSpace:X.isXRRenderTarget===!0?X.texture.colorSpace:yt.workingColorSpace,qe=j.isMeshStandardMaterial||j.isMeshLambertMaterial&&!j.envMap||j.isMeshPhongMaterial&&!j.envMap,tt=A.get(j.envMap||Je,qe),ct=j.vertexColors===!0&&!!ce.attributes.color&&ce.attributes.color.itemSize===4,vt=!!ce.attributes.tangent&&(!!j.normalMap||j.anisotropy>0),je=!!ce.morphAttributes.position,mt=!!ce.morphAttributes.normal,Gt=!!ce.morphAttributes.color,Lt=ri;j.toneMapped&&(X===null||X.isXRRenderTarget===!0)&&(Lt=R.toneMapping);let Pt=ce.morphAttributes.position||ce.morphAttributes.normal||ce.morphAttributes.color,sn=Pt!==void 0?Pt.length:0,Ke=Me.get(j),dn=M.state.lights;if(Re===!0&&(Ve===!0||T!==pe)){let Ut=T===pe&&j.id===J;ie.setState(j,T,Ut)}let At=!1,Hi=!1;j.version===Ke.__version?Ke.needsLights&&Ke.lightsStateVersion!==dn.state.version||ee.isBatchedMesh&&Ke.batching===!1||!ee.isBatchedMesh&&Ke.batching===!0||ee.isBatchedMesh&&Ke.batchingColor===!0&&ee._colorsTexture===null||ee.isBatchedMesh&&Ke.batchingColor===!1&&ee._colorsTexture!==null||ee.isInstancedMesh&&Ke.instancing===!1||!ee.isInstancedMesh&&Ke.instancing===!0||ee.isSkinnedMesh&&Ke.skinning===!1||!ee.isSkinnedMesh&&Ke.skinning===!0||ee.isInstancedMesh&&Ke.instancingColor===!0&&ee.instanceColor===null||ee.isInstancedMesh&&Ke.instancingColor===!1&&ee.instanceColor!==null||ee.isInstancedMesh&&Ke.instancingMorph===!0&&ee.morphTexture===null||ee.isInstancedMesh&&Ke.instancingMorph===!1&&ee.morphTexture!==null||Ke.envMap!==tt||j.fog===!0&&Ke.fog!==Ge||Ke.numClippingPlanes!==void 0&&(Ke.numClippingPlanes!==ie.numPlanes||Ke.numIntersection!==ie.numIntersection)||Ke.vertexAlphas!==ct||Ke.vertexTangents!==vt||Ke.morphTargets!==je||Ke.morphNormals!==mt||Ke.morphColors!==Gt||Ke.morphTargetsCount!==sn||Ke.numLightProbeGrids!==Nt(M.state.lightProbeGridArray)?At=!0:(Ke.outputColorSpace!==He||Ke.toneMapping!==Lt)&&(Hi=!0):(At=!0,Ke.__version=j.version);let rn=Ke.currentProgram;(At===!0||Hi===!0)&&(rn=Hi===!0?Jt(j,B,ee,He,Lt):_t(j,B,ee),k&&j.isNodeMaterial&&k.onUpdateProgram(j,rn,Ke));let Yr=!1,bi=!1,Vi=!1,Et=rn.getUniforms(),$t=Ke.uniforms;if(ge.useProgram(rn.program)&&(Yr=!0,bi=!0,Vi=!0),j.id!==J&&(J=j.id,bi=!0),Yr||pe!==T){ge.buffers.depth.getReversed()&&T.reversedDepth!==!0&&(T._reversedDepth=!0,T.updateProjectionMatrix()),Et.setValue(P,"projectionMatrix",T.projectionMatrix),Et.setValue(P,"viewMatrix",T.matrixWorldInverse);let qt=Et.map.cameraPosition;qt!==void 0&&qt.setValue(P,q.setFromMatrixPosition(T.matrixWorld)),ye.logarithmicDepthBuffer&&Et.setValue(P,"logDepthBufFC",2/(Math.log(T.far+1)/Math.LN2)),(j.isMeshPhongMaterial||j.isMeshToonMaterial||j.isMeshLambertMaterial||j.isMeshBasicMaterial||j.isMeshStandardMaterial||j.isShaderMaterial)&&Et.setValue(P,"isOrthographic",T.isOrthographicCamera===!0),pe!==T&&(pe=T,bi=!0,Vi=!0)}if(Ke.needsLights&&(dn.state.sunShadowMap.length>0&&Et.setValue(P,"sunShadowMap",dn.state.sunShadowMap,Ne),dn.state.directionalShadowMap.length>0&&Et.setValue(P,"directionalShadowMap",dn.state.directionalShadowMap,Ne),dn.state.spotShadowMap.length>0&&Et.setValue(P,"spotShadowMap",dn.state.spotShadowMap,Ne),dn.state.pointShadowMap.length>0&&Et.setValue(P,"pointShadowMap",dn.state.pointShadowMap,Ne)),ee.isSkinnedMesh){Et.setOptional(P,ee,"bindMatrix"),Et.setOptional(P,ee,"bindMatrixInverse");let Ut=ee.skeleton;Ut&&(Ut.boneTexture===null&&Ut.computeBoneTexture(),Et.setValue(P,"boneTexture",Ut.boneTexture,Ne))}ee.isBatchedMesh&&(Et.setOptional(P,ee,"batchingTexture"),Et.setValue(P,"batchingTexture",ee._matricesTexture,Ne),Et.setOptional(P,ee,"batchingIdTexture"),Et.setValue(P,"batchingIdTexture",ee._indirectTexture,Ne),Et.setOptional(P,ee,"batchingColorTexture"),ee._colorsTexture!==null&&Et.setValue(P,"batchingColorTexture",ee._colorsTexture,Ne));let Bn=ce.morphAttributes;if((Bn.position!==void 0||Bn.normal!==void 0||Bn.color!==void 0)&&U.update(ee,ce,rn),(bi||Ke.receiveShadow!==ee.receiveShadow)&&(Ke.receiveShadow=ee.receiveShadow,Et.setValue(P,"receiveShadow",ee.receiveShadow)),(j.isMeshStandardMaterial||j.isMeshLambertMaterial||j.isMeshPhongMaterial)&&j.envMap===null&&B.environment!==null&&($t.envMapIntensity.value=B.environmentIntensity),$t.dfgLUT!==void 0&&($t.dfgLUT.value=Kg()),bi){if(Et.setValue(P,"toneMappingExposure",R.toneMappingExposure),Ke.needsLights&&Vt($t,Vi),Ge&&j.fog===!0&&_e.refreshFogUniforms($t,Ge),_e.refreshMaterialUniforms($t,j,W,ke,M.state.transmissionRenderTarget[T.id]),Ke.needsLights&&Ke.numLightProbeGrids>0){let Ut=S,qt=0;for(let Jn of M.state.lightProbeGridArray)Jn.texture!==null&&(Ut.textures[qt]=Jn.texture,Ut.min[qt]=Jn.boundingBox.min,Ut.max[qt]=Jn.boundingBox.max,Ut.resolution[qt]=Jn.resolution,Ut.intensity[qt]=Jn.intensity,qt++);for(let Jn in Ut)Ut[Jn].length=qt;$t.probesSH.value=Ut.textures,$t.probesMin.value=Ut.min,$t.probesMax.value=Ut.max,$t.probesResolution.value=Ut.resolution,$t.probesIntensity.value=Ut.intensity}Fs.upload(P,Kt(Ke),$t,Ne)}if(j.isShaderMaterial&&j.uniformsNeedUpdate===!0&&(Fs.upload(P,Kt(Ke),$t,Ne),j.uniformsNeedUpdate=!1),j.isSpriteMaterial&&Et.setValue(P,"center",ee.center),Et.setValue(P,"modelViewMatrix",ee.modelViewMatrix),Et.setValue(P,"normalMatrix",ee.normalMatrix),Et.setValue(P,"modelMatrix",ee.matrixWorld),j.uniformsGroups!==void 0){let Ut=j.uniformsGroups;for(let qt=0,Jn=Ut.length;qt<Jn;qt++){let Lc=Ut[qt];ze.update(Lc,rn),ze.bind(Lc,rn)}}return rn}function Vt(T,B){T.ambientLightColor.needsUpdate=B,T.sunLights.needsUpdate=B,T.sunLightShadows.needsUpdate=B,T.directionalLights.needsUpdate=B,T.directionalLightShadows.needsUpdate=B,T.pointLights.needsUpdate=B,T.pointLightShadows.needsUpdate=B,T.spotLights.needsUpdate=B,T.spotLightShadows.needsUpdate=B,T.rectAreaLights.needsUpdate=B,T.hemisphereLights.needsUpdate=B}function nn(T){return T.isMeshLambertMaterial||T.isMeshToonMaterial||T.isMeshPhongMaterial||T.isMeshStandardMaterial||T.isShadowMaterial||T.isShaderMaterial&&T.lights===!0}this.getActiveCubeFace=function(){return K},this.getActiveMipmapLevel=function(){return O},this.getRenderTarget=function(){return X},this.setRenderTargetTextures=function(T,B,ce){let j=Me.get(T);j.__autoAllocateDepthBuffer=T.resolveDepthBuffer===!1,j.__autoAllocateDepthBuffer===!1&&(j.__useRenderToTexture=!1),Me.get(T.texture).__webglTexture=B,Me.get(T.depthTexture).__webglTexture=j.__autoAllocateDepthBuffer?void 0:ce,j.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(T,B){let ce=Me.get(T);ce.__webglFramebuffer=B,ce.__useDefaultFramebuffer=B===void 0},this.setRenderTarget=function(T,B=0,ce=0){X=T,K=B,O=ce;let j=null,ee=!1,Ge=!1;if(T){let He=Me.get(T);if(He.__useDefaultFramebuffer!==void 0){ge.bindFramebuffer(P.FRAMEBUFFER,He.__webglFramebuffer),he.copy(T.viewport),Ie.copy(T.scissor),Le=T.scissorTest,ge.viewport(he),ge.scissor(Ie),ge.setScissorTest(Le),J=-1;return}else if(He.__webglFramebuffer===void 0)Ne.setupRenderTarget(T);else if(He.__hasExternalTextures)Ne.rebindTextures(T,Me.get(T.texture).__webglTexture,Me.get(T.depthTexture).__webglTexture);else if(T.depthBuffer){let ct=T.depthTexture;if(He.__boundDepthTexture!==ct){if(ct!==null&&Me.has(ct)&&(T.width!==ct.image.width||T.height!==ct.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");Ne.setupDepthRenderbuffer(T)}}let qe=T.texture;(qe.isData3DTexture||qe.isDataArrayTexture||qe.isCompressedArrayTexture)&&(Ge=!0);let tt=Me.get(T).__webglFramebuffer;T.isWebGLCubeRenderTarget?(Array.isArray(tt[B])?j=tt[B][ce]:j=tt[B],ee=!0):T.samples>0&&Ne.useMultisampledRTT(T)===!1?j=Me.get(T).__webglMultisampledFramebuffer:Array.isArray(tt)?j=tt[ce]:j=tt,he.copy(T.viewport),Ie.copy(T.scissor),Le=T.scissorTest}else he.copy(Q).multiplyScalar(W).round(),Ie.copy(Pe).multiplyScalar(W).round(),Le=we;if(ce!==0&&(j=N),ge.bindFramebuffer(P.FRAMEBUFFER,j)&&ge.drawBuffers(T,j),ge.viewport(he),ge.scissor(Ie),ge.setScissorTest(Le),ee){let He=Me.get(T.texture);P.framebufferTexture2D(P.FRAMEBUFFER,P.COLOR_ATTACHMENT0,P.TEXTURE_CUBE_MAP_POSITIVE_X+B,He.__webglTexture,ce)}else if(Ge){let He=B;for(let qe=0;qe<T.textures.length;qe++){let tt=Me.get(T.textures[qe]);P.framebufferTextureLayer(P.FRAMEBUFFER,P.COLOR_ATTACHMENT0+qe,tt.__webglTexture,ce,He)}}else if(T!==null&&ce!==0){let He=Me.get(T.texture);P.framebufferTexture2D(P.FRAMEBUFFER,P.COLOR_ATTACHMENT0,P.TEXTURE_2D,He.__webglTexture,ce)}J=-1};function Xt(T){let B=Me.get(T);return(B.__readFormat!==T.format||B.__readType!==T.type)&&(B.__readFormat=T.format,B.__readType=T.type,B.__formatReadable=ye.textureFormatReadable(T.format),B.__typeReadable=ye.textureTypeReadable(T.type)),B}this.readRenderTargetPixels=function(T,B,ce,j,ee,Ge,Je,He=0){if(!(T&&T.isWebGLRenderTarget)){rt("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let qe=Me.get(T).__webglFramebuffer;if(T.isWebGLCubeRenderTarget&&Je!==void 0&&(qe=qe[Je]),Array.isArray(qe)&&(qe=qe[0]),qe){let tt=ge.getBoundFramebuffer(P.READ_FRAMEBUFFER);ge.bindFramebuffer(P.READ_FRAMEBUFFER,qe);try{let ct=T.textures[He],vt=ct.format,je=ct.type;T.textures.length>1&&P.readBuffer(P.COLOR_ATTACHMENT0+He);let mt=Xt(ct);if(mt.__formatReadable===!1){rt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(mt.__typeReadable===!1){rt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}B>=0&&B<=T.width-j&&ce>=0&&ce<=T.height-ee&&P.readPixels(B,ce,j,ee,Se.convert(vt),Se.convert(je),Ge)}finally{ge.bindFramebuffer(P.READ_FRAMEBUFFER,tt)}}},this.readRenderTargetPixelsAsync=async function(T,B,ce,j,ee,Ge,Je,He=0){if(!(T&&T.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let qe=Me.get(T).__webglFramebuffer;if(T.isWebGLCubeRenderTarget&&Je!==void 0&&(qe=qe[Je]),Array.isArray(qe)&&(qe=qe[0]),qe)if(B>=0&&B<=T.width-j&&ce>=0&&ce<=T.height-ee){let tt=ge.getBoundFramebuffer(P.READ_FRAMEBUFFER);ge.bindFramebuffer(P.READ_FRAMEBUFFER,qe);let ct=T.textures[He],vt=ct.format,je=ct.type;T.textures.length>1&&P.readBuffer(P.COLOR_ATTACHMENT0+He);let mt=Xt(ct);if(mt.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(mt.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let Gt=P.createBuffer();P.bindBuffer(P.PIXEL_PACK_BUFFER,Gt),P.bufferData(P.PIXEL_PACK_BUFFER,Ge.byteLength,P.STREAM_READ),P.readPixels(B,ce,j,ee,Se.convert(vt),Se.convert(je),0),P.bindBuffer(P.PIXEL_PACK_BUFFER,null),ge.bindFramebuffer(P.READ_FRAMEBUFFER,tt);let Lt=P.fenceSync(P.SYNC_GPU_COMMANDS_COMPLETE,0);return P.flush(),await Yh(P,Lt,4),P.bindBuffer(P.PIXEL_PACK_BUFFER,Gt),P.getBufferSubData(P.PIXEL_PACK_BUFFER,0,Ge),P.bindBuffer(P.PIXEL_PACK_BUFFER,null),P.deleteBuffer(Gt),P.deleteSync(Lt),Ge}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(T,B=null,ce=0){let j=Math.pow(2,-ce),ee=Math.floor(T.image.width*j),Ge=Math.floor(T.image.height*j),Je=B!==null?B.x:0,He=B!==null?B.y:0;Ne.setTexture2D(T,0),ge.activeTexture(P.TEXTURE0),P.copyTexSubImage2D(P.TEXTURE_2D,ce,0,0,Je,He,ee,Ge),ge.unbindTexture()},this.copyTextureToTexture=function(T,B,ce=null,j=null,ee=0,Ge=0){let Je,He,qe,tt,ct,vt,je,mt,Gt,Lt=T.isCompressedTexture?T.mipmaps[Ge]:T.image;if(ce!==null)Je=ce.max.x-ce.min.x,He=ce.max.y-ce.min.y,qe=ce.isBox3?ce.max.z-ce.min.z:1,tt=ce.min.x,ct=ce.min.y,vt=ce.isBox3?ce.min.z:0;else{let Et=Math.pow(2,-ee);Je=Math.floor(T.width*Et),He=Math.floor(T.height*Et),T.isDataArrayTexture?qe=Lt.depth:T.isData3DTexture?qe=Math.floor(Lt.depth*Et):qe=1,tt=0,ct=0,vt=0}j!==null?(je=j.x,mt=j.y,Gt=j.z):(je=0,mt=0,Gt=0);let Pt=Se.convert(B.format),sn=Se.convert(B.type),Ke;B.isData3DTexture?(Ne.setTexture3D(B,0),Ke=P.TEXTURE_3D):B.isDataArrayTexture||B.isCompressedArrayTexture?(Ne.setTexture2DArray(B,0),Ke=P.TEXTURE_2D_ARRAY):(Ne.setTexture2D(B,0),Ke=P.TEXTURE_2D),ge.activeTexture(P.TEXTURE0),ge.pixelStorei(P.UNPACK_FLIP_Y_WEBGL,B.flipY),ge.pixelStorei(P.UNPACK_PREMULTIPLY_ALPHA_WEBGL,B.premultiplyAlpha),ge.pixelStorei(P.UNPACK_ALIGNMENT,B.unpackAlignment);let dn=ge.getParameter(P.UNPACK_ROW_LENGTH),At=ge.getParameter(P.UNPACK_IMAGE_HEIGHT),Hi=ge.getParameter(P.UNPACK_SKIP_PIXELS),rn=ge.getParameter(P.UNPACK_SKIP_ROWS),Yr=ge.getParameter(P.UNPACK_SKIP_IMAGES);ge.pixelStorei(P.UNPACK_ROW_LENGTH,Lt.width),ge.pixelStorei(P.UNPACK_IMAGE_HEIGHT,Lt.height),ge.pixelStorei(P.UNPACK_SKIP_PIXELS,tt),ge.pixelStorei(P.UNPACK_SKIP_ROWS,ct),ge.pixelStorei(P.UNPACK_SKIP_IMAGES,vt);let bi=T.isDataArrayTexture||T.isData3DTexture,Vi=B.isDataArrayTexture||B.isData3DTexture;if(T.isDepthTexture){let Et=Me.get(T),$t=Me.get(B),Bn=Me.get(Et.__renderTarget),Ut=Me.get($t.__renderTarget);ge.bindFramebuffer(P.READ_FRAMEBUFFER,Bn.__webglFramebuffer),ge.bindFramebuffer(P.DRAW_FRAMEBUFFER,Ut.__webglFramebuffer);for(let qt=0;qt<qe;qt++)bi&&(P.framebufferTextureLayer(P.READ_FRAMEBUFFER,P.COLOR_ATTACHMENT0,Me.get(T).__webglTexture,ee,vt+qt),P.framebufferTextureLayer(P.DRAW_FRAMEBUFFER,P.COLOR_ATTACHMENT0,Me.get(B).__webglTexture,Ge,Gt+qt)),P.blitFramebuffer(tt,ct,tt+Je,ct+He,je,mt,je+Je,mt+He,P.DEPTH_BUFFER_BIT,P.NEAREST);ge.bindFramebuffer(P.READ_FRAMEBUFFER,null),ge.bindFramebuffer(P.DRAW_FRAMEBUFFER,null)}else if(ee!==0||T.isRenderTargetTexture||Me.has(T)){let Et=Me.get(T),$t=Me.get(B);ge.bindFramebuffer(P.READ_FRAMEBUFFER,H),ge.bindFramebuffer(P.DRAW_FRAMEBUFFER,L);for(let Bn=0;Bn<qe;Bn++)bi?P.framebufferTextureLayer(P.READ_FRAMEBUFFER,P.COLOR_ATTACHMENT0,Et.__webglTexture,ee,vt+Bn):P.framebufferTexture2D(P.READ_FRAMEBUFFER,P.COLOR_ATTACHMENT0,P.TEXTURE_2D,Et.__webglTexture,ee),Vi?P.framebufferTextureLayer(P.DRAW_FRAMEBUFFER,P.COLOR_ATTACHMENT0,$t.__webglTexture,Ge,Gt+Bn):P.framebufferTexture2D(P.DRAW_FRAMEBUFFER,P.COLOR_ATTACHMENT0,P.TEXTURE_2D,$t.__webglTexture,Ge),ee!==0?P.blitFramebuffer(tt,ct,tt+Je,ct+He,je,mt,je+Je,mt+He,P.COLOR_BUFFER_BIT,P.NEAREST):Vi?P.copyTexSubImage3D(Ke,Ge,je,mt,Gt+Bn,tt,ct,Je,He):P.copyTexSubImage2D(Ke,Ge,je,mt,tt,ct,Je,He);ge.bindFramebuffer(P.READ_FRAMEBUFFER,null),ge.bindFramebuffer(P.DRAW_FRAMEBUFFER,null)}else Vi?T.isDataTexture||T.isData3DTexture?P.texSubImage3D(Ke,Ge,je,mt,Gt,Je,He,qe,Pt,sn,Lt.data):B.isCompressedArrayTexture?P.compressedTexSubImage3D(Ke,Ge,je,mt,Gt,Lt.width,Lt.height,qe,Pt,Lt.data):P.texSubImage3D(Ke,Ge,je,mt,Gt,Je,He,qe,Pt,sn,Lt):T.isDataTexture?P.texSubImage2D(P.TEXTURE_2D,Ge,je,mt,Je,He,Pt,sn,Lt.data):T.isCompressedTexture?P.compressedTexSubImage2D(P.TEXTURE_2D,Ge,je,mt,Lt.width,Lt.height,Pt,Lt.data):P.texSubImage2D(P.TEXTURE_2D,Ge,je,mt,Je,He,Pt,sn,Lt);ge.pixelStorei(P.UNPACK_ROW_LENGTH,dn),ge.pixelStorei(P.UNPACK_IMAGE_HEIGHT,At),ge.pixelStorei(P.UNPACK_SKIP_PIXELS,Hi),ge.pixelStorei(P.UNPACK_SKIP_ROWS,rn),ge.pixelStorei(P.UNPACK_SKIP_IMAGES,Yr),Ge===0&&B.generateMipmaps===!0&&B.mipmapsAutoUpdate===!0&&P.generateMipmap(Ke),ge.unbindTexture()},this.initRenderTarget=function(T){Me.get(T).__webglFramebuffer===void 0&&Ne.setupRenderTarget(T)},this.initTexture=function(T){T.isCubeTexture?Ne.setTextureCube(T,0):T.isData3DTexture?Ne.setTexture3D(T,0):T.isDataArrayTexture||T.isCompressedArrayTexture?Ne.setTexture2DArray(T,0):Ne.setTexture2D(T,0),ge.unbindTexture()},this.resetState=function(){K=0,O=0,X=null,ge.reset(),Ue.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Dn}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=yt._getDrawingBufferColorSpace(e),t.unpackColorSpace=yt._getUnpackColorSpace()}}});var Ct,lt,$e,ft,zi,Fu,Un,wt,Fn,Uu,Zn,ki,Mi,Gs,Hs=Zr(()=>{ks();Ct=(i=0,e=0,t=0)=>new z(i,e,t),lt=(i,e=0,t=1)=>Math.max(e,Math.min(t,i)),$e=(i,e,t)=>i+(e-i)*t,ft=i=>(i=lt(i),i*i*(3-2*i)),zi=i=>1-(1-lt(i))**3,Fu=i=>lt(i)**2,Un=i=>{i=lt(i);let e=1.9;return 1+(e+1)*(i-1)**3+e*(i-1)**2},wt=(i,e,t)=>lt((i-e)/(t-e)),Fn=i=>{let e=i*1103515245+12345>>>0;return()=>{e=e+1831565813>>>0;let t=Math.imul(e^e>>>15,1|e);return t=t+Math.imul(t^t>>>7,61|t)^t,((t^t>>>14)>>>0)/4294967296}},Uu=Math.PI/180,Zn=i=>Math.log(Math.tan(Math.PI/4+i*Uu/2))/Uu,ki=i=>((i+150+540)%360+360)%360-180,Mi=i=>-Zn(i),Gs=`
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
`});var Wu={};Zu(Wu,{hud:()=>i_});function i_(i,e,t,{P:n,O:r,G:s,act:a,fl:o,real:l,peso:c,TL:u}){let h=e/1920,d="#1a1730",f=w=>`${Math.round(w*h)}px Li`;i.lineJoin="round";let _=(w,R,D,k,N="#fff",H={})=>{i.font=f(k),i.textAlign=H.al||"center",i.textBaseline="middle",i.lineWidth=k*.24*h,i.strokeStyle=d,i.fillStyle="rgba(10,8,30,.45)",i.save(),i.globalAlpha*=.8,i.fillText(w,R,D+k*.1*h),i.restore(),i.strokeText(w,R,D+k*.03*h),i.fillStyle=N,i.fillText(w,R,D)},y=(w,R,D,k,N)=>{i.save(),i.globalAlpha*=.28,i.fillStyle="#04101c",i.beginPath(),i.roundRect(w,R+9*h,D,k,N),i.fill(),i.restore(),i.fillStyle="#fff6e2",i.beginPath(),i.roundRect(w,R,D,k,N),i.fill(),i.strokeStyle="#15233f",i.lineWidth=8*h,i.stroke()},g=(w,R,D,k,N={})=>{i.font=f(k),i.textAlign=N.al||"center",i.textBaseline="middle",i.fillStyle=N.c||"#15233f",i.fillText(w,R,D)},p=(w,R,D,k,N,H,L=.86)=>{i.save(),i.globalAlpha*=L,i.fillStyle=H,i.beginPath(),i.roundRect(w,R,D,k,N),i.fill(),i.restore()},v=w=>w>=999.95?Math.floor(w/1e3)+","+String((w%1e3).toFixed(1)).padStart(5,"0")+" KG":w>=1?w.toFixed(1)+" KG":w>=.0095?Math.round(w*1e3)+" G":(w*1e3).toFixed(w*1e3<1?1:0)+" G",b=w=>Math.round(w).toLocaleString("en-US"),S={US:"UNITED STATES",CD:"DR CONGO",KR:"SOUTH KOREA",NL:"NETHERLANDS",RU:"RUSSIA",VA:"VATICAN CITY",GL:"GREENLAND"},C=w=>S[w]||s[w].n.toUpperCase(),M=(w,R,D,k)=>{let N=o[w],H=k*.667;i.save(),i.beginPath(),i.roundRect(R,D,k,H,8*h),i.lineWidth=7*h,i.strokeStyle="#fff",i.stroke(),i.clip();let L=N.width/N.height,K=L>1.5?N.height*1.5:N.width,O=L>1.5?N.height:N.width/1.5;i.drawImage(N,(N.width-K)/2,(N.height-O)/2,K,O,R,D,k,H),i.restore()},m=(w,R,D)=>Math.min(Un((w-R)/.28),1-ft((w-D+.16)/.16)),E=n.cards.filter(w=>!w.vivo||1).map(w=>({t:w.t0+.9,c:w.c,k:s[w.c].w})).sort((w,R)=>w.t-R.t);return(w,R)=>{let D=0;for(let L of n.cards){if(w<L.t0||w>L.t1)continue;D=1;let K=m(w,L.t0,L.t1),O=s[L.c].w,X=L.vivo?0:zi((w-L.t0)/.7),J=L.vivo?Math.min(O,l(w)):O*X;i.save(),i.translate(56*h,(48-300*(1-K))*h);let pe=560*h,he=236*h;y(0,0,pe,he,30*h),M(L.c,26*h,26*h,108*h),i.textAlign="left";let Ie=50;i.font=f(Ie);let Le=C(L.c);for(;i.measureText(Le).width>380*h;)Ie-=2,i.font=f(Ie);g(Le,158*h,L.sub?50*h:62*h,Ie,{al:"left"}),L.sub&&g(L.sub,158*h,90*h,27,{al:"left",c:"#2f6fb0"});let $=L.vivo||X<1?1+.02*Math.sin(w*40):1;_(v(J),30*h,146*h,86*$,J>1300?"#ff5a5a":"#ffd84a",{al:"left"});let xe=b(O*1e6)+" PEOPLE";(!L.vivo||w>L.t0+5)&&g(xe,32*h,207*h,30,{al:"left",c:"#5a6478"}),i.restore()}let k=n.ov.find(L=>L[0]=="gente"&&w>L[1]&&w<L[2]);if((D||k)&&w<r.tB){let L=l(w),K=e-92*h,O=170*h,X=t-340*h;p(K-12*h,O-12*h,64*h,X+24*h,30*h,d,.86);let J=he=>O+X-X*lt(he/1600),pe=L>1300?"#ff4d5a":L>900?"#ffc83d":"#4ccf6a";if(i.fillStyle="#3a3558",i.beginPath(),i.roundRect(K,O,40*h,X,18*h),i.fill(),i.save(),i.beginPath(),i.roundRect(K,O,40*h,X,18*h),i.clip(),i.fillStyle=pe,i.fillRect(K,J(L),40*h,X),i.restore(),i.strokeStyle="#ff4d5a",i.lineWidth=7*h,i.beginPath(),i.moveTo(K-24*h,J(1477)),i.lineTo(K+56*h,J(1477)),i.stroke(),_("1,477",K-30*h,J(1477),36,"#ff6b6b",{al:"right"}),L<1390){let he=null;for(let Ie of E)Ie.t<=w&&(!he||Ie.k>he.k)&&(he=Ie);he&&he.k>L+2&&(M(he.c,K-70*h,J(he.k)-17*h,50*h),i.strokeStyle="#fff",i.lineWidth=4*h,i.beginPath(),i.moveTo(K-14*h,J(he.k)),i.lineTo(K+40*h,J(he.k)),i.stroke())}}if(k&&w<n.A("f14")+.6){let L=r.cuenta(w),K=r.crowd.slice(0,L).reduce((X,J)=>X+s[J].w,0),O=m(w,k[1],k[2]);i.save(),i.translate(56*h,(48-260*(1-O))*h),y(0,0,560*h,206*h,30*h),g(L+(L==1?" COUNTRY":" COUNTRIES"),32*h,58*h,56,{al:"left"}),_(v(K),30*h,146*h,96,"#ffd84a",{al:"left"}),i.restore()}for(let L of n.ov){if(w<L[1]||w>L[2])continue;let K=m(w,L[1],L[2]);if(L[0]=="serie"){let[,O,X,J,pe,he,Ie]=L,Le=ft(wt(w,he,Ie)),$=pe.length-1,xe=Le*$,me=Math.min($-1,Math.floor(xe)),ke=xe-me,W=Math.round($e(pe[me][0],pe[me+1][0],ke)),Ze=$e(pe[me][1],pe[me+1][1],ke);i.save(),i.translate(e/2,(118-260*(1-K))*h),y(-430*h,-84*h,860*h,190*h,34*h),_(W,-225*h,-2*h,120,W>2026?"#9fe0ff":"#fff"),_(Ze.toFixed(1)+" KG",190*h,-2*h,92,Ze>=pe[0][1]?"#ffd84a":"#ff8a8a"),g(W>2026?"UN PROJECTION":C(J),0,80*h,32,{c:"#5a6478"}),i.restore()}if(L[0]=="cuenta"){let O=ft(wt(w,L[1],L[2]-1)),X=L[4]*O;i.save(),i.translate(e/2,(112-260*(1-K))*h),y(-560*h,-80*h,1120*h,186*h,34*h),_(b(X*1e9/1e6)+" MILLION",0,-4*h,112,"#ffd84a"),g(L[5],0,78*h,34,{c:"#5a6478"}),i.restore()}if(L[0]=="mundo"){let O=ft(wt(w,L[3],L[4])),X=[[1950,2.49],[1960,3.02],[1970,3.7],[1980,4.45],[1990,5.33],[2e3,6.17],[2010,7.02],[2020,7.89],[2026,8.3]],J=$e(1950,2026,O),pe=8.3;for(let he=1;he<X.length;he++)if(J<=X[he][0]){pe=$e(X[he-1][1],X[he][1],wt(J,X[he-1][0],X[he][0]));break}i.save(),i.translate(e/2,(118-260*(1-K))*h),y(-450*h,-84*h,900*h,170*h,34*h),_(Math.round(J),-250*h,0,120,"#fff"),_((b(pe*100)*1,""),0,0,1),_(b(Math.round(pe*100)*10)+" KG",180*h,0,96,"#ffd84a"),i.restore()}if(L[0]=="dias"){let O=Math.min(11,1+Math.floor((w-L[1]-.3)/.27)),X=1476.626+.0352*Math.max(0,O);w>L[1]+.1&&(i.save(),i.translate(e/2,(118-260*(1-K))*h),y(-470*h,-84*h,940*h,176*h,34*h),M("IN",-440*h,-44*h,110*h),_("DAY "+Math.max(1,O),-170*h,0,96,"#fff"),_(X.toFixed(3).replace("1","1,")+" KG",210*h,0,76,X>1477?"#ff5a5a":"#ffd84a"),i.restore())}}let N=r.bal;if(N&&w>N.t0&&w<N.t1){let[L,K]=N.val(w),O=w>N.d0,X=O?$e(2026,2100,ft(wt(w,N.d0,N.d1))):N.an(w);_(Math.round(X),e/2,120*h,170,O?"#9fe0ff":"#fff"),O&&_("UN PROJECTION",e/2,218*h,34,"#cfd6ee");for(let[pe,he,Ie]of[["CN",L,.17],["IN",O?$e(1477,1505,ft(wt(w,N.d0,N.d1))):K,.83]])O&&pe=="IN"||(y(Ie*e-190*h,54*h,380*h,150*h,28*h),M(pe,Ie*e-165*h,84*h,96*h),_(b(he),Ie*e+60*h,112*h,86,pe=="IN"?"#ffb03a":"#ff7a7a"),g("KG",Ie*e+60*h,174*h,30,{c:"#5a6478"}));N.an(w)>=2022.9&&!O&&_("INDIA TAKES THE LEAD!",e/2,t*.9,84,"#ffb03a")}for(let L of n.rot){if(w<L.t0||w>L.t1)continue;let K=(w-L.t0)/.26,O=Un(K),X=ft((L.t1-w)/.14);i.save(),i.globalAlpha=X,L.fin&&p(0,t*.5-105*h,e,200*h,0,d,.55*lt(K));let J=L.k,pe=L.x*e;i.font=f(J);let he=i.measureText(L.s).width*1.05,Ie=(D||k&&w<n.A("f14")+.6)&&L.y<.3,Le=Ie?650*h:e*.03,$=(D||k)&&!L.mundo?e-190*h:e*.97;(Ie||he>$-Le)&&(he>$-Le&&(J*=($-Le)/he,he=$-Le),pe=Math.max(Le+he/2,Math.min($-he/2,pe))),i.translate(pe,L.y*t),i.rotate(L.r||0);let xe=Math.max(.02,O)*(1+.012*Math.sin(w*5));i.scale(xe,xe),_(L.s,0,0,J,L.c||"#fff"),i.restore()}w<0;let H=w-r.tB;H>=0&&H<.35&&(i.save(),i.globalAlpha=.85*(1-H/.35),i.fillStyle="#fff",i.fillRect(0,0,e,t),i.restore())}}var Xu=Zr(()=>{Hs()});ks();Hs();ks();var Pc=(i,e=0,t=1)=>Math.max(e,Math.min(t,i)),Ou={grito:{r:1.16,p:.62,ce:[1.18,-.3],b:"grito"},panico:{r:1.12,p:.66,ce:[1.12,-.38],b:"onda"},susto:{r:1.14,p:.6,ce:[1.2,-.22],b:"o"},miedo:{r:1.04,p:.78,ce:[1.05,-.34],b:"dientes"},dientes:{r:1.1,p:.55,ce:[1.12,-.3],b:"dientes"},mareo:{r:1.05,esp:1,ce:[1,-.2],b:"onda"},enfado:{r:1,p:.95,pa:.3,ce:[.62,.52,1.35],b:"enf",ira:1},orgullo:{r:1,p:1,pa:.42,ce:[.92,-.06],asim:1,b:"media"},listo:{r:1,p:1,pa:.36,ce:[.95,.1],asim:1,b:"media"},duda:{r:1,p:.95,pa:.12,ce:[1.05,.05],asim:1.5,b:"plana"},ilusion:{r:1.08,p:1.22,br:1,ce:[1.12,-.12],b:"son"},euforia:{fel:1,r:1.05,ce:[1.15,-.1],b:"gran"},feliz:{fel:1,r:1.05,ce:[1.15,-.1],b:"gran"},atento:{r:1,p:1,ce:[1,-.05],b:"plana"},mira:{r:1.05,p:.95,ce:[1.1,-.12],b:"op"},asco:{r:.98,p:.85,pa:.34,pb:.22,ce:[.72,.18],b:"dientes"},verguenza:{r:1,p:1,pa:.25,ce:[1,-.28],b:"chica",col:1}},$g=(()=>{let i;return()=>(i||(i=document.createElement("canvas"),i.width=i.height=1024),i)})();function Gi(i,e,t){if(!t.hal)return Bu(i,e,t);let n=$g(),r=n.getContext("2d");Bu(r,e,t),i.clearRect(0,0,1024,1024),i.filter="brightness(0) invert(1)";for(let s=0;s<16;s++){let a=s*Math.PI/8;i.drawImage(n,Math.cos(a)*11,Math.sin(a)*11)}i.filter="none",i.drawImage(n,0,0)}function Bu(i,e,t){let n=Ou[e]||Ou.atento,r=t.t,s="#15121f";i.clearRect(0,0,1024,1024),i.lineCap="round",i.lineJoin="round";let a=1+.22*Math.exp(-t.u*11)*Math.cos(t.u*30),o=122*n.r*a,l=404,c=163,u=(r+t.sd*1.7)%3.1,h=!["grito","susto","dientes","panico"].includes(e)&&u<.13?Math.sin(u/.13*Math.PI):0;if(n.col||e=="ilusion"){i.fillStyle="rgba(255,70,90,.42)";for(let v of[-1,1])i.beginPath(),i.ellipse(512+v*330,560,70,44,0,0,7),i.fill()}for(let v of[-1,1]){let b=512+v*c,S=n.asim&&v>0;if(n.fel)i.strokeStyle=s,i.lineWidth=40,i.beginPath(),i.arc(b,l+50,o*.8,Math.PI*1.12,Math.PI*1.88),i.stroke();else{let D=o*1.1;if(i.save(),i.fillStyle=s,i.beginPath(),i.ellipse(b,l,o+17,D+17,0,0,7),i.fill(),i.beginPath(),i.ellipse(b,l,o-3,D-3,0,0,7),i.clip(),i.fillStyle="#fffdf8",i.fillRect(b-o,l-D,2*o,2*D),i.fillStyle="rgba(120,110,170,.20)",i.beginPath(),i.ellipse(b,l-D*.98,o*1.2,D*.42,0,0,7),i.fill(),n.esp){i.strokeStyle=s,i.lineWidth=15,i.beginPath();for(let N=0;N<90;N++){let H=N*.21+r*9*v,L=N/90*o*.86;i[N?"lineTo":"moveTo"](b+Math.cos(H)*L,l+Math.sin(H)*L)}i.stroke()}else{let N=58*n.p,H=Pc(t.mx,-1,1)*(o-N*.95),L=-Pc(t.my,-1,1)*(D-N)*.92,K=e=="grito"||e=="panico"?Math.sin(r*50+v)*3:0,O=b+H+K,X=l+L;i.fillStyle=s,i.beginPath(),i.ellipse(O,X,N,N*1.08,0,0,7),i.fill(),i.fillStyle="#fff",i.beginPath(),i.ellipse(O-N*.32,X-N*.38,N*.34,N*.36,0,0,7),i.fill(),i.beginPath(),i.arc(O+N*.36,X+N*.4,N*.15,0,7),i.fill(),n.br&&(i.beginPath(),i.arc(O+N*.3,X-N*.1,N*.17,0,7),i.fill())}let k=Math.max((n.pa||0)*(S?1.35:n.asim?.35:1),h);k>.01&&(i.fillStyle="rgba(40,30,60,.92)",i.save(),i.translate(b,l-D),i.rotate(e=="enfado"?-v*.26:0),i.fillStyle=s,i.fillRect(-o*1.4,-60,o*2.8,60+2*D*k),i.fillStyle=t.pc||"#f3e9e6",i.fillRect(-o*1.4,-60,o*2.8,46+2*D*k-0),i.restore()),n.pb&&(i.fillStyle=s,i.fillRect(b-o,l+D-2*D*n.pb-14,2*o,14),i.fillStyle="#f3e9e6",i.fillRect(b-o,l+D-2*D*n.pb,2*o,400)),i.restore()}let[C,M,m=1]=n.ce,E=S?n.asim>1?1.28:1.12:1;i.save(),i.translate(b,l-o*1.1-52*C*E-(e=="grito"?8*Math.sin(r*40):0)),i.rotate(-v*M+(S?-.16:0)),i.fillStyle=s,i.beginPath();let w=86,R=17*m;i.moveTo(-w,R*.4),i.quadraticCurveTo(0,-R*2.1,w,R*.4),i.quadraticCurveTo(w+14,R*1.5,w-6,R*1.6),i.quadraticCurveTo(0,-R*.2,-w+6,R*1.6),i.quadraticCurveTo(-w-14,R*1.5,-w,R*.4),i.fill(),i.restore()}let d=t.h,f=512+Pc(t.mx,-1,1)*14,_=678,y=(v,b,S={})=>{i.save(),i.translate(f,_+(S.dy||0));let C=()=>{i.beginPath(),i.moveTo(-v,-b*.42),i.bezierCurveTo(-v*.6,-b*(S.top||.72),v*.6,-b*(S.top||.72),v,-b*.42),i.bezierCurveTo(v*1.12,b*.75,v*.55,b,0,b),i.bezierCurveTo(-v*.55,b,-v*1.12,b*.75,-v,-b*.42),i.closePath()};C(),i.fillStyle="#5a0d1c",i.fill(),i.save(),i.clip(),i.fillStyle="#ff5d74",i.beginPath(),i.ellipse(0,b*1.02,v*.74,b*.62,0,0,7),i.fill(),i.fillStyle="rgba(255,255,255,.35)",i.beginPath(),i.ellipse(-v*.2,b*.62,v*.2,b*.08,0,0,7),i.fill(),i.fillStyle="#fff",i.fillRect(-v*1.2,-b*.9,v*2.4,b*(S.di||.52)),i.restore(),C(),i.strokeStyle=s,i.lineWidth=20,i.stroke(),i.restore()},g=v=>{i.strokeStyle=s,i.lineWidth=24,i.beginPath(),v(),i.stroke()},p=n.b;if(p=="grito")y(112+6*Math.sin(r*37),142+10*Math.sin(r*31),{dy:22,di:.4,top:1});else if(d>.05){let v={enf:116,gran:138,son:112,dientes:104,onda:100}[p]||94;y(v*(1-.12*d),34+92*d*(p=="gran"||p=="onda"?1.1:1),{dy:4,top:p=="enf"||p=="onda"?1.15:.62})}else if(p=="gran")y(140,92+8*Math.sin(r*9),{dy:-16,top:.4});else if(p=="o")y(52,74+4*Math.sin(r*24),{top:1.1,di:.3,dy:8});else if(p=="op")y(42,40,{top:1,di:.3});else if(p=="dientes"){i.save(),i.translate(f,_);let v=118,b=46,S=Math.sin(r*46)*3;i.beginPath(),i.roundRect(-v,-b+S,2*v,2*b,40),i.fillStyle="#fff",i.fill(),i.save(),i.clip(),i.strokeStyle="#6a627c",i.lineWidth=7,i.beginPath();for(let C=-3;C<4;C++)i.moveTo(C*34,-b),i.lineTo(C*34,b+4);i.moveTo(-v,S),i.lineTo(v,S),i.stroke(),i.restore(),i.strokeStyle=s,i.lineWidth=20,i.beginPath(),i.roundRect(-v,-b+S,2*v,2*b,40),i.stroke(),i.restore()}else p=="son"?g(()=>i.arc(f,_-70,108,Math.PI*.18,Math.PI*.82)):p=="media"?g(()=>{i.moveTo(f-84,_+6),i.quadraticCurveTo(f+30,_+40,f+104,_-34),i.moveTo(f+92,_-52),i.quadraticCurveTo(f+122,_-40,f+118,_-14)}):p=="enf"?g(()=>{i.moveTo(f-86,_+34),i.quadraticCurveTo(f,_-52,f+86,_+34)}):p=="onda"?g(()=>{for(let v=0;v<=24;v++)i[v?"lineTo":"moveTo"](f-96+v*8,_+14*Math.sin(v*.9+r*20))}):p=="chica"?g(()=>{i.moveTo(f-44,_+4),i.quadraticCurveTo(f,_-16,f+44,_+4)}):g(()=>{i.moveTo(f-66,_),i.lineTo(f+66,_-(e=="duda"?16:0))});if(n.ira){i.save(),i.translate(790,215),i.rotate(.2),i.scale(1+.12*Math.sin(r*16),1+.12*Math.sin(r*16)),i.strokeStyle="#e80c2a",i.lineWidth=19;for(let v=0;v<4;v++)i.rotate(Math.PI/2),i.beginPath(),i.moveTo(14,50),i.quadraticCurveTo(14,14,50,14),i.stroke();i.restore()}if(["panico","miedo","grito"].includes(e))for(let v=0;v<3;v++){let b=(r*1.5+v*.37)%1;i.globalAlpha=1-b,i.fillStyle="#bfe9ff",i.strokeStyle="#3f8fd0",i.lineWidth=7;let S=[190,850,802][v],C=[300,330,210][v]+b*130;i.beginPath(),i.moveTo(S,C-38),i.quadraticCurveTo(S+26,C,S,C+18),i.quadraticCurveTo(S-26,C,S,C-38),i.fill(),i.stroke(),i.globalAlpha=1}}Hs();var il=Math.PI/180,jg=6371/111;function zu(i,e,t,n){let r=n*il,s=Math.hypot(i,e);if(s<1e-7)return[t,n];let a=2*Math.asin(Math.min(1,s/(2*jg))),o=Math.asin(Math.cos(a)*Math.sin(r)+e*Math.sin(a)*Math.cos(r)/s);return[t+Math.atan2(i*Math.sin(a),s*Math.cos(r)*Math.cos(a)-e*Math.sin(r)*Math.sin(a))/il,o/il]}var Qg=new Mt({color:"#20203a",roughness:.6}),e_=new Mt({color:"#f7f3ea",roughness:.45}),t_=new Ht(1,1,1,10),n_=new tn(1,14,10);function Vs(i,e,t,n){let r=e.map(C=>{let M=new ii;for(let m=0;m<C.length;m+=2)M[m?"lineTo":"moveTo"](C[m],C[m+1]);return M}),s=new xi(r,{depth:t,bevelEnabled:n>0,bevelThickness:n,bevelSize:n*.8,bevelOffset:-n*.35,bevelSegments:2,curveSegments:1}),a=s.attributes.position,o=s.attributes.uv,l=a.count,c=new Float32Array(l*3),[u,h,d,f]=i.b,_=d-u,y=f-h,g=1.5,p=_/y,v=p>g?1:p/g,b=p>g?g/p:1,S=Zn(i.la);for(let C=0;C<l;C++){let M=a.getX(C),m=a.getY(C),[E,w]=zu(M,m,i.lo,i.la);c[3*C]=E-i.lo-M,c[3*C+1]=Zn(lt(w,-84,84))-S-m,o.setXY(C,.5+((M-u)/_-.5)*v,.5+((m-h)/y-.5)*b)}return s.morphAttributes.position=[new pn(c,3)],s.morphTargetsRelative=!0,s}var Wr=class{constructor(e,t,n,r,s={}){this.c=e,this.g=t,this.k=s.k||1,this.S=Math.sqrt(t.a),this.poco=s.poco;let a=lt(this.S/12,4e-4,1.15);this.dep=a*(s.poco?1.1:1),this.bev=a*.26;let o=this.G=new bt;o.visible=!1,r.add(o);let l=this.B=new bt;o.add(l),this.mF=new Mt({map:n,roughness:.5,metalness:0}),this.mL=new Mt({color:"#fff6e6",roughness:.5}),this.par=[];let c=s.piezas?t.p.map(f=>[f]):[t.p];for(let f of c){let _=new et(Vs(t,f,this.dep,this.bev),[this.mF,this.mL]);_.morphTargetInfluences=[0],_.castShadow=_.receiveShadow=!s.poco||!0,_.frustumCulled=!1,l.add(_),this.par.push(_)}if(e=="RU"&&!s.poco){let f=Zn(t.la),_=t.p.map(m=>{let E=[];for(let w=0;w<m.length;w+=2){let[R,D]=zu(m[w],m[w+1],t.lo,t.la);E.push(R-t.lo,Zn(D)-f)}return E}),y=_.map(m=>{let E=new ii;for(let w=0;w<m.length;w+=2)E[w?"lineTo":"moveTo"](m[w],m[w+1]);return E}),g=new xi(y,{depth:this.dep,bevelEnabled:!0,bevelThickness:this.bev,bevelSize:this.bev*.8,bevelOffset:-this.bev*.35,bevelSegments:2,curveSegments:1}),p=g.attributes.position,v=g.attributes.uv,b=1e9,S=-1e9,C=1e9,M=-1e9;for(let m=0;m<p.count;m++)b=Math.min(b,p.getX(m)),S=Math.max(S,p.getX(m)),C=Math.min(C,p.getY(m)),M=Math.max(M,p.getY(m));for(let m=0;m<p.count;m++)v.setXY(m,(p.getX(m)-b)/(S-b),(p.getY(m)-C)/(M-C));this.fM=new et(g,[this.mF,this.mL]),this.fM.castShadow=this.fM.receiveShadow=!0,this.fM.frustumCulled=!1,this.fM.visible=!1,l.add(this.fM)}let[u,h,d]=t.f;if(this.fs=Math.max(d*2.35,this.S*.42)*(s.cara||1),!s.poco){let f=this.cv=document.createElement("canvas");f.width=f.height=512,this.x=f.getContext("2d"),this.x.scale(.5,.5),this.tx=new Mn(f),this.tx.colorSpace=Ot,this.tx.generateMipmaps=!0,this.tx.minFilter=yi}this.fm=new gn({map:this.tx||null,transparent:!0,depthWrite:!1,polygonOffset:!0,polygonOffsetFactor:-2}),this.F=new et(new jt(1,1),this.fm),this.F.position.set(u,h-(1024/2-1024*.47)/1024*0,this.dep+this.bev+.03*a+.01*this.S),this.F.scale.setScalar(this.fs),this.F.renderOrder=2,l.add(this.F),s.poco||(this.L=[0,1].map(f=>{let _=new et(t_,Qg),y=new et(n_,e_);return _.castShadow=y.castShadow=!0,o.add(_,y),[_,y]})),this.pl=s.pata??lt(this.S*.17,0,3.4),this.base=Math.min(t.pie[0][1],t.pie[1][1]),this.seg=[],this.ex=[[-9,"atento"]],this.lk=[[-9,0,0]],this.X=ki(t.lo),this.Z=Mi(t.la),this.sd=e.charCodeAt(0)*.13+e.charCodeAt(1)*.37}en(e){let t=null;for(let n of this.seg)if(n.t<=e)t=n;else break;return t}add(e,t){return this.seg.push({t:e,f:t}),this.seg.sort((n,r)=>n.t-r.t),this}est(e){let t=this.en(e);return t?t.f(e):null}expr(...e){for(let t=0;t<e.length;t+=2)this.ex.push([e[t],e[t+1]]);return this.ex.sort((t,n)=>t[0]-n[0]),this}mira(...e){for(let t=0;t<e.length;t+=3)this.lk.push([e[t],e[t+1],e[t+2]]);return this.lk.sort((t,n)=>t[0]-n[0]),this}pon(e,t){let n=this.est(e);if(!n||n.v===0)return this.G.visible=!1,null;let r=n.f||0,s=(n.k??1)*this.k,a=this.G,o=this.B;a.visible=!0;let l=n.sq||0,c=this.poco||n.sin?0:this.pl*(1-r),u=1-l,h=1+l*.55;for(let f=0;f<this.par.length;f++){let _=this.par[f];_.morphTargetInfluences[0]=n.m||0;let y=n.pz&&n.pz(f);y?(_.visible=y[3]>.001,_.position.set(y[0],y[1],y[2]),_.scale.setScalar(Math.max(y[3],.001))):(_.visible=!0,_.position.set(0,0,0),_.scale.setScalar(1))}if(this.fM){let f=r>.99&&(n.m||0)>.99;if(this.fM.visible=f,f)for(let _ of this.par)_.visible=!1}a.position.set(n.p[0],n.p[1],n.p[2]),a.scale.setScalar(s),a.rotation.set(0,(n.ry||0)*(1-r),0);let d=c-this.base*u;if(o.position.set(0,$e(d,0,r)+(n.dy||0)/s,0),o.rotation.set(-Math.PI/2*r+(n.rx||0),0,n.rz||0,"XZY"),o.scale.set(h,u,1),n.rz){let f=(this.g.b[1]+this.g.b[3])/2*u,_=Math.cos(n.rz),y=Math.sin(n.rz);o.position.x+=y*f,o.position.y+=f-_*f}if(this.L)for(let f=0;f<2;f++){let[_,y]=this.L[f],g=c>.02&&!n.vol;if(_.visible=y.visible=g,!g)continue;let p=this.g.pie[f][0]*h,v=n.pie?n.pie[f]:[0,0],b=p,S=this.g.pie[f][1]*u+d+(n.dy||0)/s+this.pl*.25,C=p+v[0]*this.pl,M=v[1]*this.pl+0,m=this.S*.028+.05,E=this.dep*.5,w=b-C,R=Math.max(.01,S-M-m),D=Math.hypot(w,R);_.position.set((b+C)/2,M+m+R/2,E),_.scale.set(m,D,m),_.rotation.z=-Math.atan2(w,R),y.position.set(C+m*.2,M+m*1.05,E+m*1),y.scale.set(m*1.7,m*1.15,m*2.5)}if(this.F.scale.setScalar(this.fs*$e(1,.85/Math.cos(this.g.la*il),n.m||0)),this.x){let f=this.ex[0];for(let v of this.ex)v[0]<=e&&(f=v);let _=this.lk[0],y=_;for(let v of this.lk)v[0]<=e&&(y=_,_=v);let g=ft((e-_[0])/.18),p=t||0;this.F.visible=r<.98||n.cara,Gi(this.x,f[1],{t:e,u:Math.max(0,e-f[0]),h:p,mx:$e(y[1],_[1],g)+.05*Math.sin(e*1.3+this.sd),my:$e(y[2],_[2],g),sd:this.sd,hal:1}),this.tx.needsUpdate=!0}return n}centro(){return this.B.localToWorld(Ct((this.g.b[0]+this.g.b[2])/2,(this.g.b[1]+this.g.b[3])/2,this.dep))}};ks();Hs();ks();var Xr=new z;function On(i,e,t,n,r,s){let a=2*Math.PI*r/4,o=Math.max(s-2*r,0),l=Math.PI/4;Xr.copy(e),Xr[n]=0,Xr.normalize();let c=.5*a/(a+o),u=1-Xr.angleTo(i)/l;return Math.sign(Xr[t])===1?u*c:o/(a+o)+c+c*(1-u)}var un=class i extends Ii{constructor(e=1,t=1,n=1,r=2,s=.1){let a=r*2+1;if(s=Math.min(e/2,t/2,n/2,s),super(1,1,1,a,a,a),this.type="RoundedBoxGeometry",this.parameters={width:e,height:t,depth:n,segments:r,radius:s},a===1)return;let o=this.toNonIndexed();this.index=null,this.attributes.position=o.attributes.position,this.attributes.normal=o.attributes.normal,this.attributes.uv=o.attributes.uv;let l=new z,c=new z,u=new z(e,t,n).divideScalar(2).subScalar(s),h=this.attributes.position.array,d=this.attributes.normal.array,f=this.attributes.uv.array,_=h.length/6,y=new z,g=.5/a;for(let p=0,v=0;p<h.length;p+=3,v+=2)switch(l.fromArray(h,p),c.copy(l),c.x-=Math.sign(c.x)*g,c.y-=Math.sign(c.y)*g,c.z-=Math.sign(c.z)*g,c.normalize(),h[p+0]=u.x*Math.sign(l.x)+c.x*s,h[p+1]=u.y*Math.sign(l.y)+c.y*s,h[p+2]=u.z*Math.sign(l.z)+c.z*s,d[p+0]=c.x,d[p+1]=c.y,d[p+2]=c.z,Math.floor(p/_)){case 0:y.set(1,0,0),f[v+0]=On(y,c,"z","y",s,n),f[v+1]=1-On(y,c,"y","z",s,t);break;case 1:y.set(-1,0,0),f[v+0]=1-On(y,c,"z","y",s,n),f[v+1]=1-On(y,c,"y","z",s,t);break;case 2:y.set(0,1,0),f[v+0]=1-On(y,c,"x","z",s,e),f[v+1]=On(y,c,"z","x",s,n);break;case 3:y.set(0,-1,0),f[v+0]=1-On(y,c,"x","z",s,e),f[v+1]=1-On(y,c,"z","x",s,n);break;case 4:y.set(0,0,1),f[v+0]=1-On(y,c,"x","y",s,e),f[v+1]=1-On(y,c,"y","x",s,t);break;case 5:y.set(0,0,-1),f[v+0]=On(y,c,"x","y",s,e),f[v+1]=1-On(y,c,"y","x",s,t);break}}static fromJSON(e){return new i(e.width,e.height,e.depth,e.segments,e.radius)}};var ut=22,Ln=15;function ku(i,e,t){let n={t:{value:0},uN:{value:0},nC:{value:new It(0,0,40,0)},noche:{value:t.noche},mar:{value:t.mar},hum:{value:0},cie:{value:0}},r={U:n},s=new et(new tn(900,40,24),new Sn({side:Qt,depthWrite:!1,uniforms:n,vertexShader:"varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",fragmentShader:Gs+`varying vec3 p;uniform float t,cie,uN;
 void main(){vec3 q=normalize(p);float y=max(q.y,0.);vec3 a=mix(vec3(.62,.86,1.),vec3(.10,.42,.92),pow(y,.55)),b=mix(vec3(1.,.62,.32),vec3(.30,.18,.55),pow(y,.45)),c=mix(vec3(.30,.33,.48),vec3(.06,.07,.16),pow(y,.5));
 vec3 k=cie<1.?mix(a,b,cie):mix(b,c,cie-1.);vec2 u=q.xz/(q.y+.18)*1.3;float n=fbm(u+vec2(t*.012,0.)),m=smoothstep(.50,.80,n)*smoothstep(.02,.16,q.y);vec3 nu=cie<1.?mix(vec3(1.),vec3(1.,.74,.62),cie):mix(vec3(1.,.74,.62),vec3(.24,.25,.36),cie-1.);k=mix(k,nu,m*.85);
 k=mix(k,vec3(.02,.03,.09),uN*.9);gl_FragColor=vec4(k,1.);
#include <colorspace_fragment>
}`}));i.add(s),r.cielo=s;let a=y=>{let g=new es({map:y});return g.onBeforeCompile=p=>{Object.assign(p.uniforms,n),p.vertexShader=p.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <project_vertex>",`#include <project_vertex>
vW=(modelMatrix*vec4(position,1.)).xyz;`),p.fragmentShader=p.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vW;uniform float t,uN;uniform vec4 nC;uniform sampler2D noche,mar;`+Gs).replace("#include <map_fragment>",`#include <map_fragment>
  vec3 q=diffuseColor.rgb;float lo0=mod(vW.x-150.+540.,360.)/360.;float ag=1.-texture2D(mar,vec2(lo0,1.-(vW.z+172.)/247.45612902)).r;ag=smoothstep(.35,.65,ag);float lu=dot(q,vec3(.3,.6,.1));q=mix(mix(vec3(lu),q,.92)*.66,q*.98,ag);
  float cam=length(cameraPosition-vW);float ce=smoothstep(330.,40.,cam);vec2 w=vW.xz;float o=vn(w*.55+vec2(t*.55,t*.3))+.6*vn(w*1.3-vec2(t*.7,-t*.4));float oo=smoothstep(.98,1.32,o);q+=ag*ce*(vec3(.20,.42,.60)*oo*.26+vec3(-.01,.0,.02)*(o-.8));
  
  float nn=uN;if(nn>.001){float lon=mod(vW.x-150.+540.,360.)-180.;float la=2.*atan(exp(-vW.z*.0174533))-1.5707963;vec2 uv=vec2((lon+180.)/360.,la/3.14159265+.5);float l=texture2D(noche,uv).r;l=smoothstep(.185,.40,l)*(1.-smoothstep(1.08,1.17,la));vec3 no=q*vec3(.10,.13,.26)+vec3(1.,.72,.30)*l*3.8;q=mix(q,no,nn);}
  diffuseColor.rgb=q;`)},g},o=new jt(180,247.45612902,1,1),l=a(t.m0),c=a(t.m1),u=-(172-75.45612902)/2;for(let[y,g]of[[60,l],[420,l],[-300,l],[240,c],[-120,c]]){let p=new et(o,g);p.rotation.x=-Math.PI/2,p.position.set(y,0,u),p.receiveShadow=!0,i.add(p)}{let y=new et(new jt(1080,320),new es({color:"#ffffff"}));y.material.onBeforeCompile=g=>{Object.assign(g.uniforms,n),g.vertexShader=g.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <project_vertex>",`#include <project_vertex>
vW=(modelMatrix*vec4(position,1.)).xyz;`),g.fragmentShader=g.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vW;uniform float t,uN;`+Gs).replace("#include <map_fragment>","vec2 w=vW.xz;float d=-172.-vW.z;float n=fbm(w*.11)*.75+fbm(w*.4)*.35;float hi=smoothstep(.0,.09,n+d*.05-.38);vec3 c=mix(vec3(.0123,.105,.302),vec3(.80,.90,1.),hi);c=mix(c,c*vec3(.10,.13,.26),uN);diffuseColor.rgb=c;")},y.rotation.x=-Math.PI/2,y.position.set(0,0,-332),i.add(y)}let h=new et(new jt(3e3,3e3),new es({color:"#1e5c96"}));h.material.onBeforeCompile=y=>{y.uniforms.t=n.t,y.vertexShader=y.vertexShader.replace("#include <common>",`#include <common>
varying vec3 vW;`).replace("#include <project_vertex>",`#include <project_vertex>
vW=(modelMatrix*vec4(position,1.)).xyz;`),y.fragmentShader=y.fragmentShader.replace("#include <common>",`#include <common>
varying vec3 vW;uniform float t;`+Gs).replace("#include <map_fragment>","float ce=smoothstep(330.,40.,length(cameraPosition-vW));vec2 w=vW.xz;float o=vn(w*.55+vec2(t*.55,t*.3))+.6*vn(w*1.3-vec2(t*.7,-t*.4));diffuseColor.rgb+=ce*(vec3(.20,.42,.60)*smoothstep(.98,1.32,o)*.26+vec3(-.01,.0,.02)*(o-.8));")},h.rotation.x=-Math.PI/2,h.position.y=-.4,i.add(h),r.fo=h;let d=new Is("#fff1da",2.9);d.castShadow=!0,d.shadow.mapSize.set(2048,2048),d.shadow.bias=-4e-4,d.shadow.normalBias=.06,d.shadow.radius=3,i.add(d,d.target),r.sol=d;let f=new Ar("#cfe8ff","#5a7f96",1.25);i.add(f),r.he=f;let _=new Is("#9fc8ff",.55);_.position.set(60,40,80),i.add(_),r.re=_;{let y=new Ki;y.add(new et(new tn(50,24,12),new Sn({side:Qt,vertexShader:"varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",fragmentShader:"varying vec3 p;void main(){vec3 c=mix(vec3(.35,.5,.6),vec3(.55,.75,1.),smoothstep(-.1,.6,p.y));c+=vec3(3.5)*smoothstep(.88,.95,dot(normalize(p),normalize(vec3(-.5,.75,.6))));gl_FragColor=vec4(c,1.);}"})));let g=new Os(e);i.environment=g.fromScene(y,.04).texture,i.environmentIntensity=.42}return r}var rs=(i,e={})=>new Mt({color:i,roughness:.42,metalness:0,...e});function Gu(i){let e={},t=new bt;i.add(t),e.G=t;let n=(re,Q,Pe,we=0,ae=0,Ae=0)=>{let Re=new et(re,Q);return Re.position.set(we,ae,Ae),Re.castShadow=Re.receiveShadow=!0,Pe.add(Re),Re},r=e.rojo=rs("#e8323c",{roughness:.32}),s=rs("#fff2dc"),a=rs("#2a2740"),o=rs("#c9d2de",{metalness:.75,roughness:.28}),l=rs("#ffc83d",{roughness:.35}),c=e.C=new bt;t.add(c),n(new un(27,18.6,17,5,2.6),r,c,0,9.2,0),n(new un(28.4,2.6,18.4,4,1.1),s,c,0,1.2,0),n(new un(28,1.5,18,4,.7),s,c,0,17.6,0);for(let re of[-10,10])for(let Q of[-6,6])n(new Ht(2.2,2.6,2,18),a,c,re,-.4,Q);let u=e.D=new bt;u.position.set(0,5.9,8.62),u.scale.setScalar(.86),c.add(u),n(new Li(5.3,.55,14,48),l,u);let h=document.createElement("canvas");h.width=h.height=1024;let d=h.getContext("2d");d.fillStyle="#fffaf0",d.fillRect(0,0,1024,1024);let f=re=>Math.PI*(.75+1.5*re/1600),_=(re,Q,Pe,we,ae)=>{d.strokeStyle=Pe,d.lineWidth=ae,d.beginPath(),d.arc(512,512,we,f(re),f(Q)),d.stroke()};_(0,900,"#4ccf6a",440,46),_(900,1300,"#ffc83d",440,46),_(1300,1600,"#f0303c",440,46),d.fillStyle="#22203a",d.textAlign="center",d.textBaseline="middle";for(let re=0;re<=1600;re+=50){let Q=f(re),Pe=re%200==0?74:re%100==0?50:28;d.strokeStyle="#22203a",d.lineWidth=re%200==0?13:7,d.beginPath(),d.moveTo(512+Math.cos(Q)*468,512+Math.sin(Q)*468),d.lineTo(512+Math.cos(Q)*(468-Pe),512+Math.sin(Q)*(468-Pe)),d.stroke(),re%200==0&&(d.font="74px Li",d.fillText(re,512+Math.cos(Q)*322,512+Math.sin(Q)*330))}{let re=f(1477);d.strokeStyle="#b00018",d.lineWidth=16,d.beginPath(),d.moveTo(512+Math.cos(re)*500,512+Math.sin(re)*500),d.lineTo(512+Math.cos(re)*370,512+Math.sin(re)*370),d.stroke()}d.font="84px Li",d.fillStyle="#e8323c",d.fillText("KG",512,770);let y=new Mn(h);y.colorSpace=Ot,y.anisotropy=8,n(new $i(5.3,56),new Mt({map:y,roughness:.6}),u,0,0,.05);let g=e.N=new bt;g.position.z=.35,u.add(g);{let re=new ii;re.moveTo(-.28,-1.1),re.lineTo(.28,-1.1),re.lineTo(.05,4.4),re.lineTo(-.05,4.4),n(new xi(re,{depth:.14,bevelEnabled:!1}),rs("#d8101f"),g);let Q=n(new Ht(.62,.62,.4,22),a,g,0,0,.1);Q.rotation.x=Math.PI/2}let p=document.createElement("canvas");p.width=p.height=1024;let v=p.getContext("2d"),b=new Mn(p);b.colorSpace=Ot;let S=e.F=new et(new jt(9.2,9.2),new gn({map:b,transparent:!0,depthWrite:!1}));S.position.set(0,14,8.75),S.renderOrder=2,c.add(S);let C=document.createElement("canvas");C.width=1024,C.height=300;{let re=C.getContext("2d");re.fillStyle="#ffd84a",re.fillRect(0,0,1024,300),re.strokeStyle="#22203a",re.lineWidth=26,re.strokeRect(13,13,998,274),re.fillStyle="#22203a",re.textAlign="center",re.textBaseline="middle",re.font="148px Li",re.fillText("MAX 1,477 KG",512,160)}let M=new Mn(C);M.colorSpace=Ot,M.anisotropy=8;let m=e.Ca=new bt;m.position.set(19.8,9.5,7),m.rotation.y=-.12,t.add(m),n(new un(11,3.4,.5,3,.2),a,m),n(new jt(10.7,3.13),new Mt({map:M,roughness:.6}),m,0,0,.27),n(new Ht(.35,.35,12,10),a,m,0,-6,-.3);let E=e.Si=new bt;E.position.set(-11.2,18.6,5.6),c.add(E),n(new Ht(1.1,1.3,.7,18),a,E),e.siM=new Mt({color:"#ff5a4a",emissive:"#ff1a10",emissiveIntensity:0,transparent:!0,opacity:.9,roughness:.2}),n(new tn(1,18,12,0,7,0,1.6),e.siM,E,0,.35,0);let w=e.mu=new bt;t.add(w);let R=(re,Q,Pe)=>{let we=[];for(let ae=0;ae<=Q*14;ae++){let Ae=ae/14*Math.PI*2;we.push(Ct(Math.cos(Ae)*re,ae/(Q*14)*Pe,Math.sin(Ae)*re))}return new Qi(new Pi(we),Q*18,.34,8)};n(R(3.4,4,1),o,w),n(new Ht(2,2,1,20),a,w,0,.5,0);let D=e.Pl=new bt;t.add(D);let k=new Ht(Ln,Ln*.97,1.1,64,1),N=new Er(0,Ln-.7,64,8);N.rotateX(-Math.PI/2);let H=re=>{let Q=re.attributes.position,Pe=new Float32Array(Q.count*3);for(let we=0;we<Q.count;we++){let ae=Math.hypot(Q.getX(we),Q.getZ(we))/Ln;Pe[3*we+1]=-(1-ae*ae)}return re.morphAttributes.position=[new pn(Pe,3)],re.morphTargetsRelative=!0,re};e.dm=[];let L=(re,Q,Pe)=>{let we=n(H(re),Q,D,0,Pe,0);return we.morphTargetInfluences=[0],e.dm.push(we),we};L(k,o,-.55);{let re=document.createElement("canvas");re.width=re.height=512;let Q=re.getContext("2d");Q.fillStyle="#39364f",Q.fillRect(0,0,512,512),Q.fillStyle="#4b4866";for(let we=0;we<16;we++)for(let ae=0;ae<16;ae++)Q.save(),Q.translate(we*32+16,ae*32+16),Q.rotate((we+ae)%2?.78:-.78),Q.beginPath(),Q.roundRect(-11,-3,22,6,3),Q.fill(),Q.restore();let Pe=new Mn(re);Pe.wrapS=Pe.wrapT=Ss,Pe.repeat.set(2.2,2.2),Pe.colorSpace=Ot,L(N,new Mt({map:Pe,roughness:.75}),.04)}{let re=document.createElement("canvas");re.width=1024,re.height=32;let Q=re.getContext("2d");for(let ae=0;ae<64;ae++)Q.fillStyle=ae%2?"#ffc83d":"#22203a",Q.beginPath(),Q.moveTo(ae*32,0),Q.lineTo(ae*32+32,0),Q.lineTo(ae*32+16,32),Q.lineTo(ae*32-16,32),Q.fill();let Pe=new Mn(re);Pe.colorSpace=Ot;let we=n(new Ht(Ln+.12,Ln+.12,1.3,64,1,!0),new Mt({map:Pe,roughness:.5}),D,0,-.55,0)}let K=document.createElement("canvas");K.width=K.height=1024;let O=K.getContext("2d"),X=new Mn(K),J=e.Gr=new et(new jt(26,17.5),new gn({map:X,transparent:!0,depthWrite:!1}));J.position.set(0,9.2,8.68),J.renderOrder=1,c.add(J);let pe=Fn(77),he=[];for(let re=0;re<13;re++){let Q=[[80+pe()*864,re%3==2?1024:0]],Pe=re%3==2?-Math.PI/2:Math.PI/2;for(let we=0;we<16;we++){Pe+=(pe()-.5)*1.5;let ae=Q[Q.length-1];Q.push([ae[0]+Math.cos(Pe)*46,ae[1]+Math.sin(Pe)*46+(re%3==2?-14:14)])}he.push([pe()*.75,Q])}let Ie=-1,Le=re=>{let Q=Math.round(re*80);if(Q!=Ie){Ie=Q,O.clearRect(0,0,1024,1024);for(let[Pe,we]of[["rgba(255,190,170,.55)",22],["#1a0a18",11]]){O.strokeStyle=Pe,O.lineWidth=we,O.lineJoin="miter";for(let[ae,Ae]of he){let Re=lt((re-ae*.8)/.25)*(Ae.length-1);if(!(Re<=0)){O.beginPath(),O.moveTo(...Ae[0]);for(let Ve=1;Ve<=Re;Ve++)O.lineTo(...Ae[Ve]);O.stroke()}}}X.needsUpdate=!0}};e.dk=new bt,i.add(e.dk);let $=["#c98a4b","#b9783c","#d59a5a"].map(re=>rs(re,{roughness:.8}));for(let re of[-1,1]){for(let Q=0;Q<31;Q++)n(new un(4.5,.9,24,2,.2),$[Q%3],e.dk,re*(19.5+Q*4.7),ut-.45,0);for(let Q of[33,56,80,110,142])for(let Pe of[-9,9])n(new Ht(1,1.2,ut+4,12),a,e.dk,re*Q,ut/2-3,Pe),n(new Li(1.6,.5,8,20),s,e.dk,re*Q,.5,Pe).rotation.x=Math.PI/2}let xe={t:{value:0}};e.eu=xe;let me=new et(new jt(70,56),new Sn({transparent:!0,depthWrite:!1,uniforms:xe,vertexShader:"varying vec2 u;void main(){u=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",fragmentShader:Gs+"varying vec2 u;uniform float t;void main(){vec2 q=max(abs(u)-vec2(12.,7.),0.);float d=length(q)-2.6;float n=fbm(u*.5+t*.2);float a=0.;for(int i=0;i<3;i++){float r=mod(t*1.6+float(i)*3.4,10.2);a+=smoothstep(.55,.0,abs(d-r-n*1.6+.6))*(1.-r/10.2);}a+=smoothstep(1.4,.0,d-n*1.2);gl_FragColor=vec4(vec3(.93,.99,1.),clamp(a,0.,1.)*.8);}"}));me.rotation.x=-Math.PI/2,me.position.y=.06,i.add(me),e.pon=(re,Q)=>{let Pe=Q.s,we=Q.j||0;xe.t.value=re;let ae=1-.13*Pe-.05*Q.gol,Ae=1+.075*Pe+.03*Q.gol,Re=we*Math.sin(re*61)*.35,Ve=we*Math.sin(re*47+1)*.2;c.scale.set(Ae,ae,Ae),t.position.set(Re,-.9*Pe+(Q.hun||0)+.18*Math.sin(re*1.3),Ve),t.rotation.z=.006*Math.sin(re*1.1)+we*.012*Math.sin(re*39);let I=ut-.55-(5*Pe+.9*Q.gol)+0,q=18.2*ae;D.position.y=I,w.position.y=q,w.scale.y=Math.max(.15,I-1-q);let Y=1.1*Pe**2*2.1+.5*Q.gol;for(let Z of e.dm)Z.morphTargetInfluences[0]=Y;e.yp=(Z,V)=>t.position.y+I+.08-Y*Math.max(0,1-(Z*Z+V*V)/Ln/Ln),g.rotation.z=Math.PI*1.25*1-1.5*Math.PI*Q.w/1600-Math.PI/2,r.color.setRGB(.8+.12*Pe,.045+.03*(1-Pe),.055),r.emissive.setRGB(.35*Pe*Pe*(.6+.4*Math.sin(re*9)),0,0),e.siM.emissiveIntensity=Q.sir?1.5+1.5*Math.sin(re*14):0,Le(Q.gri||0),Gi(v,Q.ex,{t:re,u:Q.exu,h:Q.h||0,mx:Q.mx||0,my:Q.my||0,sd:2,hal:1,pc:"#f7b9a8"}),b.needsUpdate=!0};let ke=e.Z=new bt;ke.visible=!1,i.add(ke);let W=Fn(5);e.tz=[];let Ze=(re,Q,Pe,we,ae=0)=>{ke.add(re),re.castShadow=!0,e.tz.push({o:re,p:Q,v:Pe,w:we,t0:ae})};for(let re=0;re<20;re++){let Q=re%5==0,Pe=new et(new un(3+W()*6,2.5+W()*4,2+W()*5,2,.5),Q?s:r);Ze(Pe,Ct((W()-.5)*22,3+W()*14,(W()-.5)*12),Ct((W()-.5)*46,16+W()*30,(W()-.35)*34),Ct(W()*6-3,W()*6-3,W()*6-3))}for(let re=0;re<8;re++){let Q=new ii;Q.absarc(0,0,Ln,re*Math.PI/4,(re+1)*Math.PI/4),Q.lineTo(0,0);let Pe=new xi(Q,{depth:1,bevelEnabled:!1});Pe.rotateX(-Math.PI/2);let we=(re+.5)*Math.PI/4;Ze(new et(Pe,o),Ct(0,17,0),Ct(Math.cos(we)*24,18+W()*12,-Math.sin(we)*24),Ct(W()*3-1.5,W()*2,W()*3-1.5))}for(let re=0;re<3;re++){let Q=new et(R(1.6,5,7),o);Ze(Q,Ct(re*3-3,14,3),Ct((re-1)*20,38+re*5,14),Ct(3+re,2,4))}{let re=u.clone(!0);re.position.set(0,0,0);let Q=new bt;Q.add(re),Ze(Q,Ct(0,7,9),Ct(9,30,30),Ct(2.2,1,3.3)),e.dTz=Q}return e}function Hu(i,e=1500){let t=new br(1,1),n=new Mt({roughness:.6}),r=new gi(t,n,e);r.instanceMatrix.setUsage(hc),r.frustumCulled=!1,r.setColorAt(0,new it(1,1,1)),i.add(r);let s=new Tt,a=new ln,o=new it;return{I:r,pon(l,c){let u=0,h=(d,f,_,y,g)=>{u>=e||y<=.001||(s.compose(Ct(d,f,_),a,Ct(y,y,y)),r.setMatrixAt(u,s),o.set(g),r.setColorAt(u,o),u++)};for(let d of c){let f=l-d.t;if(f<0||f>(d.d||2.2))continue;let _=Fn(Math.floor(d.t*97)+3),y=d.n||40,g=d.f||1,p={polvo:["#fff","#e9f3fb","#cfe3ee"],agua:["#eafcff","#9fe4f5","#ffffff"],chispa:["#ffd84a","#ff9a2a","#fff3b0"],vapor:["#fff","#f0f4f8"],confeti:["#ff4d5a","#ffc83d","#4ccf6a","#3fa9ff","#b06cff","#fff"],tuerca:["#aab3c2","#8d96a8"]}[d.k];for(let v=0;v<y;v++){let b=_()*6.283,S=_(),C=_(),M=p[Math.floor(_()*p.length)],m=_(),E=_();if(d.k=="polvo"){let w=(d.r||6)*(.6+.4*S)+zi(f/1.2)*9*g*C,R=(.5+m*1.1)*g*(1-lt(f/1.25))*lt(f*12);h(d.x+Math.cos(b)*w,d.y+.4+zi(f)*2.4*C*g,d.z+Math.sin(b)*w*.6,R,M)}else if(d.k=="vapor"){let w=(f*1.2+E)%1,R=lt(f*4)*lt(((d.d||2.2)-f)*3);h(d.x+(d.dx||1)*w*9*(.6+S)+(S-.5)*3,d.y+w*4*C,d.z+(C-.5)*3,(.4+w*1.5)*(1-w)*R*g,M)}else{let w=(d.k=="confeti"?.9:.6)+.5*S,R=Math.cos(b)*(4+14*C)*g,D=Math.sin(b)*(4+14*C)*g*.7,k=(12+22*S)*g*w,N=d.k=="confeti"?14:34,H=d.y+k*f-N*f*f/2;if(H<(d.sue??-.5))continue;h(d.x+R*f+(d.r||0)*Math.cos(b),H,d.z+D*f+(d.r||0)*Math.sin(b)*.6,(d.k=="chispa"?.16:d.k=="tuerca"?.5:.22+.4*m)*g**.5*(1-.6*lt(f/(d.d||2.2))),M)}}}r.count=u,r.instanceMatrix.needsUpdate=!0,r.instanceColor&&(r.instanceColor.needsUpdate=!0)}}}Hs();function Vu(i,e,t,n){let r={};for(let F of i.L)r[F.id]=F;let s=F=>r[F].a,a=F=>r[F].b,o=(F,te)=>r[F].w[Math.min(te,r[F].w.length-1)],l=[],c=[],u=[],h=[],d=[],f=[],_=[],y=[[-9,"atento"]],g=[],p=[],v=[[0,0]],b=[],S=[],C=e,M=F=>e[F].w,m={L:r,A:s,B:a,cam:l,cargas:c,golpes:u,parts:h,rot:d,cards:f,sbE:y,sbL:g,sfx:p,mood:v,noche:b,ov:S,reg:_},E=(F,te,Ce=1,Fe={})=>p.push({t:+F.toFixed(3),n:te,g:Ce,...Fe}),w=(F,te,Ce=0,Fe=0,at=null)=>{u.push([F,te]),te>.25&&h.push({t:F,k:"polvo",x:Ce,y:at??ut,z:Fe,r:4+te*4,n:20+te*40|0,f:.6+te*.6}),E(F,te>1.1?"boom":te>.5?"pisada":"paso",lt(.35+te*.5,.2,1.1))},R=n.suelo,D=e,k=F=>(D[F].b[2]-D[F].b[0])*t[F].k,N=F=>(D[F].b[3]-D[F].b[1])*t[F].k+t[F].pl*t[F].k,H=(F,te)=>({sq:.012*Math.sin(F*2.6+te)}),L=(F,te,Ce,Fe,at={})=>t[F].add(te,pt=>{let Nt=n.habla(t[F].c,pt),_t=at.f2?at.f2(pt):{};return{p:[Ce,at.y??R(Ce,Fe),Fe],...H(pt,t[F].sd),dy:Nt*N(F)*.02,rz:.02*Math.sin(pt*1.7+t[F].sd)+(Nt>.05?.03*Math.sin(pt*9):0),k:at.k,..._t}}),K={pisa:{p:.62,a:.05,h:.9,r:.075,g:.75},corre:{p:.2,a:.03,h:.8,r:.12,g:.12},puntas:{p:.3,a:.015,h:.4,r:.03,g:0},pato:{p:.32,a:.02,h:.5,r:.17,g:.2},marcha:{p:.4,a:.03,h:1.1,r:.05,g:.4},tranqui:{p:.5,a:.02,h:.5,r:.05,g:.25}},O=(F,te,Ce,Fe,at,pt,Nt,_t="tranqui",Jt={})=>{let Kt=K[_t],Dt=Math.max(1,Math.round((Ce-te)/Kt.p)),vn=(Ce-te)/Dt,Vt=N(F);if(Kt.g&&!Jt.mudo)for(let nn=1;nn<=Dt;nn++){let Xt=nn/Dt;w(te+nn*vn-.03,Kt.g*lt(Vt/30,.08,1)*(Jt.g||1),$e(Fe,pt,Xt),$e(at,Nt,Xt)+2)}t[F].add(te,nn=>{let Xt=lt((nn-te)/vn,0,Dt-1e-4),T=Math.floor(Xt),B=Xt-T,ce=_t=="pisa"?ft(lt(B*1.5)):B,j=(T+ce)/Dt,ee=T%2?1:-1,Ge=Math.sin(Math.PI*lt(B*1.35)),Je=$e(Fe,pt,j),He=$e(at,Nt,j),qe=Math.sign(pt-Fe)||1;return{p:[Je,Jt.y??R(Je,He),He],dy:Ge*Vt*Kt.a,rz:ee*Kt.r*Math.sin(Math.PI*B)-(_t=="corre"?.14*qe:0),sq:.05*Math.exp(-B*9)*(T>0?1:0),pie:ee>0?[[0,Ge*Kt.h],[0,0]]:[[0,0],[0,Ge*Kt.h]],k:Jt.k}})},X=(F,te,Ce,Fe,at,pt,Nt,_t={})=>{let Jt=_t.h??Math.max(6,N(F)*.45),Kt=Ce-te;E(te,_t.snd||"salto",.5),t[F].add(te-.18,Dt=>{let vn=wt(Dt,te-.18,te),Vt=(Dt-te)/Kt;if(Vt<0)return{p:[Fe,_t.y0??R(Fe,at),at],sq:.16*vn,k:_t.k};if(Vt<1){let T=_t.y0??R(Fe,at),B=_t.y1??R(pt,Nt),ce=_t.pesado?Vt**1.5:Vt;return{p:[$e(Fe,pt,Vt),$e(T,B,Vt)+Jt*4*ce*(1-ce)+0,$e(at,Nt,Vt)],sq:-.07*Math.sin(Math.PI*Vt),rz:(_t.gira||0)*Math.PI*2*ft(Vt),vol:_t.gira?1:0,pie:[[-.2,.3],[.2,.3]],k:_t.k}}let nn=Dt-Ce,Xt=(_t.sq??.2)*Math.exp(-nn*6)*Math.cos(nn*17);return{p:[pt,_t.y1??R(pt,Nt),Nt],sq:Xt,rz:0,k:_t.k}})},J=(F,te,Ce={})=>{let Fe=t[F];E(te,"pop",.6),Fe.add(te,at=>{let pt=Un((at-te)/.55);return{p:[Fe.X,.7+1.6*Math.sin(Math.PI*lt((at-te)/.55)),Fe.Z],f:1,m:1,k:Math.max(.02,pt)/Fe.k,cara:1}})},pe=(F,te,Ce,Fe,at,pt={})=>{let Nt=t[F],_t=Ce-te,Jt=pt.h??46;E(te,"vuelo",.6,{d:_t}),Nt.add(te,Kt=>{let Dt=lt((Kt-te)/_t),vn=ft(Dt),Vt=1-ft(Dt/(pt.pf||.32)),nn=1-ft((Dt-(pt.m0||0))/(pt.m1||.6)),Xt=Kt-Ce;return Dt>=1?{p:[Fe,R(Fe,at),at],sq:(pt.sq??.2)*Math.exp(-Xt*6)*Math.cos(Xt*17),k:1}:{p:[$e(Nt.X,Fe,vn),$e(.7,R(Fe,at),vn)+Jt*4*vn*(1-vn),$e(Nt.Z,at,vn)],f:Vt,m:nn,k:$e(1/Nt.k,1,ft(Dt*1.4)),rz:(pt.gira||0)*6.283*ft(Dt),pie:[[-.2,.3],[.2,.3]]}})},he=(F,te)=>t[F].add(te,()=>({v:0})),Ie=(F,te,Ce,Fe=0)=>c.push({t:F,c:te,k:Ce,d:Fe}),Le=(F,te)=>c.push({t:F,c:te,k:0,d:0,fin:1}),$=(F,te,Ce,Fe={})=>{w(F,Ce,Fe.x||0,Fe.z||0),Ie(F,te,Fe.kg??M(te),0),E(F+.02,"aguja",.35),Ce>.6&&E(F+.05,"muelle",.5*Ce)},xe=(F,te,Ce,Fe={})=>f.push({t0:F,t1:te,c:Ce,...Fe}),me=(F,te,Ce,Fe={})=>d.push({t0:F,t1:te,s:Ce,...Fe}),ke=(...F)=>{for(let te=0;te<F.length;te+=2)y.push([F[te],F[te+1]]);y.sort((te,Ce)=>te[0]-Ce[0])},W=(F,te,Ce,Fe,at,pt=6,Nt=0,_t={})=>l.push({t:F,x:te,y:Ce,z:Fe,d:at,el:pt,az:Nt,..._t}),Ze=(F,te,Ce,Fe={})=>{let at=(Fe.x??t[te]?.X??ki(D[te].lo))+(Fe.dx||0),pt=(Fe.z??Mi(D[te].la))+(Fe.dz||0);W(F,at,0,pt,Ce/1.02,Fe.el??58,Fe.az??0,{vz:-Ce*.018,...Fe})},re=(F,te,Ce={})=>W(F,Ce.x||0,Ce.y??26,Ce.z||0,te,Ce.el??5,Ce.az??0,{vd:-te*.012,...Ce}),Q=(F,te={})=>W(F,te.x??0,te.y??13.5,8,te.d??36,te.el??3,te.az??0,{vd:-.6,...te}),Pe=(F,te={})=>W(F,0,6.4,8,te.d??23,2,0,{vd:-.7,...te}),we=(F,te,Ce={})=>{let Fe=N(te);W(F,Ce.x||0,ut+Fe*(Ce.yy??.5),0,Math.max(Fe*1.75,k(te)*1.05,Ce.min||16)*(Ce.f||1.12),Ce.el??3,Ce.az??0,{vd:-.35,...Ce})},ae=40,Ae=a("a3")+.55;t.CA.add(0,()=>({v:0})),O("CA",0,s("a3")-.15,-88,0,-34,0,"pisa",{g:1.5}),L("CA",s("a3")-.15,-34,0),t.CA.expr(0,"orgullo",s("a3")-.1,"feliz",Ae+.35,"duda",s("a5")+.2,"verguenza",s("a7"),"feliz").mira(0,.8,-.5,s("a3"),.6,-.4,s("a5"),0,.1),W(0,-84,31,0,70,-2,-20,{vx:9.5,vd:3}),W(a("a1")-1.4,-22,25,0,104,4,-6,{f:1.1,vx:2}),Q(s("a2")-.05,{x:-1}),ke(0,"susto",s("a2")-.1,"panico",Ae+.7,"duda",s("a7"),"orgullo",s("a9")-.1,"miedo"),g.push([0,-1,.7],[Ae,0,.8],[s("a4"),0,.2],[s("a7"),0,0]),re(s("a3")-.1,100,{y:31,x:-10}),X("CA",a("a3")-.2,Ae,-34,0,0,0,{h:15,pesado:1,sq:.26}),$(Ae,"CA",1.5),me(Ae,Ae+.6,"THUD!",{x:.5,y:.2,k:150,c:"#ffd84a",r:-.06}),Pe(Ae+.62),xe(Ae+.7,s("a7")-.1,"CA"),Q(s("a4")-.02,{f:0}),we(s("a5")-.1,"CA",{f:1.02,yy:.45}),me(o("a1",2),a("a1")+.4,"CANADA",{x:.5,y:.15,k:130}),me(o("a1",4),a("a1")+.4,"2ND BIGGEST COUNTRY ON EARTH",{x:.5,y:.235,k:46,c:"#ffd84a"}),L("CA",Ae+1.2,0,0),n.ola(s("a7"),s("a8")+.6),W(s("a7")-.15,20,0,-22,235,64,0,{f:1,vd:-6,vx:-5});let Re=o("a7",11);me(s("a7")+.4,Re-.1,"EVERY COUNTRY ON EARTH",{x:.5,y:.13,k:92}),W(Re-.25,19.8,10.2,8,27,3,-8,{vd:-.8,f:0}),W(Re+2,3.6,4.5,8,10,2,0,{vd:-.7}),W(o("a7",20)-.12,19.8,10.4,8,22,2,14,{vd:-1.2,vaz:-4}),me(o("a7",20)-.05,a("a7")+.2,"NOT ONE GRAM MORE",{x:.5,y:.16,k:80,c:"#ff5a5a"}),Pe(s("a8")-.05,{d:20}),p.push({t:s("a8"),n:"sirena",g:.35,d:a("a8")-s("a8")}),S.push(["sir",s("a8")-.1,s("a9")+.2]),S.push(["ag",s("a8")+.2,a("a8")-.2,1477]),me(o("a8",6),a("a8")+.1,"WHO?",{x:.16,y:.2,k:150,c:"#ffd84a"}),Q(s("a9")-.1),Le(s("a7"),"CA"),re(s("b1")-.25,46,{y:28,f:.7}),n.lluvia(s("b1")+.2,o("b1",7)),$(o("b1",7)+.35,"x1",.7,{kg:1}),me(s("b1")+.5,a("b1")+.9,"1,000,000 PEOPLE",{x:.33,y:.16,k:92}),me(o("b1",7),a("b1")+.9,"= 1 KG",{x:.7,y:.16,k:112,c:"#ffd84a"}),ke(s("b1"),"ilusion",s("b3")-.1,"susto",s("b4")-.1,"grito",a("b4")+.3,"atento"),g.push([s("b1"),0,1],[s("b5"),-.8,.3]),he("CA",s("a7")),Le(s("b2")-.1,"x1"),W(s("b2")-.1,0,ut+3,0,15,4,0,{vd:-.7}),me(o("b2",1),a("b2")+.3,"YOU: 1 MILLIGRAM",{x:.5,y:.17,k:92}),n.uno(s("b2")-.1,a("b2")+.45),W(s("b3")-.1,0,36,0,104,1,0,{vd:3,f:.8}),n.globo({t0:s("b3")-.1,t1:a("b4")+.5,y:[92,52,47],k:19}),me(o("b3",4),a("b4")+.2,"8,300 KG",{x:.22,y:.3,k:140,c:"#ff5a5a"}),Q(s("b4")-.1);let Ve=["RU","GL","AU","KZ","CA"],I=[-150,-108,-76,-52,-28];t.AU.k=t.AU.k;for(let F=0;F<5;F++){let te=Ve[F],Ce=s("b5")-.5+F*.14;t[te].add(Ce-.05,Fe=>{let at=Fe-Ce;return{p:[I[F],ut+(at<.35?14*(1-at/.35)**2:0),-3-F*.2],sq:.14*Math.exp(-Math.max(0,at-.35)*6)*Math.cos((at-.35)*16)*(at>.35?1:0)+.01*Math.sin(Fe*2+F),rz:.02*Math.sin(Fe*1.6+F)}}),t[te].expr(Ce,"orgullo",a("b5")-1.1,F%2?"susto":"miedo"),he(te,s("c1")-.12),w(Ce+.35,.5,I[F],0)}W(s("b5")-.35,-28,33,0,86,3,-10,{f:0,vx:-17}),W(o("b5",7)-.1,-150,40,0,92,2,14,{vx:15});let q=s("c1")-.12;L("CA",q,0,0),Ie(q,"CA",M("CA")),we(q,"CA",{f:.95,yy:.42}),xe(q,a("c1")+.1,"CA"),me(o("c1",14),a("c1")+.35,"CALIFORNIA: 39.2 KG",{x:.72,y:.86,k:54,c:"#ffd84a"}),t.CA.expr(q,"duda",s("c3"),"verguenza").mira(q,0,.1),Ze(s("c2")-.1,"CA",118,{f:.9,z:Mi(58),el:66,az:-4}),b.push([s("c2")+.2,s("c3")-.1,"CA"]),n.contorno("CA",s("c2"),s("c3")-.1),me(o("c2",9),a("c2")+.3,"ALMOST EVERYONE LIVES HERE",{x:.5,y:.8,k:62,c:"#ffd84a"}),we(s("c3")-.1,"CA",{f:.9,yy:.4});let Y=a("c4")+.62;for(let F=0;F<3;F++)X("AU",s("c4")-.1+F*.52,s("c4")+.32+F*.52,-92+F*18,0,-74+F*18,0,{h:12,sq:.14});w(s("c4")+.32,.5,-74),w(s("c4")+.84,.5,-56),w(s("c4")+1.36,.5,-38),L("AU",s("c4")+1.6,-38,0),X("AU",Y-.55,Y,-38,0,0,0,{h:15,sq:.24}),t.AU.expr(s("c4"),"orgullo",Y+.5,"susto",s("c5")-.1,"grito",a("c5")+.2,"duda",s("c8")-.1,"enfado"),X("CA",Y-.12,Y+.75,0,0,58,-6,{h:26,gira:-1,y1:ut}),t.CA.expr(Y-.1,"panico",Y+1,"mareo"),L("CA",Y+1.4,58,-6,{y:ut}),Le(Y-.1,"CA"),$(Y,"AU",1.2),xe(Y+.3,s("c6")+1.4,"AU"),E(Y+.76,"boing",.6),re(s("c4")-.15,116,{y:29,x:-16,f:0,vx:3}),we(s("c5")-.12,"AU",{f:.95}),ke(s("c4"),"atento",Y,"dientes",Y+.7,"listo"),X("AU",o("c6",2)-.1,o("c6",2)+.75,0,0,44,-2,{h:16}),L("AU",o("c6",2)+1.3,44,-2),Le(o("c6",2)-.05,"AU"),w(o("c6",2)+.75,.7,44),he("CA",o("c6",2)-.2);let Z=s("c7")-.25;O("NP",o("c6",3),Z-.5,-44,1,-17,1,"marcha"),X("NP",Z-.42,Z,-17,1,0,1,{h:7}),$(Z,"NP",.8),xe(Z+.1,s("c10")-.1,"NP"),t.NP.expr(o("c6",3),"feliz",s("c7")-.1,"orgullo",s("c9")-.1,"listo").mira(s("c8"),.9,.2),t.AU.mira(o("c6",2)+.8,-.9,-.1),re(o("c6",3)-.1,66,{y:26,x:-14,vx:4}),we(s("c7")-.3,"NP",{min:18,f:1,yy:.45}),me(o("c6",7),a("c6")+.5,"52\xD7 SMALLER",{x:.5,y:.17,k:84,c:"#ffd84a"}),W(s("c8")-.05,41,36,-2,56,3,8,{}),we(s("c9")-.1,"NP",{min:16,f:.95,yy:.45}),ke(Z,"dientes",Z+.8,"ilusion"),L("NP",Z+.7,0,1),he("AU",s("c10")-.1),he("NP",s("c10")-.1),Le(s("c10")-.1,"NP"),J("GL",s("c10")+.35),Ze(s("c10")-.1,"GL",185,{f:0,dz:34,el:62,vz:-3}),t.GL.expr(s("c10")-.1,"orgullo",a("c11")+1.2,"susto",s("c12")+5,"verguenza"),me(o("c10",7),a("c11")+.2,"GREENLAND",{x:.5,y:.84,k:120});let V=a("c11")+1.15;pe("GL",s("c11")-.1,V,0,0,{h:70,m0:.35,m1:.55,pf:.3}),W(s("c11")+.35,28,62,-60,150,16,8,{f:.9}),W(V-.85,0,30,0,74,4,0,{f:.8}),$(V,"GL",.15),L("GL",V+.8,0,0),xe(o("c12",14)-.1,s("c14")-.1,"GL",{sub:"TERRITORY OF DENMARK"}),me(V+.1,V+.9,"plink",{x:.62,y:.3,k:70,c:"#ffffff"}),we(s("c12")+1.2,"GL",{f:1.05,yy:.45}),ke(V-.6,"miedo",V+.4,"duda",s("c13")-.1,"listo",a("c13")+.6,"atento"),Pe(o("c12",14)-.35,{d:21}),we(a("c12")-.35,"GL",{f:1}),Q(s("c13")-.1,{d:31});let fe=a("c14")+.62;he("GL",s("c14")-.1),Le(s("c14")-.1,"GL");for(let F=0;F<4;F++)X("MN",s("c14")-.3+F*.44,s("c14")+.06+F*.44,-84+F*14,0,-70+F*14,0,{h:7,sq:.12}),w(s("c14")+.06+F*.44,.3,-70+F*14);L("MN",s("c14")+1.5,-28,0),X("MN",fe-.5,fe,-28,0,0,0,{h:12}),$(fe,"MN",.5),xe(fe+.2,s("c16")-.05,"MN"),L("MN",fe+.8,0,0),t.MN.expr(0,"euforia",o("c15",5),"verguenza"),re(s("c14")-.12,84,{y:28,x:-22,vx:6,f:0}),we(fe-.1,"MN",{f:1.15}),n.ciudad(o("c15",5),a("c15")+.4);let P=a("c16")+.62;he("MN",s("c16")-.12),Le(s("c16")-.12,"MN"),O("KZ",s("c16")-.1,P-.6,-70,0,-26,0,"marcha"),X("KZ",P-.5,P,-26,0,0,0,{h:10}),$(P,"KZ",.9),xe(P+.25,o("c17",3)+1.6,"KZ"),t.KZ.expr(s("c16")-.2,"orgullo",s("c17")+.6,"duda",s("c18"),"susto"),re(s("c16")-.12,92,{y:28,x:-18,vx:5,f:0}),we(P-.1,"KZ",{f:1.12}),X("KZ",o("c17",3),o("c17",3)+.8,0,0,42,-2,{h:13}),Le(o("c17",3)+.1,"KZ"),L("KZ",o("c17",3)+1.4,42,-2),t.KZ.mira(o("c17",3)+.8,-.9,-.2);let de=a("c17")+.55;t.NL.add(o("c17",4)-.2,F=>{let te=wt(F,o("c17",4)-.2,de-.45);return{p:[$e(-60,-17,te),ut,2],vol:1,rz:-te*14,dy:Math.abs(Math.sin(F*9))*.4}}),X("NL",de-.42,de,-17,2,0,2,{h:7}),$(de,"NL",.7),xe(de+.1,s("d1")-.1,"NL"),L("NL",de+.6,0,2),t.NL.expr(0,"euforia"),re(o("c17",4)-.1,60,{y:26,x:-14,vx:5}),we(de-.15,"NL",{min:17,f:1,yy:.45}),me(o("c17",7),a("c17")+.4,"65\xD7 SMALLER",{x:.5,y:.17,k:84,c:"#ffd84a"}),Q(s("c19")-.1),ke(de,"dientes",de+.7,"atento",s("c19")-.1,"listo",a("c19")+.3,"atento"),he("KZ",s("d1")-.1),he("NL",s("d1")-.1),Le(s("d1")-.1,"NL"),t.RU.X=ki(100),Ze(s("d1")-.1,"RU",215,{f:0,z:Mi(58),x:ki(100),el:60,vz:-6}),J("RU",o("d1",2)),t.RU.expr(0,"orgullo",s("d1")-.1,"orgullo",a("d5")+.5,"feliz",s("d7")-.2,"mira",s("d10")-.3,"duda",s("d11")-.2,"grito",s("d13")-.2,"duda",s("d15")-.2,"miedo"),t.RU.add(s("d2")-.15,F=>{let te=F-s("d2")+.15;return{p:[-66,ut+(te<.4?40*(1-te/.4)**2:0),0],sq:te>.4?.15*Math.exp(-(te-.4)*5)*Math.cos((te-.4)*15):-.05,rz:.012*Math.sin(F*1.5)}}),w(s("d2")+.25,1.5,-66),W(s("d2")-.15,-60,38,0,88,-3,-10,{});let ve=a("d4")+.6;O("RU",s("d3")-.05,s("d4")-.1,-66,0,-46,0,"pisa",{g:1.6}),W(s("d3")-.1,-34,34,0,128,2,-14,{f:.6,vx:4}),me(o("d3",1),a("d3")+.6,"11 TIME ZONES",{x:.5,y:.14,k:88}),L("RU",s("d4")-.1,-46,0),Q(s("d4")-.1,{d:33}),ke(s("d3"),"panico",s("d4")-.1,"miedo"),X("RU",ve-.6,ve,-46,0,0,0,{h:16,pesado:1,sq:.26}),re(a("d4")+.02,150,{y:34,x:-8}),$(ve,"RU",1.9),h.push({t:ve,k:"agua",x:0,y:0,z:10,r:16,n:90,f:1.5}),xe(ve+.3,s("d6")+.3,"RU"),L("RU",ve+1,0,0),we(s("d5")+.1,"RU",{f:.86,yy:.42}),ke(ve,"grito",ve+1,"dientes");let ye=-24;t.BD.expr(0,"feliz",s("d8")-.1,"ilusion",s("d10")+.5,"verguenza",s("d12")-.1,"listo").mira(s("d6"),.8,.7,s("d10")+.6,0,0,s("d12"),.6,.1),O("BD",a("d5")-.2,s("d6")+.3,-44,8,ye,8,"corre"),L("BD",s("d6")+.3,ye,8),t.RU.mira(s("d7")-.4,-.8,-.9,s("d10")-.3,-.1,-.8),W(s("d6")-.1,ye+3,ut+3.4,8,19,3,0,{vd:-.4}),W(s("d7")-.1,-8,34,0,82,6,-6,{}),W(s("d8")-.1,ye+2,ut+3.2,8,16,2,0,{}),Ze(s("d9")-.1,"RU",205,{f:0,z:Mi(60),x:ki(98),el:66,vz:-3}),n.suelto("RU",s("d9")-.1,s("d10")-1),n.relleno(o("d9",5),o("d9",8)+.6,a("d9")+1.3),me(o("d9",3),a("d9")+1.3,"115\xD7",{x:.5,y:.86,k:170,c:"#ffd84a"});let ge=s("d10")-.03;X("RU",ge-1,ge-.35,0,0,62,-4,{h:18}),w(ge-.35,.9,62),Le(ge-.95,"RU"),L("RU",ge+.4,62,-4),t.RU.mira(ge-.3,-.8,-.6),X("BD",ge-.5,ge,ye,8,0,2,{h:16,sq:.3}),L("BD",ge+.9,0,2),$(ge,"BD",2),h.push({t:ge,k:"agua",x:0,y:0,z:10,r:15,n:110,f:1.8},{t:ge,k:"chispa",x:0,y:ut-2,z:8,r:12,n:40,f:.9}),xe(ge+.15,s("d13")-.1,"BD"),W(ge-.98,2,30,2,82,4,0,{f:0}),W(ge+.03,0,20,4,62,3,0,{vd:-1}),ke(ge,"grito",a("d10")+.5,"mareo"),me(ge,ge+.6,"BOOM!",{x:.5,y:.2,k:170,c:"#ff5a5a",r:.05}),W(s("d11")-.1,60,40,-4,70,2,8,{}),W(s("d12")-.1,0,ut+3,2,19,3,0,{}),he("RU",s("d13")-.1),he("BD",s("d13")-.1),Le(s("d13")-.1,"BD"),n.densidad(s("d13")-.1,s("d14")-.1,o("d13",5),o("d13",12)),W(s("d13")-.1,-14,5,400,46,13,0,{vd:-.5}),W(o("d13",7)-.15,14,5,400,46,13,0,{f:.45,vd:-.4}),W(a("d13")-.5,0,6,400,74,12,0,{f:.5}),me(o("d13",5),s("d14")-.15,"9",{x:.29,y:.17,k:170,mundo:1}),me(o("d13",12),s("d14")-.15,"1,366",{x:.71,y:.17,k:170,c:"#ffd84a",mundo:1}),Ze(s("d14")-.1,"RU",205,{f:0,z:Mi(60),x:ki(98),el:62,vz:-4}),n.suelto("RU",s("d14")-.1,s("d15")-.1),n.lleno(s("d14")+.3,a("d14")+.6),S.push(["cuenta",s("d14")+.3,a("d14")+.7,0,22.4,"PEOPLE IN RUSSIA AT THAT DENSITY"]),t.RU.add(s("d15")-.1,F=>({p:[0,R(0,0),0],...H(F,1)})),we(s("d15")-.1,"RU",{f:.8,yy:.42}),Ie(s("d15")-.1,"RU",M("RU")),Le(s("e1")-.15,"RU"),he("RU",s("e1")-.15);let We=[["JP",-26],["EG",-40],["BD",-51],["PH",-60],["VN",-70]];for(let[F,te]of We)t[F]&&!t[F].poco&&(t[F].add(s("e1")-.15,Ce=>({p:[te,ut,0],...H(Ce,te),rz:.05*Math.sin(Ce*2.2+te)})),t[F].expr(s("e1")-.15,"listo"));re(s("e1")-.15,76,{y:28,x:-26,vx:4,f:0}),ke(s("e1")-.1,"miedo"),g.push([s("e1"),-.9,.6],[s("e2"),0,.8]);let Me=s("e2")+1.05;t.JP.add(s("e2")-.1,F=>({p:[-20,ut,0],rz:-.42*Math.sin(Math.PI*lt((F-s("e2"))/.85))})),t.JP.expr(s("e2")-.1,"feliz",s("e3"),"atento",o("e3",7),"miedo",s("e4")-.1,"verguenza"),X("JP",Me-.42,Me,-20,0,0,0,{h:9}),$(Me,"JP",1.1),xe(Me+.1,o("e3",7),"JP"),L("JP",Me+.7,0,0),we(s("e2")-.1,"JP",{x:-12,f:1.35}),we(s("e3")-.2,"JP",{f:1.1}),me(o("e3",4),o("e3",7)-.1,"RUSSIA: 45\xD7 BIGGER",{x:.72,y:.2,k:60,c:"#ffd84a"});let Ne=o("e3",7),A=a("e3")+.9;S.push(["serie",Ne,s("e5")-.9,"JP",[[2010,128.1],[2026,122.4],[2100,76.8]],Ne+.2,A]),t.JP.add(Ne,F=>{let te=n.serie([[0,128.1],[.25,122.4],[1,76.8]],wt(F,Ne+.2,A));return{p:[0,R(0,0),0],k:Math.sqrt(te/122.4),sq:.02*Math.sin(F*9)}});let x=s("e5")-.02;he("JP",x-.45),Le(x-.45,"JP"),O("EG",x-1.5,x-.46,-46,0,-18,0,"tranqui"),X("EG",x-.42,x,-18,0,0,0,{h:9}),$(x,"EG",1.1),xe(x+.1,s("e6")-.1,"EG"),t.EG.expr(x-1.5,"orgullo"),L("EG",x+.7,0,0),we(x-.9,"EG",{x:-3,f:1.2}),we(x+.05,"EG",{f:1.12}),Ze(s("e6")-.1,"EG",22,{f:0,el:70,x:t.EG.X+.7,z:Mi(27)}),b.push([s("e6")-.05,s("e7")-.1,"EG"]),n.contorno("EG",s("e6"),s("e7")-.1),me(o("e6",5),a("e6")+.4,"THE NILE",{x:.72,y:.42,k:80,c:"#ffd84a"}),he("EG",s("e6")-.1),he("BD",s("e6")-.1),Le(s("e6")-.1,"EG");let G=s("e7")+.5,ue=t.PH.par.length,oe=F=>G+.35+F*((a("e8")+.3-G)/ue);t.PH.expr(0,"feliz",s("e8"),"verguenza",s("e9"),"orgullo"),t.PH.add(s("e7")-.1,F=>({p:[0,R(0,0),0],rz:0,pz:te=>{let Ce=(F-oe(te)+.5)/.5;return te==0&&Ce<0?[-26,0,0,1]:Ce<=0?[-24-te*.9,Math.abs(Math.sin(F*7+te))*1.2-t.PH.g.p[te][1]*0,0,1]:Ce<1?[(-24-te*.9)*(1-Ce),14*Ce*(1-Ce)*2,0,1]:[0,0,0,1]}}));for(let F=0;F<ue;F++)Ie(oe(F),"PH"+F,M("PH")*(F==0?.5:.5/(ue-1))),(F%3==0||F<4)&&w(oe(F),F==0?.6:.2);L("PH",a("e8")+.5,0,0),W(s("e7")-.1,-12,30,0,56,4,0,{vx:2.4}),Q(s("e8")-.1,{d:40,y:18}),ke(s("e7"),"susto",s("e8")-.1,"grito",a("e8")+.2,"mareo"),we(s("e9")-.1,"PH",{f:1.15}),xe(s("e9")-.1,s("e10")-.05,"PH");for(let F=0;F<ue;F++)Le(s("e10")-.1,"PH"+F);he("PH",s("e10")-.1),t.ID.expr(0,"orgullo",s("e12"),"verguenza");let _e=a("e10")+.75,Te=t.ID.par.length;W(s("e10")-.1,0,58,0,78,2,-10,{}),t.ID.add(s("e10")-.1,F=>{let te=F<_e-.35?26+Math.sin(F*2):26*(1-Fu((F-_e+.35)/.35));return{p:[0,R(0,0)+te,0],pz:Ce=>{let Fe=Math.sin(Ce*7.3);return[0,(1-lt((F-_e+.35-Math.abs(Fe)*0)/.35))*(2+2*Math.sin(F*3+Ce)),0,1]},vol:1,sq:F>_e?.2*Math.exp(-(F-_e)*6)*Math.cos((F-_e)*17):0}}),re(_e-.6,88,{y:28}),$(_e,"ID",2.1),h.push({t:_e,k:"agua",x:0,y:0,z:10,r:15,n:110,f:1.8},{t:_e,k:"tuerca",x:0,y:ut-3,z:8,r:12,n:9,f:1}),L("ID",_e+.8,0,0),xe(_e+.3,s("e12")-.05,"ID"),we(s("e11")+.5,"ID",{f:.95}),me(o("e11",1),o("e11",4),"17,000 ISLANDS",{x:.5,y:.13,k:88,c:"#ffd84a"}),Q(s("e12")-.1,{d:34,y:16}),ke(_e,"grito",s("e12")-.1,"mareo",s("f1"),"feliz"),he("ID",s("f1")-.1),Le(s("f1")-.1,"ID");let se=n.crowd,ie=[[s("f2")-.05,1],[o("f6",0)+.2,2],[o("f6",3)+.1,3],[o("f6",5)+.1,6],[a("f6")+.2,10],[s("f7")+.6,20],[s("f8")+.7,50],[s("f9")+3.2,100],[a("f12")+.3,100],[s("f13")+1.1,142]];n.gente(ie,s("f14")+.55,s("f2")-.45);let le=F=>se.slice(0,F).reduce((te,Ce)=>te+M(Ce),0);for(let F=1;F<ie.length;F++)ie[F][1]>ie[F-1][1]&&c.push({t:ie[F-1][0],c:"g"+F,k:le(ie[F][1])-le(ie[F-1][1]),d:ie[F][0]-ie[F-1][0]+.2});for(let F=1;F<ie.length;F++)Le(s("f14")+.7,"g"+F);re(s("f1")-.1,60,{y:23,f:.8}),g.push([s("f1"),0,.5]),W(s("f2")-.4,0,ut+1.4,2,7.5,4,0,{}),Q(s("f3")-.1,{d:34,y:16}),ke(s("f3")-.1,"duda",s("f6"),"listo",s("f9"),"dientes",s("f12"),"miedo",s("f14")-.1,"grito",s("f14")+1.9,"mareo"),W(s("f4")-.1,0,ut+1.4,2,8,5,0,{}),xe(o("f4",2)-.1,s("f6")-.2,"VA"),W(s("f6")-.1,0,ut+2,0,17,10,0,{vd:1.2}),W(o("f6",6)-.1,0,ut+2.5,0,30,14,0,{f:.6,vd:2.5}),re(s("f8")-.1,54,{y:26,el:14,f:.7,vd:2}),S.push(["gente",s("f6")-.1,s("f14")+.7]),W(s("f9")+2.9,0,25,0,62,12,-16,{f:.5,vaz:4}),t.US.expr(0,"listo",s("f11"),"orgullo",s("g5")-.1,"enfado",a("g5")+.4,"duda",s("g5c")+1.6,"susto"),O("US",s("f10")-.75,s("f10")-0,96,-4,42,-4,"pisa",{g:.6}),L("US",s("f10"),42,-4),t.US.mira(s("f10"),-.7,-.4),W(s("f10")-.1,40,36,-4,76,3,10,{}),W(s("f11")-.1,16,28,0,104,6,6,{}),me(o("f11",5),a("f11")+.4,"105 COUNTRIES = 1 USA",{x:.5,y:.12,k:84,c:"#ffd84a"}),W(s("f12")-.1,0,26,0,58,9,0,{vd:-2}),["50?","80?","120?"].forEach((F,te)=>me(a("f12")+.15+te*.45,a("f12")+.6+te*.45,F,{x:.3+.2*te,y:.2,k:130,c:"#fff"})),re(s("f13")-.1,72,{y:28,el:12,vd:2.4}),me(s("f13")+.1,a("f13")+1,"142 COUNTRIES",{x:.5,y:.13,k:130,c:"#ffd84a"}),Q(s("f14")-.1,{d:34,y:16}),re(s("f14")+.5,92,{y:32}),E(s("f14")+.55,"boing",1),u.push([s("f14")+.55,1.2]),h.push({t:s("f14")+.6,k:"confeti",x:0,y:ut,z:0,n:120,f:1.2});let Be=a("g2")-.35;he("US",s("g1")-.1),re(s("g1")-.1,78,{y:27,f:0}),ke(s("g1")-.1,"atento"),t.NG.expr(0,"euforia",o("g4",4),"ilusion");for(let F=0;F<4;F++)X("NG",s("g2")-.35+F*.46,s("g2")+.03+F*.46,-66+F*12,0,-54+F*12,0,{h:6,sq:.1,gira:F==2?1:0});X("NG",Be+.02,Be+.45,-18,0,0,0,{h:9}),$(Be+.45,"NG",1.3),xe(Be+.6,o("g4",0)-.1,"NG"),L("NG",Be+1.1,0,0),W(s("g2")-.12,-30,29,0,58,4,-8,{vx:8}),we(Be+.3,"NG",{f:1.25}),me(o("g3",3),a("g3")+.3,"HALF ARE UNDER 19",{x:.72,y:.2,k:64,c:"#ffd84a"});let U=s("g4")+.1,ne=o("g4",5)+.6,Ee=(F,te,Ce,Fe,at)=>t[F].add(te,pt=>{let Nt=$e(Fe,at,ft(wt(pt,te,Ce)));return{p:[0,R(0,0),0],k:Math.sqrt(Nt/Fe),sq:.05*Math.sin(pt*11)*(pt<Ce?1:0),rz:.03*Math.sin(pt*3)}});Ee("NG",U,ne,242.4,476.7),S.push(["serie",U,s("g5")-.05,"NG",[[2026,242.4],[2100,476.7]],U,ne]),c.push({t:U,c:"NGx",k:476.7-242.4,d:ne-U}),W(U,0,33,0,66,4,0,{f:1.2,vd:1.2}),t.US.add(s("g5")-.6,F=>({p:[44,ut,-3],...H(F,2),rz:.03*Math.sin(F*4)})),me(o("g4",6),a("g4")+.5,"USA: 421",{x:.78,y:.86,k:70}),W(s("g5")-.12,42,37,-3,66,2,8,{}),t.US.mira(s("g5")-.2,-.8,.1);let Se=a("g5b")+.4;X("NG",Se-.75,Se-.15,0,0,-44,-3,{h:14,k:1.4}),L("NG",Se+.3,-44,-3,{k:1.4}),Le(Se-.7,"NG"),Le(Se-.7,"NGx"),O("CD",s("g5b")-.7,Se-.5,-66,3,-22,2,"tranqui",{}),X("CD",Se-.45,Se,-22,2,0,1,{h:10}),$(Se,"CD",1.2),t.CD.expr(0,"listo",s("g5c")+1,"feliz"),W(s("g5b")-.1,-14,30,0,72,4,-4,{vx:4}),we(Se+.02,"CD",{f:1.25});let Ue=o("g5c",7),ze=o("g5c",11)+.7;S.push(["serie",Ue-.6,s("g6")-.1,"CD",[[2026,116.5],[2100,430.7]],Ue,ze]),xe(Se+.2,Ue-.65,"CD"),L("CD",Se+.7,0,1),Ee("CD",Ue,ze,116.5,430.7),c.push({t:Ue,c:"CDx",k:314,d:ze-Ue}),W(Ue,0,36,0,84,3,0,{f:1,vd:1}),he("NG",s("g6")-.1),he("CD",s("g6")-.1),Le(s("g6")-.1,"CD"),Le(s("g6")-.1,"CDx"),he("US",s("g6")-.1),t.KR.expr(0,"atento",o("g6",5),"miedo",s("g7")-.1,"verguenza"),L("KR",s("g6")-.1,0,2),Ie(s("g6")-.1,"KR",51.6),we(s("g6")-.1,"KR",{min:14,f:1.25});let Qe=o("g6",7),be=a("g6")+.6;t.KR.add(Qe,F=>{let te=$e(51.6,21.8,ft(wt(F,Qe,be)));return{p:[0,R(0,2),2],k:Math.sqrt(te/51.6),sq:.04*Math.sin(F*15)*(F<be?1:0),rz:.02*Math.sin(F*3)}}),c.push({t:Qe,c:"KRx",k:-29.8,d:be-Qe}),S.push(["serie",Qe-.8,s("g7")-.05,"KR",[[2026,51.6],[2100,21.8]],Qe,be]),W(s("g7")-.1,0,ut+2.6,2,13,3,0,{}),he("KR",s("g8")-.1),Le(s("g8")-.1,"KR"),Le(s("g8")-.1,"KRx"),n.globo({t0:s("g8")-.1,t1:s("g9")-.1,y:[50,50,50],k:21,crece:[s("g8")+.6,o("g8",10)+.2]}),W(s("g8")-.1,0,44,0,92,3,0,{vd:.6}),S.push(["mundo",s("g8")+.1,s("g8b")-.05,s("g8")+.6,o("g8",10)+.2]),n.hamsters(o("g8b",6),s("g9")-.1),W(o("g8b",9)-.1,0,66,0,42,10,0,{f:.6}),me(o("g8b",9),s("g9")-.2,"+190 G EVERY DAY",{x:.5,y:.9,k:88,c:"#ffd84a"}),Q(s("g9")-.1),ke(s("g8"),"susto",s("g9")-.1,"enfado",s("h1"),"dientes"),re(s("h1")-.1,120,{y:33,vd:-3,f:0}),v.push([s("h1")-1,0],[s("h1"),.35]),me(s("h1")+.2,a("h1")+.9,"THE HEAVYWEIGHTS",{x:.5,y:.14,k:130,c:"#ffd84a"}),[["BR",-46],["PK",-72],["US",48],["CN",86]].forEach(([F,te],Ce)=>{t[F].add(s("h1")-.1,Fe=>{let at=Fe-s("h1")-.1-Ce*.16;return{p:[te,ut+(at<.35?50*(1-lt(at/.35))**2:0),-4],sq:at>.35?.13*Math.exp(-(at-.35)*5)*Math.cos((at-.35)*15):0,rz:.02*Math.sin(Fe*2+Ce)}}),F!="CN"&&w(s("h1")+.55+Ce*.16,.8,te)}),he("CN",s("h1")-.05);let nt=s("h2")-.02;t.BR.expr(0,"euforia"),O("BR",nt-1,nt-.5,-46,-2,-34,0,"corre"),X("BR",nt-.45,nt,-34,0,0,0,{h:16,gira:1}),$(nt,"BR",1.7),xe(nt+.1,s("h3")-.8,"BR"),L("BR",nt+.9,0,0),we(nt+.05,"BR",{f:1.05});let Xe=s("h3")-.02;X("BR",Xe-.8,Xe-.2,0,0,54,-8,{h:18}),L("BR",Xe+.3,54,-8),Le(Xe-.75,"BR"),O("PK",Xe-1.5,Xe-.46,-72,-3,-20,0,"corre",{}),X("PK",Xe-.42,Xe,-20,0,0,0,{h:9}),$(Xe,"PK",1.9),t.PK.expr(0,"orgullo"),xe(Xe+.1,s("h4")-.6,"PK"),L("PK",Xe+.8,0,0),W(Xe-.82,2,30,0,90,4,0,{}),we(Xe+.3,"PK",{f:1.15}),ke(nt,"grito",nt+.8,"dientes",Xe,"grito",Xe+.8,"mareo");let De=s("h4")-.02;he("PK",De-.5),Le(De-.5,"PK"),he("BR",De-.7),t.US.add(De-1.5,F=>{let te=wt(F,De-1.5,De-.5);return{p:[$e(60,24,te),ut,-2],rz:.12,pie:[[Math.sin(F*14)*.5,0],[-Math.sin(F*14)*.5,0]]}}),X("US",De-.45,De,24,-2,0,0,{h:16}),$(De,"US",2.3),t.US.expr(De-1.5,"orgullo",De,"euforia",s("h5")-.1,"duda",s("h6"),"atento",s("h7")-.1,"miedo",s("h8"),"panico"),h.push({t:De,k:"agua",x:0,y:0,z:10,r:15,n:120,f:2},{t:De,k:"confeti",x:0,y:ut+20,z:4,n:110,f:1.2}),xe(De+.15,s("h6")+.2,"US"),L("US",De+.9,0,0),W(De-1,10,32,0,100,4,6,{}),we(De+.05,"US",{f:1.02}),Q(s("h5")-.1),ke(De,"grito",s("h5")-.1,"listo",s("h7"),"susto",s("h9")-.1,"panico"),we(s("h6")-.1,"US",{f:1.25}),me(o("h6",0),o("h6",4)+.3,"3RD PLACE",{x:.5,y:.13,k:110,c:"#ffd84a"}),me(o("h6",14)-.3,a("h7"),"1,064 KG GAP",{x:.72,y:.2,k:84,c:"#ff5a5a"}),we(s("h7")-.1,"US",{f:.95}),v.push([s("h6"),.35],[s("h8")-.2,1.35]),t.US.mira(s("h7")+.4,-.9,.5),t.CN.k=t.CN.k,t.CN.expr(0,"listo",s("h13")-.1,"atento",s("h16")-.1,"verguenza"),O("CN",a("h7")+.1,s("h8")+.1,-120,-4,-78,-3,"pisa",{g:1.8}),L("CN",s("h8")+.1,-78,-3),W(s("h8")-.55,-74,38,-3,74,-3,-14,{}),Q(s("h9")-.1,{d:33}),X("US",s("h9")+.15,s("h9")+.9,0,0,66,-6,{h:20,gira:-1}),L("US",s("h9")+1.4,66,-6),Le(s("h9")+.2,"US"),t.US.mira(s("h9")+1,-.8,.2);let st=s("h10")-.15;O("CN",a("h9")+.05,st-.35,-78,-3,-26,0,"pisa",{g:1.7}),re(a("h9")-.05,150,{y:36,x:-14,vx:5}),t.CN.add(st-.34,F=>{let te=wt(F,st-.34,st+4.6),Ce=$e(-26,0,ft(te*1.6));return{p:[Ce,$e(ut,R(Ce,0),ft(te*2)),0],sq:.03*Math.sin(F*4)*(1-te),pie:[[0,.5*Math.max(0,Math.sin(te*9.4))],[0,.5*Math.max(0,-Math.sin(te*9.4))]]}});let xt=[o("h10",1),o("h10",2),o("h10",3),o("h10",4)];c.push({t:st,c:"CN",k:400,d:xt[0]-st+.1},{t:xt[0]+.1,c:"CN2",k:400,d:xt[1]-xt[0]},{t:xt[1]+.1,c:"CN3",k:400,d:xt[2]-xt[1]},{t:xt[2]+.2,c:"CN4",k:212.9,d:xt[3]-xt[2]});for(let F of xt)w(F+.1,1.3),h.push({t:F+.1,k:"tuerca",x:0,y:ut-4,z:8,r:12,n:6,f:1},{t:F+.1,k:"vapor",x:14,y:12,z:6,d:1.6,n:26,f:1.1},{t:F+.1,k:"vapor",x:-14,y:12,z:6,dx:-1,d:1.6,n:26,f:1.1}),E(F+.1,"crujido",.7);xe(st+.1,s("h13")-.05,"CN",{vivo:1}),Pe(xt[0]-.6,{d:25,vd:-.2}),W(xt[1]-.1,0,24,0,66,4,14,{vaz:-3}),W(xt[2]-.1,0,30,0,92,3,-8,{vaz:3}),W(a("h10")+.05,0,34,0,112,4,0,{}),S.push(["sir",xt[2],a("h12")+.3]),ke(st,"grito",a("h10")+.6,"dientes",s("h11")-.1,"mareo",s("h12")+1.8,"verguenza"),L("CN",st+4.7,0,0),Q(s("h11")-.1,{d:32,y:14}),W(s("h12")-.1,0,31,0,100,4,0,{}),me(o("h12",0),a("h12")+.3,"64 KG FROM THE LIMIT",{x:.5,y:.12,k:80,c:"#ff5a5a"}),we(s("h13")-.1,"CN",{f:.95,yy:.45}),v.push([s("h14")-.2,1.35],[s("h14")-.1,.4]);let En=o("h14",15)-.1,qr=o("h14",26)+.2;he("CN",s("h14")-.1),n.balancin(s("h14")-.1,s("h17")-.1,En,qr,o("h15",7)-.2,o("h15",11)+.2),W(s("h14")-.1,0,18,400,96,6,0,{vd:-1.2}),W(o("h14",3)-.12,-19,25,400,58,4,-10,{vd:-1.5,vaz:1.5}),W(o("h14",10)-.12,20,24,400,50,4,10,{vd:-1.5,vaz:-1.5}),W(o("h14",15)-.12,0,18,400,96,6,0,{vd:-1}),W(o("h14",22)-.12,0,19,400,82,3,-9,{vd:-1.5,vaz:4}),W(o("h15",0)-.05,-16,20,400,66,5,-6,{f:.6});for(let F of["CN","CN2","CN3","CN4"])Le(s("h14")-.1,F);he("US",s("h14")-.1),Q(s("h17")-.1),ke(s("h17")-.1,"ilusion",a("h17")+.3,"duda",s("i1")+.6,"susto",s("i2")-.1,"grito",s("i3"),"miedo"),v.push([s("h17")-.2,.4],[s("h17"),.2],[s("i1")-.4,.2],[s("i1")+1.2,1.75]),g.push([s("h17"),0,.1],[a("h17")+.35,-.9,.8]),W(s("i1")-.15,-70,30,0,96,-3,-12,{f:0}),t.IN.expr(0,"listo",s("i3")-.1,"feliz",s("i4"),"atento",s("i9")-.1,"feliz",n.tB-0,"grito").mira(s("i1"),.6,-.3,s("i4"),.1,-.8),t.IN.add(s("i1")-.15,F=>{let te=ft(wt(F,s("i1")-.15,s("i1")+1.6));return{p:[$e(-108,-72,te),ut,0],...H(F,3),pie:[[0,.5*Math.max(0,Math.sin(F*9))*(te<1?1:0)],[0,.5*Math.max(0,-Math.sin(F*9))*(te<1?1:0)]]}}),me(o("i1",0),a("i1")+.4,"INDIA",{x:.5,y:.14,k:150,c:"#ffb03a"});for(let F=0;F<4;F++)w(s("i1")+.1+F*.4,.8,-90);Q(s("i2")-.1,{d:31}),we(s("i3")-.1,"IN",{x:-72,f:1.05});let Bt=[o("i4",0)+.8,o("i4",2)+.3,o("i4",3)+.3,o("i4",4)+.5],Si=s("i4")-.75;O("IN",a("i3")+.1,Si,-72,0,-24,0,"tranqui",{}),re(a("i3")+.02,126,{y:32,x:-14}),t.IN.add(Si,F=>{let te=wt(F,Si,Bt[3]),Ce=$e(-24,0,ft(te*1.3));return{p:[Ce,$e(ut,R(Ce,0),ft(te*2.4)),0],rz:.03*Math.sin(F*1.7),pie:[[0,.7*Math.max(0,Math.sin(te*7))],[0,.7*Math.max(0,-Math.sin(te*7))]]}}),c.push({t:Si,c:"IN",k:1e3,d:Bt[0]-Si},{t:Bt[0],c:"IN2",k:300,d:Bt[1]-Bt[0]},{t:Bt[1],c:"IN3",k:100,d:Bt[2]-Bt[1]},{t:Bt[2],c:"IN4",k:70,d:Bt[3]-Bt[2]},{t:s("i5")+.2,c:"IN5",k:6.626,d:a("i5")-s("i5")}),L("IN",Bt[3]+.1,0,0,{f2:F=>({sq:.01*Math.sin(F*2),dy:0})});for(let F of Bt)w(F-.05,1.1),h.push({t:F,k:"tuerca",x:0,y:ut-4,z:8,r:12,n:8,f:1.1},{t:F,k:"chispa",x:0,y:ut-4,z:8,r:12,n:26,f:.8},{t:F,k:"vapor",x:14,y:12,z:6,d:2.4,n:34,f:1.3},{t:F,k:"vapor",x:-14,y:12,z:6,dx:-1,d:2.4,n:34,f:1.3}),E(F,"crujido",1);S.push(["sir",Bt[1],s("i6")-.1]),xe(Si+.1,a("j3")+.78,"IN",{vivo:1}),Pe(Bt[0]-1,{d:25,vd:-.3}),W(Bt[0]+.35,0,24,0,60,2,16,{vaz:-4}),W(Bt[1]+.15,8,17,8,30,4,24,{vaz:-3}),W(Bt[2]+.1,0,30,0,96,3,-6,{vaz:2}),W(s("i5")-.1,0,12,6,54,2,0,{vd:-3}),Pe(o("i5",1)+.6,{d:19,vd:-.25}),ke(s("i4"),"dientes",Bt[1],"grito",s("i5"),"mareo",s("i6")-.1,"miedo",s("i8")+1.6,"ilusion",s("j1")+.3,"susto",s("j2")-.1,"grito",a("j2")+.5,"panico"),Q(s("i6")-.1,{d:29,vd:-.35}),t.US.add(s("i7")-.2,F=>({p:[50,ut,-3],...H(F,2)})),t.US.expr(s("i7")-.3,"susto",s("i8"),"ilusion",s("j3"),"miedo",n.tB,"panico").mira(s("i7"),-.8,.1),W(s("i7")-.1,47,37,-3,58,2,8,{}),W(s("i8")-.1,0,31,0,104,4,0,{vd:-1.5}),me(o("i8",2),o("i8",5)+.3,"374 G LEFT",{x:.5,y:.12,k:90,c:"#ff5a5a"}),h.push({t:o("i8",7),k:"confeti",x:0,y:ut+24,z:4,n:200,f:1.4}),v.push([s("i8"),1.75],[s("i8")+2,.4]),we(s("i9")-.1,"IN",{f:.95,yy:.45});let _n=a("j3")+.55;t.IS.expr(0,"euforia",s("j2")-.1,"susto",s("j3")-.1,"feliz",_n+1.2,"atento",n.tB,"grito",s("j4")-.3,"verguenza").mira(s("j1"),-.3,.3,s("j4"),0,0),O("IS",s("j1")-.6,s("j1")+.3,46,8,27,8,"corre"),L("IS",s("j1")+.3,27,8),W(s("j1")-.1,24,ut+3.4,8,17,3,4,{}),Q(s("j2")-.1,{d:26,vd:-2}),u.push([s("j2"),.5]),W(s("j3")-.1,24,ut+3.2,8,15,3,0,{}),X("IS",_n-.5,_n,27,8,9.5,8,{h:7,sq:.15}),w(_n,.1,9.5,8),L("IS",_n+.6,9.5,8),c.push({t:_n,c:"IS",k:.4024,d:1.1}),xe(_n+.25,n.tB,"IS"),W(_n-.45,14,28,6,36,6,8,{vd:-.4}),Pe(_n+.35,{d:15,vd:-.5}),E(_n+1.15,"tic",1),Q(_n+1.45,{d:24,vd:-.2}),n.rompe();let xn=n.tB;W(xn-.04,0,30,0,96,3,0,{vd:7}),W(xn+1.15,0,26,0,128,9,14,{vaz:-7}),W(xn+2.75,0,20,0,110,6,-6,{vaz:3}),me(xn,xn+.9,"CRAAACK!",{x:.5,y:.22,k:210,c:"#ff5a5a",r:-.05}),E(xn,"rotura",1.2),E(xn+.05,"boom",1.2),E(xn+1.9,"splash",1),u.push([xn,3.2]),W(s("j4")-.45,8,5,10,20,7,0,{}),v.push([xn-.2,.4],[xn+2,0]),W(s("k1")-.1,4,8,8,74,9,-8,{vaz:3}),me(o("k1",0),o("k1",2)-.05,"NOT CHINA",{x:.5,y:.14,k:100}),me(o("k1",2),o("k1",4)-.05,"NOT INDIA",{x:.5,y:.14,k:100}),me(o("k1",4),a("k1")+.4,"ICELAND: 402 GRAMS",{x:.5,y:.14,k:120,c:"#ffd84a"}),W(s("k2")-.1,-8,10,4,64,6,6,{}),S.push(["dias",o("k2",2),a("k2")+.3]),W(s("k3")-.1,-15,3.4,13,24,5,0,{}),W(s("k4")-.1,14,0,-20,215,60,0,{f:.7,vd:-5}),n.ola(s("k4")+.1,i.total+2),me(s("k4")+.35,i.total+1,"HOW MUCH DOES YOUR COUNTRY WEIGH?",{x:.5,y:.5,k:92,c:"#ffd84a",fin:1});for(let F in t)t[F].seg.sort((te,Ce)=>te.t-Ce.t);l.forEach((F,te)=>F.i=te),l.sort((F,te)=>F.t-te.t||F.i-te.i);{let F=i.L.flatMap(Ce=>[Ce.a,...Ce.w]),te=[];for(let Ce=0;Ce<l.length;Ce++){let Fe=l[Ce],at=Ce+1<l.length?l[Ce+1].t:i.total,pt=at-Fe.t;if(pt<=4.35||Fe.t<1||Fe.t>i.total-8)continue;let Nt=Math.ceil(pt/3.7);for(let _t=1;_t<Nt;_t++){let Jt=Fe.t+pt*_t/Nt,Kt=F.filter(Xt=>Math.abs(Xt-Jt)<.55&&Xt-Fe.t>(Fe.f||0)+.9&&at-Xt>1.2).sort((Xt,T)=>Math.abs(Xt-Jt)-Math.abs(T-Jt))[0];if(Kt&&(Jt=Kt-.08),Jt-Fe.t<(Fe.f||0)+.8)continue;let Dt=Jt-Fe.t,vn=_t%2?.76:1.03,Vt=_t%2?1:-1,nn=Fe.el>40;te.push({...Fe,t:Jt,f:0,x:Fe.x+(Fe.vx||0)*Dt,y:Fe.y+(Fe.vy||0)*Dt,z:Fe.z+(Fe.vz||0)*Dt,d:(Fe.d+(Fe.vd||0)*Dt)*vn,el:Fe.el+(nn?-6*Vt:2.5*(_t%2)),az:Fe.az+(Fe.vaz||0)*Dt+(nn?5:9)*Vt*(Ce%2?1:-1),vaz:(Fe.vaz||0)-(Ce%2?1:-1)*Vt*1.3,vd:(Fe.vd||0)-Fe.d*.008})}}for(let Ce of te)l.push(Ce);l.sort((Ce,Fe)=>Ce.t-Fe.t)}return u.sort((F,te)=>F[0]-te[0]),g.sort((F,te)=>F[0]-te[0]),v.sort((F,te)=>F[0]-te[0]),m}var s_="CA AU NP GL MN KZ NL RU BD JP EG PH ID VA US NG CD KR BR PK CN IN IS".split(" ");async function qu(i,e,t){let{geo:n,tl:r,im:s,fl:a}=t,o=new Qo({antialias:!0,preserveDrawingBuffer:!0});o.setSize(i,e,!1),o.shadowMap.enabled=!0,o.shadowMap.type=oo,o.toneMapping=Pr,o.toneMappingExposure=1.02;let l=new Ki,c=new fn(34,i/e,.5,2500);l.fog=new rr("#bfe3ff",200,700);let u=(I,q=8)=>{let Y=new en(I);return Y.colorSpace=Ot,Y.anisotropy=q,Y.needsUpdate=!0,Y},h={m0:u(s.m0),m1:u(s.m1),noche:u(s.noche),globo:u(s.globo),mar:u(s.mar,2)};h.noche.colorSpace=h.mar.colorSpace=Yn;let d=ku(l,o,h),f=Gu(l),_=Hu(l),y={};for(let I in a)y[I]=u(a[I],4);let g={BD:4.4,NP:4.4,NL:4.2,IS:4.2,VA:1.5,KR:4.6,NG:11,PH:11,JP:7},p={};for(let I of s_){let q=Math.sqrt(n[I].a);p[I]=new Wr(I,n[I],y[I],l,{piezas:I=="PH"||I=="ID",k:g[I]?Math.max(1,g[I]/q):1,cara:{JP:1.6,PH:1.7,ID:1.25,PK:1.2,NP:1.15,VA:1}[I],pata:I=="ID"?0:void 0})}let v={};for(let I in n)v[I]=new Wr(I,n[I],y[I],l,{poco:1});let b=Object.keys(n).filter(I=>!["GL","XK","TW","EH"].includes(I)).sort((I,q)=>n[I].w-n[q].w),S=["euforia","ilusion","atento","dientes","susto"].map((I,q)=>{let Y=document.createElement("canvas");Y.width=Y.height=256;let Z=Y.getContext("2d");Z.scale(.25,.25);let V=new Mn(Y);return V.colorSpace=Ot,{e:I,x:Z,t:V,i:q}});Object.values(v).forEach((I,q)=>{I.fm.map=S[q%4].t,I.fm.needsUpdate=!0,I.ci=q%4,I.fs=Math.max(I.g.f[2]*2.6,I.S*.75)});let C=0,M={crowd:b,capas:[],tB:0},m=r.ENV,E=I=>Math.round(I*60);M.habla=(I,q)=>{let Y=I.toLowerCase(),Z=m[Y];if(!Z)return 0;let V=E(q);return((Z[V]||0)*2+(Z[V-1]||0)+(Z[V+1]||0))/4},M.suelo=(I,q)=>Math.hypot(I,q)<Ln+1.5?f.yp(I,q):ut,M.serie=(I,q)=>{for(let Y=1;Y<I.length;Y++)if(q<=I[Y][0])return $e(I[Y-1][1],I[Y][1],wt(q,I[Y-1][0],I[Y][0]));return I[I.length-1][1]};let w=(I,q,Y,Z=null)=>{M.capas.push({t0:I,t1:q,f:Y,o:Z}),Z&&(Z.visible=!1,l.add(Z))};M.ola=(I,q)=>{for(let Y in v){let Z=v[Y];Y=="GL";let V=Math.hypot(Z.X,Z.Z)/150;Z.add(I+V,fe=>{if(fe>q)return{v:0};let P=fe-I-V,de=Un(P/.5);return{p:[Z.X,.1+7*Math.sin(Math.PI*lt(P/.6))+.5*Math.sin(fe*3+Z.X*.1),Z.Z],f:1,m:1,k:Math.max(.02,de)/Z.k,cara:1}})}};let R=(I,q,Y=.16)=>{let Z=new gi(new tn(Y,8,6),new Mt({color:"#fff",roughness:.5,emissive:"#ffffff",emissiveIntensity:.12}),I);Z.frustumCulled=!1;let V=Fn(9);for(let fe=0;fe<I;fe++)Z.setColorAt(fe,new it(q[Math.floor(V()*q.length)]));return Z},D=new Tt,k=new ln,N=()=>{let I=new bt,q=new Mt({color:"#ffc53a",metalness:.7,roughness:.25}),Y=new et(new Ht(1.7,2,2.6,32),q);Y.position.y=1.3;let Z=new et(new Ht(.6,.8,.7,20),q);Z.position.y=2.9;let V=new et(new tn(.85,20,14),q);V.position.y=3.6;let fe=document.createElement("canvas");fe.width=512,fe.height=256;let P=fe.getContext("2d");P.font="190px Li",P.textAlign="center",P.textBaseline="middle",P.fillStyle="#3a2200",P.fillText("1 KG",256,138);let de=u(fe),ve=new et(new Ht(1.86,1.9,1.3,32,1,!0,-.62,1.24),new gn({map:de,transparent:!0}));return ve.position.y=1.35,I.add(Y,Z,V,ve),I.traverse(ye=>{ye.isMesh&&(ye.castShadow=!0)}),ve.castShadow=!1,I};M.lluvia=(I,q)=>{let Z=R(2600,["#ffd84a","#ff7d5a","#6fd0ff","#8be08b","#fff","#d59bff"]),V=Fn(4),fe=[...Array(2600)].map(()=>[V()*6.283,Math.sqrt(V()),V(),V()]),P=N(),de=new bt;de.add(Z,P),w(I-.2,H(q)+2.2,ve=>{let ye=q+.15,ge=ft(wt(ve,q-.35,ye));for(let Ne=0;Ne<2600;Ne++){let[A,x,G,ue]=fe[Ne],oe=I+ue*(q-I-.9),_e=ve-oe,Te=M.suelo(0,0),se=Math.max(.16+G*1.3*(1-x)*2,34-30*_e*_e-6*_e),ie=Math.cos(A)*x*6.2,le=Math.sin(A)*x*6.2,Be=_e>0&&ve<ye;D.compose(Ct($e(ie,ie*.24,ge),Te+$e(se,1.4+G*2-1,ge),$e(le,le*.24,ge)),k,Ct(1,1,1).multiplyScalar(Be?1:1e-4)),Z.setMatrixAt(Ne,D)}Z.instanceMatrix.needsUpdate=!0;let We=ve-ye;P.visible=We>-.05,P.position.set(0,M.suelo(0,0)+(We<.2?3*(1-lt(We/.2))*lt(We*9):0),0);let Me=1+.3*Math.exp(-Math.max(0,We)*7)*Math.cos(We*18);P.scale.set(1/Me**.5,Me,1/Me**.5).multiplyScalar(1.35*Math.max(.01,Un(lt(We/.25))))},de)};let H=I=>I;M.uno=(I,q)=>{let Y=new et(new tn(.16,20,14),new Mt({color:"#ffd84a",emissive:"#ff9a10",emissiveIntensity:.6})),Z=new bt;Z.add(Y);let V=new et(new Li(1.35,.14,12,40),new Mt({color:"#22203a"})),fe=new et(new Ht(.13,.16,1.5,12),new Mt({color:"#e8323c"})),P=new et(new $i(1.3,40),new gn({color:"#cfeeff",transparent:!0,opacity:.22})),de=new et(new tn(.62,24,18),Y.material);fe.position.set(1.42,-1.42,0),fe.rotation.z=.78,Z.add(V,fe,P,de);let ve=document.createElement("canvas");ve.width=ve.height=512;let ye=ve.getContext("2d");ye.scale(.5,.5);let ge=u(ve),We=new et(new jt(1.5,1.5),new gn({map:ge,transparent:!0,depthWrite:!1}));Z.add(We),w(I,q,Me=>{let Ne=M.suelo(0,0),A=Me-I;Y.position.set(0,Ne+.16+Math.abs(Math.sin(A*5))*.5,0);let x=Un(lt((A-.35)/.4)),G=0,ue=Ne+2.9;for(let oe of[V,fe,P,de,We])oe.scale.setScalar(Math.max(.01,x)*1.25);V.position.set(G,ue,1.4),P.position.set(G,ue,1.4),fe.position.set(G+1.95,ue-1.95,1.4),de.position.set(G,ue-.1+Math.abs(Math.sin(A*5))*.35,1),We.position.set(G,ue-.02+Math.abs(Math.sin(A*5))*.35,1.72),Gi(ye,"susto",{t:Me,u:A,h:0,mx:.3*Math.sin(Me*3),my:0,sd:1,hal:0}),ge.needsUpdate=!0},Z)};let L=new et(new tn(1,64,40),new Mt({map:h.globo,roughness:.55}));L.castShadow=!0;let K=document.createElement("canvas");K.width=K.height=1024;let O=K.getContext("2d"),X=u(K),J=new et(new jt(1.7,1.7),new gn({map:X,transparent:!0,depthWrite:!1}));J.position.z=1.04,J.renderOrder=3,M.globo=I=>{let q=new bt,Y=L.clone(),Z=J.clone();q.add(Y,Z),w(I.t0,I.t1,V=>{let fe=wt(V,I.t0,I.t1),P=I.crece?I.y[0]:fe<.5?$e(I.y[0],I.y[1],zi(fe*2)):$e(I.y[1],I.y[2],ft(fe*2-1)),de=I.k*(I.crece?$e(.55,1,ft(wt(V,...I.crece))):1);q.position.set(0,P+Math.sin(V*1.6)*.8,0),q.scale.setScalar(de*(1+.012*Math.sin(V*3))),Y.rotation.y=V*.35,Y.rotation.z=.15,Gi(O,I.crece?V>I.crece[1]?"orgullo":"ilusion":"feliz",{t:V,u:V-I.t0,h:0,mx:.4*Math.sin(V),my:-.5,sd:3,hal:1}),X.needsUpdate=!0},q)};let pe=(I,q,Y=.28)=>{let Z=[],V=p[I]||v[I],fe=n[I];Vs(fe,fe.p,.1,0).attributes;let de=new bt;return fe.p.slice(0,8).forEach(ve=>{let ye=[];for(let x=0;x<ve.length;x+=2)ye.push([ve[x],ve[x+1]]);let ge=Vs(fe,[ve],.1,0),We=ge.attributes.position,Me=ge.morphAttributes.position[0],Ne=new Map;for(let x=0;x<We.count;x++)Ne.set(We.getX(x).toFixed(3)+"_"+We.getY(x).toFixed(3),[We.getX(x)+Me.getX(x),We.getY(x)+Me.getY(x)]);let A=ye.map(x=>Ne.get(x[0].toFixed(3)+"_"+x[1].toFixed(3))).filter(Boolean).map(x=>Ct(x[0],.35,-x[1])).filter((x,G,ue)=>!G||x.distanceTo(ue[G-1])>.012);if(A.length>1&&A[0].distanceTo(A[A.length-1])<.012&&A.pop(),A.length>4){let x=new Pi(A,!0,"catmullrom",.1);de.add(new et(new Qi(x,Math.max(400,Math.min(1200,A.length*2)),Y,5,!0),new gn({color:q,fog:!1})))}}),de.position.set(V.X,0,V.Z),de};M.contorno=(I,q,Y)=>{let Z=pe(I,"#ffd84a",I=="EG"?.11:.32);w(q,Y,V=>{Z.children.forEach(fe=>fe.geometry.setDrawRange(0,Math.floor(fe.geometry.index.count/3*ft(wt(V,q,q+1.1)))*3))},Z)},M.suelto=(I,q,Y)=>{let Z=p[I];Z.add(q,V=>V>Y?{v:0}:{p:[Z.X,.7,Z.Z],f:1,m:1,k:1/Z.k,cara:0})},M.ciudad=(I,q)=>{let Y=new bt,Z=Fn(3),V=["#ffd9a0","#ff9d7a","#9fd4ff","#fff"].map(fe=>new Mt({color:fe}));for(let fe=0;fe<16;fe++){let P=1+Z()*2.6,de=new et(new un(.7,P,.7,2,.1),V[fe%4]);de.position.set((Z()-.5)*4.4,P/2,(Z()-.5)*2),de.castShadow=!0,de.userData.d=Z()*.5,Y.add(de)}w(I,q,fe=>{Y.position.set(9,M.suelo(9,6)+.1,6),Y.children.forEach(P=>{let de=Math.max(.01,Un((fe-I-P.userData.d)/.35));P.scale.set(de,de,de)})},Y)};let he=(()=>{let I=null;return(q,Y)=>{if(!I){let V=Vs(n.RU,[n.RU.p[0]],.1,0),fe=V.attributes.position,P=V.morphAttributes.position[0],de=new Map;for(let ye=0;ye<fe.count;ye++)de.set(fe.getX(ye).toFixed(3)+"_"+fe.getY(ye).toFixed(3),[fe.getX(ye)+P.getX(ye),fe.getY(ye)+P.getY(ye)]);I=[];let ve=n.RU.p[0];for(let ye=0;ye<ve.length;ye+=2){let ge=de.get(ve[ye].toFixed(3)+"_"+ve[ye+1].toFixed(3));ge&&I.push(ge)}}let Z=!1;for(let V=0,fe=I.length-1;V<I.length;fe=V++){let[P,de]=I[V],[ve,ye]=I[fe];de>Y!=ye>Y&&q<(ve-P)*(Y-de)/(ye-de)+P&&(Z=!Z)}return Z}})();M.relleno=(I,q,Y)=>{let Z=n.BD,V=[],fe=3.31;for(let We=0;We<12&&V.length<115;We++){V.length=0;for(let Me=42;Me<76;){let Ne=Math.cos(Me*Math.PI/180),A=fe/Ne,x=Zn(Me)-Zn(n.RU.la);for(let G=-85+V.length%2*A/2;G<100;G+=A)he(G,x)&&V.push([G,x,1/Ne]);Me+=fe*.98}fe*=.965}let P=Fn(8),de=V.map(We=>[P(),We]).sort((We,Me)=>We[0]-Me[0]).map(We=>We[1]).slice(0,115),ve=Vs(Z,[Z.p[0]],.25,.05);ve.morphAttributes={};let ye=new gi(ve,[p.BD.mF,p.BD.mL],de.length);ye.frustumCulled=!1,ye.castShadow=!0;let ge=new ln().setFromEuler(new Rn(-Math.PI/2,0,0));w(I-.1,Y,We=>{de.forEach((Me,Ne)=>{let A=We-I-(q-I)*Ne/de.length,x=A<0?1e-4:Un(A/.3)*.92;D.compose(Ct(p.RU.X+Me[0],1.1+4*Math.max(0,1-A/.25),p.RU.Z-Me[1]),ge,Ct(x*Me[2],x*Me[2],x)),ye.setMatrixAt(Ne,D)}),ye.instanceMatrix.needsUpdate=!0},ye),M.nBD=de.length},M.lleno=(I,q)=>{let Y=Fn(12),Z=[];for(;Z.length<5200;){let fe=-82+Y()*180,P=Zn(41+Y()*36)-Zn(n.RU.la);he(fe,P)&&Y()<Math.cos(60*Math.PI/180)*2&&Z.push([fe,P,Y()])}let V=R(Z.length,["#ffd84a","#ffb52e","#ff8a3a","#fff3c0"],.62);w(I,q+3,fe=>{let P=wt(fe,I,q-.4);Z.forEach((de,ve)=>{let ye=lt((P*1.05-ve/Z.length)*30);D.compose(Ct(p.RU.X+de[0],1.4+.5*Math.abs(Math.sin(fe*5+de[2]*9)),p.RU.Z-de[1]),k,Ct(1,1,1).multiplyScalar(Math.max(1e-4,ye))),V.setMatrixAt(ve,D)}),V.instanceMatrix.needsUpdate=!0},V),M.finLleno=q},M.densidad=(I,q,Y,Z)=>{let V=new bt,fe=new Mt({color:"#7ccf5a",roughness:.9}),P=new Mt({color:"#8a5a34",roughness:.9});for(let ue of[-1,1]){let oe=new et(new un(24,1,24,3,.4),fe),_e=new et(new un(24,4,24,3,.6),P);oe.position.set(ue*14,3,400),_e.position.set(ue*14,.7,400),oe.receiveShadow=_e.castShadow=oe.castShadow=!0,V.add(oe,_e)}let de=Fn(2);for(let ue=0;ue<26;ue++){let oe=-25+de()*22,_e=389+de()*22,Te=new et(new As(.9,2.6,8),new Mt({color:"#2f8f4e"}));Te.position.set(oe,4.8,_e),Te.castShadow=!0,V.add(Te)}let ve=(ue,oe,_e)=>{let Te=new gi(new tn(_e,10,8),new Mt({map:y[oe],roughness:.5}),ue);return Te.frustumCulled=!1,Te.castShadow=!0,V.add(Te),Te},ye=9,ge=1366,We=ve(ye,"RU",.42),Me=ve(ge,"BD",.31),Ne=[...Array(ye)].map((ue,oe)=>[-14+(oe%3-1)*7.4+(de()-.5)*3,400+(Math.floor(oe/3)-1)*7.4+(de()-.5)*3]),A=Math.ceil(Math.sqrt(ge)),x=[...Array(ge)].map((ue,oe)=>[14+(oe%A/(A-1)-.5)*22.6,400+(Math.floor(oe/A)/(A-1)-.5)*22.6,de()]),G=new ln().setFromEuler(new Rn(0,-1.57,0));w(I,q,ue=>{Ne.forEach((_e,Te)=>{let se=Math.max(1e-4,Un((ue-Y+.5-Te*.05)/.3));D.compose(Ct(_e[0]+Math.sin(ue*1.3+Te*2)*1.1,3.92+Math.abs(Math.sin(ue*6+Te))*.35,_e[1]+Math.cos(ue+Te)*.9),G,Ct(se,se,se)),We.setMatrixAt(Te,D)}),We.instanceMatrix.needsUpdate=!0;let oe=wt(ue,Z-1,Z+.9);x.forEach((_e,Te)=>{let se=Math.max(1e-4,lt((oe*1.03-_e[2])*18));D.compose(Ct(_e[0],3.81+Math.abs(Math.sin(ue*7+_e[2]*30))*.25,_e[1]),G,Ct(se,se,se)),Me.setMatrixAt(Te,D)}),Me.instanceMatrix.needsUpdate=!0},V)},M.gente=(I,q,Y)=>{let V=Fn(21),fe=[];for(let de=0;de<142;de++){let ve=1;for(;I[ve]&&I[ve][1]<=de;)ve++;let ye=I[ve-1]||I[0],ge=I[ve]||I[I.length-1];fe[de]=de==0?Y+.4:$e(ye[0],ge[0],(de+1-ye[1])/Math.max(1,ge[1]-ye[1]))-.02}M.tt=fe;let P=de=>{let ve=0;for(;ve<142&&fe[ve]<=de;)ve++;return ve};M.cuenta=P;for(let de=0;de<142;de++){let ve=b[de],ye=ve=="VA"?p.VA:v[ve],ge=de==0?1:$e(1.7,3.3,Math.pow(de/142,.7))*(.9+.2*V()),We=de==0?1:ge/ye.S*Math.min(1,1.15*ye.S/Math.max(ye.g.b[2]-ye.g.b[0],(ye.g.b[3]-ye.g.b[1])*.85)),Me=Ln*.9*Math.sqrt((de+.35)/142),Ne=de*2.39996,A=de==0?0:Math.cos(Ne)*Me,x=de==0?1.5:Math.sin(Ne)*Me,G=V()<.5?-1:1,ue=(V()-.5)*70,oe=(V()-.2)*50,_e=26+V()*26,Te=(V()-.5)*16,se=V()*6;de==0&&ye.expr(0,"feliz",q-3,"dientes"),ye.add(fe[de]-.42,ie=>{let le=(ie-fe[de]+.42)/.42,Be=6.5*(1-Me/Ln)*ft((P(ie)-18)/90),U=M.suelo(A,x)+Be;if(ie>=q){let Se=ie-q;return Se>2.4?{v:0}:{p:[A+ue*Se,U+_e*Se-22*Se*Se,x+oe*Se],k:de?We/ye.k*ye.k/ye.k:1,rz:Te*Se}}if(le<1){let Se=A+G*(20+V.length);return{p:[$e(Se,A,le),U+9*4*le*(1-le)+(1-le)*3,$e(x,x,le)],k:de?We/ye.k:1,rz:G*(1-le)*2}}let ne=ie-fe[de],Ee=Math.max(0,Math.sin(ie*(3+se*.35)+se));return{p:[A,U+Ee*.35*(ge/3),x],k:de?We/ye.k:1,sq:.2*Math.exp(-ne*7)*Math.cos(ne*18)+.03*Math.sin(ie*5+se),rz:.1*Math.sin(ie*2.4+se)}})}};let Ie=()=>{let I=new bt,q=new Mt({color:"#f0a95a",roughness:.8}),Y=new Mt({color:"#fff3e2",roughness:.8}),Z=new Mt({color:"#1c1626",roughness:.25}),V=new Mt({color:"#ff9aa8",roughness:.6}),fe=new tn(1,20,14),P=(de,ve,ye,ge,We,Me,Ne)=>{let A=new et(fe,de);A.position.set(ve,ye,ge),A.scale.set(We,Me,Ne),A.castShadow=!0,I.add(A)};P(q,0,1,0,1.05,1.05,.95),P(Y,0,.75,.35,.8,.75,.68);for(let de of[-1,1])P(q,de*.62,1.95,-.1,.3,.32,.16),P(V,de*.62,1.95,.02,.19,.21,.1),P(Y,de*.42,1.02,.72,.32,.27,.26),P(Z,de*.36,1.38,.8,.13,.16,.1),P(V,de*.35,.62,.95,.14,.12,.12),P(V,de*.42,.08,.7,.22,.12,.3);return P(V,0,1.2,1,.1,.08,.08),I};M.hamsters=(I,q)=>{let Y=new bt,Z=9,V=[...Array(Z)].map(()=>{let de=Ie();return Y.add(de),de}),fe=50,P=21;w(I-.3,q,de=>{V.forEach((ve,ye)=>{let ge=I+ye*.36,We=(de-ge)/.4,Me=ye==0?0:(ye-1)/8*6.283+.4,Ne=ye==0?0:9.5,A=Math.cos(Me)*Ne,x=Math.sin(Me)*Ne*.8+(ye==0?2:0),G=fe+Math.sin(de*1.6)*.8+Math.sqrt(Math.max(0,P*P-A*A-x*x))-.4;ve.visible=We>0,ve.position.set(A,G+(We<1?22*(1-We)**2:Math.abs(Math.sin(de*6+ye))*.7),x);let ue=We>1?.25*Math.exp(-(de-ge-.4)*8)*Math.cos((de-ge-.4)*20):-.1;ve.scale.set(2.3*(1+ue*.5),2.3*(1-ue),2.3*(1+ue*.5)),ve.rotation.y=.5*Math.sin(de*2+ye)-A*.03})},Y);for(let de=0;de<Z;de++)M.P0.push({t0:I+de*.36+.36,t1:I+de*.36+.74,s:"DAY "+(de+1),x:.82,y:.3,k:96,c:"#fff"})},M.P0=[];let Le=[[1950,544,346],[1960,654,436],[1970,822,546],[1980,983,687],[1990,1154,865],[2e3,1270,1058],[2010,1352,1244],[2020,1426,1403],[2023,1423,1438],[2026,1413,1477]];M.hist=I=>{for(let q=1;q<Le.length;q++)if(I<=Le[q][0]){let Y=wt(I,Le[q-1][0],Le[q][0]);return[$e(Le[q-1][1],Le[q][1],Y),$e(Le[q-1][2],Le[q][2],Y)]}return Le[Le.length-1].slice(1)},M.balancin=(I,q,Y,Z,V,fe)=>{let P=new bt,de=new et(new un(66,1.4,8,3,.5),new Mt({color:"#ffc83d",roughness:.45})),ve=new et(new As(5,8.5,4),new Mt({color:"#e8323c",roughness:.4})),ye=new et(new Ht(15,18,2,40),new Mt({color:"#f2d7a0",roughness:.9}));ve.rotation.y=Math.PI/4,ve.position.set(0,5,400),ye.position.set(0,0,400),de.castShadow=ve.castShadow=ye.receiveShadow=!0,P.add(de,ve,ye),M.bal={t0:I,t1:q,r0:Y,r1:Z,d0:V,d1:fe};let ge=A=>$e(1950,2026,wt(A,Y,Z)),We=A=>{let[x,G]=M.hist(ge(A));return[$e(x,633,ft(wt(A,V,fe))),G]},Me=A=>{let[x,G]=We(A);return lt((x-G)/420,-1,1)*.13+.012*Math.sin(A*3)};M.bal.val=We,M.bal.an=ge;let Ne=(A,x,G)=>p[A].add(I,ue=>{let[...oe]=We(ue),_e=Me(ue),Te=.8*Math.sqrt(oe[G]/1413),se=x*21;return{p:[se*Math.cos(_e)-x*0,9.9+se*Math.sin(_e)+.7,400],k:Te,rz:_e,sq:.015*Math.sin(ue*5+x),pie:null}});Ne("CN",-1,0),Ne("IN",1,1),p.CN.add(q,()=>({v:0})),p.IN.add(q,()=>({v:0})),w(I,q,A=>{de.position.set(0,9.9,400),de.rotation.z=Me(A)},P)},M.rompe=()=>{let I=M.tB,q=Z=>Z<.12?Z*.9:Z<1.1?.108+(Z-.12)*.34:.441+(Z-1.1)*1.15;M.lento=q,p.IN.add(I,Z=>{let V=q(Z-I),fe=24+10*V-32*V*V,P=-9+.6*Math.sin(Z*1.8);return{p:[-V*13>-24?-V*13:-24,Math.max(fe,P),-10*lt(V)],rz:fe>P?.5*V:.1*Math.sin(Z*1.2),sin:0}}),p.IN.expr(I+2.6,"verguenza"),p.IS.add(I,Z=>{let V=q(Z-I),fe=24+26*V-30*V*V,P=1.6+.4*Math.sin(Z*2);return{p:[$e(9.5,8,lt(V)),Math.max(fe,P),$e(8,11,lt(V))],rz:fe>P?V*7.6:.06*Math.sin(Z*1.7)}}),p.US.add(I+2.4,Z=>({p:[50,ut,-3]}));let Y=q(1.9);M.parRot=[{t:I,k:"chispa",x:0,y:14,z:6,r:8,n:160,f:1.7,d:1.8},{t:I,k:"polvo",x:0,y:14,z:6,r:8,n:110,f:2.2,d:1.5},{t:I+1.7,k:"agua",x:-10,y:0,z:8,r:16,n:240,f:2.3,d:2.4},{t:I+2.1,k:"agua",x:14,y:0,z:6,r:12,n:160,f:1.8,d:2.2}]};let $=new et(new un(9,.8,6,3,.3),new Mt({color:"#c98a4b",roughness:.8}));$.castShadow=!0,$.visible=!1,l.add($);let xe=new bt;{let I=new et(new un(15,11,9,4,2),f.rojo);I.castShadow=!0,xe.add(I);let q=f.F.clone();q.position.set(0,.4,4.7),q.scale.setScalar(.95),xe.add(q),xe.visible=!1,l.add(xe)}M.tB=r.L.find(I=>I.id=="j3").b+2.55,p.VA.L.forEach(([I,q])=>{I.visible=q.visible=!1});let me=Vu(r,n,p,M);me.rot.push(...M.P0),me.parts.push(...M.parRot||[]),me.sfx.push(...M.P0.map(I=>({t:I.t0,n:"pop",g:.6}))),me.sfx.sort((I,q)=>I.t-q.t);let ke=(I,q)=>{let Y=I[0],Z=0;for(let V=0;V<I.length&&I[V][0]<=q;V++)Y=I[V],Z=V;return[Y,Z]},W=I=>{let q=0,Y=0,Z={};for(let V of me.cargas)if(!(V.t>I)){if(V.fin){Z[V.c]=[0,V.t,Z[V.c]?Z[V.c][0]*1:0];continue}Z[V.c]=[V.k,V.t,0,V.d]}for(let V in Z){let[fe,P,de,ve]=Z[V],ye=I-P;ve?q+=fe*ft(ye/ve)*1:de?q+=de*Math.exp(-ye*7)*Math.cos(ye*6):q+=fe*(1-Math.exp(-ye*5.5)*Math.cos(ye*12))}return Math.max(0,q)},Ze=I=>{let q=0,Y={};for(let Z of me.cargas)Z.t>I||(Z.fin?delete Y[Z.c]:Y[Z.c]=Z);for(let Z in Y){let V=Y[Z];q+=V.d?V.k*ft((I-V.t)/V.d):V.k*zi((I-V.t)/.8)}return q},re=I=>{let q=(fe,P)=>({x:fe.x+(fe.vx||0)*P,y:fe.y+(fe.vy||0)*P,z:fe.z+(fe.vz||0)*P,d:Math.max(4,fe.d+(fe.vd||0)*P),el:fe.el+(fe.vel||0)*P,az:fe.az+(fe.vaz||0)*P}),Y=me.cam,Z=0;for(;Z+1<Y.length&&Y[Z+1].t<=I+1e-6;)Z++;let V=(fe,P)=>{let de=Y[fe],ve=q(de,P-de.t);if(!(de.f>0)||P>=de.t+de.f||fe==0)return ve;let ye=V(fe-1,P),ge=ft((P-de.t)/de.f),We=Math.hypot(ye.x-ve.x,ye.z-ve.z),Me={};for(let Ne in ve)Me[Ne]=$e(ye[Ne],ve[Ne],ge);return Me.d=Math.exp($e(Math.log(ye.d),Math.log(ve.d),ge))+(We>60?We*.35*Math.sin(Math.PI*ge):0),Me};return V(Z,I)},Q=(I,q)=>{let[Y,Z]=ke(I,q),V=I[Z+1];return V?$e(Y[1],V[1],ft(wt(q,Y[0],V[0]))):Y[1]},Pe=r.N,we=document.createElement("canvas");we.width=i,we.height=e;let ae=we.getContext("2d"),Re=(await Promise.resolve().then(()=>(Xu(),Wu))).hud(ae,i,e,{P:me,O:M,G:n,act:p,fl:a,real:Ze,peso:W,TL:r,camara:re});function Ve(I){d.U.t.value=I;let q=I>=M.tB,Y=W(I);for(let le of me.ov)le[0]=="ag"&&I>le[1]&&I<le[2]&&(Y=le[3]*ft((I-le[1])/.7)*(1-ft((I-le[2]+.35)/.35))+8*Math.sin(I*30)*wt(I,le[1]+.7,le[1]+.8));let Z=lt(Y/1477,0,1.03),V=0,fe=0;for(let[le,Be]of me.golpes){let U=I-le;if(U<0)break;U<1.4&&(V+=Be*Math.exp(-U*7)*Math.cos(U*16)*.5,fe+=Be*Math.exp(-U*6))}V=lt(V,-1.2,1.2);let[P,de]=ke(me.sbE,I),[ve]=ke(me.sbL,I),ye=I<H(me.A("h8"))?0:I<me.A("i3")?.32*wt(I,me.A("h10"),me.B("h10")+.4):$e(.32,1,wt(I,me.A("i4"),me.B("i5"))),ge=me.ov.some(le=>le[0]=="sir"&&I>le[1]&&I<le[2]),We=I>me.A("i5")&&I<M.tB;if(f.pon(I,{s:Z,w:Y,gol:V,j:(Z>.75?(Z-.75)*2.4:0)*(We&&I>me.B("i5")+.8?.35:1),ex:P[1],exu:I-P[0],h:M.habla("SC",I),mx:ve[1],my:ve[2],gri:ye,sir:ge}),f.G.visible=!q,f.Z.visible=q,xe.visible=q,$.visible=q,q){let le=M.lento(I-M.tB);for(let ne of f.tz){let Ee=ne.p.y+ne.v.y*le-32*le*le,Se=ne.p.x*0-.9+.3*Math.sin(I*1.6+ne.v.x),Ue=Ee<Se,ze=Ue?(ne.v.y+Math.sqrt(ne.v.y**2+128*(ne.p.y+.9)))/64:le;ne.o.position.set(ne.p.x+ne.v.x*Math.min(le,ze),Math.max(Ee,Se),ne.p.z+ne.v.z*Math.min(le,ze));let Qe=ne.o.position.x,be=ne.o.position.z;ne.o.visible=!(Ue&&Math.abs(Qe+15)<9&&be>7&&be<34)&&!(Ue&&Math.abs(Qe-8)<6&&be>12&&be<30),ne.o.rotation.set(ne.w.x*Math.min(le,ze)*1.6,ne.w.y*Math.min(le,ze),ne.w.z*Math.min(le,ze)*1.6)}let Be=12+22*le-32*le*le,U=1.4+.5*Math.sin(I*1.5);xe.position.set($e(0,-15,lt(le*.9)),Math.max(Be,U),$e(3,9,lt(le))),xe.rotation.z=Be>U?-le*5.6:.14*Math.sin(I*1.1)+.12,$.position.set(8,.9+.4*Math.sin(I*2),11),$.rotation.z=.05*Math.sin(I*1.7)}for(let le of S)le.x.clearRect(0,0,1024,1024),Gi(le.x,le.e,{t:I+le.i,u:9,h:0,mx:.35*Math.sin(I*.9+le.i),my:.1,sd:le.i,hal:1}),le.t.needsUpdate=!0;for(let le in p)p[le].pon(I,M.habla(le,I));for(let le in v)v[le].seg.length&&v[le].pon(I,0);for(let le of M.capas){let Be=I>=le.t0&&I<le.t1;le.o&&(le.o.visible=Be),Be&&le.f(I)}_.pon(I,me.parts);let Me=window.MD??Q(me.mood,I);d.U.cie.value=Me;let Ne=0;for(let[le,Be]of me.noche)Ne=Math.max(Ne,ft((I-le)/.5)*ft((Be-I)/.25));d.U.uN.value=Ne,d.sol.intensity=2.9*(1-Ne*.85)*(Me<1?$e(1,.75,Me):$e(.75,.42,Me-1)),d.sol.color.set("#fff1da").lerp(new it("#ff9a5a"),Me<1?Me*.7:.7*(2-Me)).lerp(new it("#9fb4ff"),Me>1?(Me-1)*.8:0),d.he.intensity=1.25*(1-Ne*.75)*(Me<1?1:$e(1,.7,Me-1)),l.environmentIntensity=.42*(1-Ne*.8)*(Me<1?1:$e(1,.6,Me-1));let A=new it("#c4e6ff").lerp(new it("#f0a06a"),lt(Me)*.8).lerp(new it("#3a405c"),lt(Me-1)).lerp(new it("#050814"),Ne);l.fog.color.copy(A),d.fo.material.color.set("#1e5c96").lerp(new it("#071428"),Ne);let x=window.CAM||re(I),G=x.el*Math.PI/180,ue=x.az*Math.PI/180,oe=Math.min(fe,3.4)*x.d*.0055,_e=oe*Math.sin(I*71),Te=oe*Math.sin(I*59+1);c.position.set(x.x+Math.sin(ue)*Math.cos(G)*x.d+_e,Math.max(.8,x.y+Math.sin(G)*x.d+Te),x.z+Math.cos(ue)*Math.cos(G)*x.d),c.lookAt(x.x+_e,x.y+Te,x.z),c.rotateZ(oe*.0016*Math.sin(I*43)),l.fog.near=x.d*1.5+60,l.fog.far=x.d*1.6+560;let se=lt(x.d*.62,14,150);d.sol.position.set(x.x-se*.75,x.y+se*1.9+20,x.z+se*1.15),d.sol.target.position.set(x.x,x.y*.6,x.z);let ie=d.sol.shadow.camera;ie.left=-se,ie.right=se,ie.top=se,ie.bottom=-se,ie.near=1,ie.far=se*5+60,ie.updateProjectionMatrix(),d.cielo.position.copy(c.position)}return{P:me,O:M,N:Pe,TL:r,cam:c,cuadro(I){return Ve(I),o.render(l,c),ae.drawImage(o.domElement,0,0),window.SH||Re(I,c),we},info:()=>({N:Pe,tris:o.info.render.triangles,calls:o.info.render.calls,nBD:M.nBD})}}window.arranca=async(i,e,t)=>{let n=u=>new Promise((h,d)=>{let f=new Image;f.onload=()=>h(f),f.onerror=()=>d(new Error(u)),f.src=u}),r=async u=>(await fetch(u)).json(),s=new FontFace("Li","url(lilita.ttf)");await s.load(),document.fonts.add(s);let a=await r("geo.json"),o=await r("tl.json"),l={};await Promise.all(Object.keys(a).map(async u=>{l[u]=await n(`fl/${u.toLowerCase()}.jpg`)}));let c={};for(let u of["m0","m1","noche","globo","mar"])c[u]=await n(u+".jpg");return window.E=await qu(e,t,{geo:a,tl:o,im:c,fl:l}),{N:window.E.N}};window.foto=(i,e,t)=>window.E.cuadro(i).toDataURL("image/jpeg",t).slice(23);window.plano=()=>({sir:window.E.P.ov.filter(i=>i[0]=="sir"),cr:window.E.O.tt.filter((i,e)=>e%3==0),sfx:window.E.P.sfx,cam:window.E.P.cam.map(i=>[+i.t.toFixed(2),i.f||0,i.vx||0,i.vd||0,i.vaz||0,+i.d.toFixed(0)]),rot:window.E.P.rot,tB:window.E.O.tB});})();
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
