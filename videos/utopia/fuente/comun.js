// Ayudantes compartidos por las dos versiones
const W=1080,H=1920,TAU=Math.PI*2;
const cv=document.getElementById('c'),ctx=cv.getContext('2d');cv.width=W;cv.height=H;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const lerp=(a,b,k)=>a+(b-a)*k;
const P=(t,a,b)=>clamp((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3), eo5=x=>1-Math.pow(1-x,5), ei=x=>x*x*x, eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c=1.9;return x<=0?0:x>=1?1:1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const rnd=s=>{let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const lin=(x0,y0,x1,y1,...st)=>{const g=ctx.createLinearGradient(x0,y0,x1,y1);st.forEach(([o,c])=>g.addColorStop(o,c));return g};
const rad=(x,y,r,...st)=>{const g=ctx.createRadialGradient(x,y,0,x,y,r);st.forEach(([o,c])=>g.addColorStop(o,c));return g};
const poly=(pts,close=true)=>{ctx.beginPath();pts.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));if(close)ctx.closePath()};
const at=(x,y,r,s,f,sy)=>{ctx.save();ctx.translate(x,y);ctx.rotate(r||0);ctx.scale(s==null?1:s,sy==null?(s==null?1:s):sy);f();ctx.restore()};
const al=(a,f)=>{ctx.save();ctx.globalAlpha*=clamp(a);f();ctx.restore()};
const mkc=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),c);return c};
const grano=[0,1,2,3].map(k=>mkc(540,960,(g)=>{const d=g.createImageData(540,960);let s=k*7919+1;for(let i=0;i<d.data.length;i+=4){s=(s*1103515245+12345)&0x7fffffff;const v=(s>>16)&255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0)}));
// Tiempos de cada palabra (segundos), medidos sobre la voz
const PAL={
 A:[['¿Te',.02],['imaginás',.15],['un',.75],['país',.85],['donde',1.1],['el',1.25],['oro',1.32],['se',1.57],['usa',1.7],['para',1.95],['hacer',2.05],['orinales?',2.2]],
 B:[['Tomás',3.05],['Moro,',3.42],['un',3.75],['abogado',3.83],['inglés,',4.22]],
 B2:[['lo',4.7],['imaginó',4.8],['hace',5.35],['quinientos',5.5],['años.',6.0]],
 C:[['Y',6.5],['le',6.62],['puso',6.8],['un',7.1],['nombre',7.25],['que',7.55],['todavía',7.68],['usás:',8.15]],
 D:[['Utopía.',8.8]]};
// Voz elegida con ?v=nombre (sin nada = voz guía sintética)
const interp=(A,x,i,o)=>{for(let k=1;k<A.length;k++)if(x<=A[k][i]||k===A.length-1){const a=A[k-1],b=A[k];return a[o]+(x-a[i])/(b[i]-a[i])*(b[o]-a[o])}};
window.tiempo=t=>t;
async function sincronizar(){const v=new URLSearchParams(location.search).get('v');if(!v)return;const c=(await (await fetch('sinc.json')).json())[v];window.tiempo=t=>interp(c.anclas,t,0,1);for(const g in c.pal)c.pal[g].forEach((t,i)=>PAL[g][i][1]=window.tiempo(t))}
async function fuentes(){await sincronizar();const f=[['Figtree','800','figtree-latin-800-normal'],['Figtree','900','figtree-latin-900-normal'],['DMSerif','400','dm-serif-display-latin-400-italic'],['Maquina','400','special-elite-latin-400-normal'],['Mano','700','caveat-latin-700-normal']];
 for(const[n,w,u]of f){const x=new FontFace(n,`url(fonts/${u}.woff2)`,{weight:w});await x.load();document.fonts.add(x)}}
const cargar=u=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=j;i.src=u});
