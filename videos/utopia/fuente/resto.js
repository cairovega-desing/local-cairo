// Segunda parte del video (desde el segundo 12,2): palabras de la voz y utilidades comunes
let PALB=[],SUBT=[];const TB=12.2,FIN=133.2;
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'');
// L(i) = segundo en que empieza la frase i. C('ovejas') = segundo en que se dice, buscando desde el comienzo de la escena; C('vale',2) = la segunda vez
let CT=0;const L=i=>PALB[SUBT[i][0]][1];
const C=(w,n=1)=>{let k=0;for(const[x,t]of PALB)if(t>=CT-.05&&norm(x)===norm(w)&&++k===n)return t;throw new Error('no está: '+w+' '+n+' desde '+CT)};
const ver=(e,t,q)=>{CT=e.a;e.f(t,q)};
async function cargarVoz(){const v=await(await fetch('nathan.json')).json();PALB=v.pal;SUBT=v.subs;const h=window.tiempo;window.tiempo=t=>t<TB?h(t):t}
// Gran Bretaña simplificada [lon,lat]
const GB=[[-5.7,50.1],[-5.1,50],[-4.2,50.35],[-3.6,50.2],[-3.4,50.6],[-2.5,50.6],[-1.9,50.6],[-1.1,50.75],[.3,50.75],[1,50.95],[1.4,51.2],[1.4,51.4],[.6,51.5],[.9,51.75],[1.3,51.9],[1.75,52.5],[1.7,52.75],[1.1,52.95],[.5,52.97],[.3,52.85],[.1,53],[.35,53.2],[0,53.6],[-.2,54],[-.1,54.1],[-.6,54.5],[-1.2,54.65],[-1.4,55],[-1.6,55.5],[-2,55.8],[-2.6,56.05],[-3.3,56],[-2.8,56.3],[-2.3,56.7],[-2.05,57.3],[-1.8,57.5],[-2.1,57.7],[-3.5,57.7],[-4.1,57.6],[-3.8,57.9],[-3.1,58.4],[-3.1,58.65],[-4.9,58.6],[-5.2,58.2],[-5.7,57.8],[-5.7,57.2],[-6.2,56.7],[-5.5,56.4],[-5.5,55.8],[-5.7,55.4],[-5.4,55.5],[-4.9,55.8],[-4.7,55.4],[-5.1,54.9],[-4.4,54.8],[-3.5,54.95],[-3.5,54.5],[-3.1,54.1],[-2.8,54.1],[-3,53.8],[-3.1,53.4],[-4.2,53.3],[-4.6,52.9],[-4.1,52.8],[-4.1,52.4],[-4.8,52.1],[-5.2,51.85],[-4.9,51.65],[-4.2,51.6],[-3.2,51.4],[-2.7,51.6],[-3.1,51.2],[-4.2,51.2],[-4.5,51],[-5,50.5]].map(([a,b])=>[(a+2.2)*62,-(b-54.2)*108]);
const elegir=(ES,t)=>{let i=0;while(i+1<ES.length&&t>=ES[i+1].a)i++;return i};
