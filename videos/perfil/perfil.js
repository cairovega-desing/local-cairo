// Fotos de perfil de ElArchivo_HDP. Uso: node perfil.js   (reutiliza los dibujos de ../utopia/fuente)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const RAIZ=path.join(__dirname,'../utopia/fuente'),T={'.html':'text/html','.js':'text/javascript','.json':'application/json','.woff2':'font/woff2','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp'};
const LIENZO=`cv.width=cv.height=2160;ctx.setTransform(2,0,0,2,0,0);ctx.globalAlpha=1;ctx.imageSmoothingQuality='high';
 const letras=(s,x,y,sz,f,col,esp)=>{ctx.font=f.replace('#',sz);ctx.letterSpacing=esp+'px';ctx.fillStyle=col;ctx.textAlign='center';ctx.textBaseline='alphabetic';const m=ctx.measureText(s);ctx.fillText(s,x+esp/2,y+(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2);ctx.letterSpacing='0px'};`;
const VOX=LIENZO+`
 ctx.drawImage(I.rojo,0,300,1240,1240,0,0,1080,1080);
 // trama de puntos y rayos de recorte
 ctx.save();ctx.translate(560,470);for(let i=0;i<20;i++){ctx.rotate(TAU/20);ctx.fillStyle='rgba(60,6,4,.20)';poly([[0,0],[900,-70],[900,70]]);ctx.fill()}ctx.restore();
 for(let y=0;y<60;y++)for(let x=0;x<60;x++){const X=x*19+(y%2)*9.5,Y=y*19,d=Math.hypot(X-540,Y-540),r=Math.max(0,(d-300)/300)*6.2;if(r>.5){ctx.fillStyle='rgba(40,4,4,.42)';ctx.beginPath();ctx.arc(X,Y,Math.min(r,7),0,TAU);ctx.fill()}}
 // retrato
 const e=1.3,m=I.more;ctx.save();ctx.shadowColor='rgba(0,0,0,.55)';ctx.shadowBlur=50;ctx.shadowOffsetY=24;ctx.translate(612,430);ctx.rotate(-.02);ctx.drawImage(m,-585*e,-268*e,m.width*e,m.height*e);ctx.restore();
 // franja de censura
 ctx.save();ctx.translate(556,424);ctx.rotate(-.07);ctx.shadowColor='rgba(0,0,0,.5)';ctx.shadowBlur=24;ctx.shadowOffsetY=12;ctx.fillStyle='#fbf3df';poly(rasgado([[-372,-112],[372,-112],[376,112],[-376,112]],13,9,4));ctx.fill();ctx.shadowColor='transparent';ctx.fillStyle='#141110';poly(rasgado([[-356,-97],[356,-97],[358,97],[-358,97]],15,5,8));ctx.fill();
 letras('HDP',0,0,206,'900 #px Figtree','#fbf3df',34);
 for(let i=0;i<150;i++){ctx.fillStyle='rgba(20,17,16,.8)';ctx.fillRect((rnd(i)-.5)*620,(rnd(i+90)-.5)*160,1+rnd(i+5)*4,1+rnd(i+7)*3)}ctx.restore();
 // carpeta
 ctx.save();ctx.translate(540,800);ctx.rotate(.015);ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=40;ctx.shadowOffsetY=-6;
 const c=[[-620,0],[-300,0],[-262,-62],[60,-62],[98,0],[620,0],[620,420],[-620,420]];ctx.fillStyle='#fbf3df';poly(rasgado(c.map(([x,y])=>[x,y-9]),14,6,3));ctx.fill();ctx.shadowColor='transparent';ctx.save();poly(rasgado(c,14,4,6));ctx.clip();ctx.drawImage(I.amar,-640,-80,1280,722);ctx.restore();
 letras('EL ARCHIVO',0,92,118,'400 #px Maquina','#1b1512',4);ctx.restore();`;
const VEC=LIENZO+`
 // el retrato del video, con una boina blanda y caída en vez del birrete (que en chico parecía gorra de policía)
 const boina=()=>{const b=()=>{ctx.beginPath();ctx.moveTo(134,-96);ctx.bezierCurveTo(196,-120,214,-190,150,-232);ctx.bezierCurveTo(70,-300,-60,-290,-150,-236);ctx.bezierCurveTo(-240,-190,-318,-110,-292,-52);ctx.bezierCurveTo(-268,-8,-190,-34,-134,-70);ctx.quadraticCurveTo(0,-150,134,-96);ctx.closePath()};
  b();ctx.fillStyle=lin(-290,0,190,0,[0,'#4a3040'],[.45,'#2a1c28'],[1,'#0f0a10']);ctx.fill();ctx.strokeStyle='#ff8a3a';ctx.lineWidth=5;ctx.lineJoin='round';ctx.stroke();
  ctx.save();b();ctx.clip();ctx.lineCap='round';ctx.strokeStyle='rgba(255,150,80,.38)';ctx.lineWidth=5;[[-120,-92,-190,-150,-262,-70],[-80,-112,-130,-200,-226,-150],[-20,-128,-40,-210,-110,-240],[50,-126,60,-200,10,-262],[104,-112,140,-170,120,-226]].forEach(q=>{ctx.beginPath();ctx.moveTo(q[0],q[1]);ctx.quadraticCurveTo(q[2],q[3],q[4],q[5]);ctx.stroke()});ctx.restore()};
 const fuente=moro.toString(),retrato=eval('('+fuente.slice(0,fuente.indexOf('// birrete'))+'boina()})');
 ctx.fillStyle=rad(540,430,760,[0,'#ffb347'],[.3,'#f0641e'],[.62,'#8a1f12'],[1,'#1a0709']);ctx.fillRect(0,0,1080,1080);
 // archivo: estantes en penumbra a los lados
 ctx.save();for(let f=0;f<6;f++)for(let i=0;i<30;i++){const x=i*38-20,h=96+rnd(i*7+f*31)*54,y=30+f*176,d=Math.hypot(x+17-540,y+80-430);if(d<395)continue;ctx.fillStyle=['#2a0d10','#3a1112','#210a0e','#4a1712'][Math.floor(rnd(i*3+f*17)*4)];ctx.fillRect(x,y+150-h,34,h);ctx.fillStyle='rgba(255,140,60,.38)';ctx.fillRect(x+8,y+150-h+22,18,7)}
 for(let f=0;f<6;f++){ctx.fillStyle='#14070a';for(const[a,b]of[[0,1],[1,-1]]){const y=180+f*176,q=395*395-(y-430)**2,w=540-(q>0?Math.sqrt(q):0);ctx.fillRect(a?1080-w:0,y,w,13)}}ctx.restore();
 // sol
 ctx.save();ctx.shadowColor='#ffb347';ctx.shadowBlur=90;ctx.fillStyle=rad(540,400,390,[0,'#fff0b8'],[.45,'#ffc456'],[1,'#f0641e']);ctx.beginPath();ctx.arc(540,430,378,0,TAU);ctx.fill();ctx.restore();
 ctx.save();ctx.translate(540,474);ctx.scale(1.42,1.42);retrato(0,0);ctx.restore();ctx.globalAlpha=1;
 // franja de censura
 ctx.save();ctx.translate(540,428);ctx.rotate(-.05);ctx.shadowColor='rgba(0,0,0,.7)';ctx.shadowBlur=30;ctx.shadowOffsetY=12;ctx.fillStyle='#0a0809';ctx.fillRect(-352,-98,704,196);ctx.shadowColor='transparent';ctx.strokeStyle='#ff8a3a';ctx.lineWidth=7;ctx.strokeRect(-352,-98,704,196);
 ctx.shadowColor='#ff9a3a';ctx.shadowBlur=34;letras('HDP',0,0,208,'900 #px Figtree','#ffe6a0',34);ctx.restore();
 // carpeta
 ctx.save();ctx.translate(540,800);ctx.shadowColor='rgba(0,0,0,.75)';ctx.shadowBlur=46;const c=[[-620,0],[-300,0],[-262,-62],[60,-62],[98,0],[620,0],[620,420],[-620,420]];poly(c);ctx.fillStyle=lin(0,-60,0,280,[0,'#ffc456'],[.5,'#e8892c'],[1,'#8a3a14']);ctx.fill();ctx.shadowColor='transparent';ctx.strokeStyle='#fff0b8';ctx.lineWidth=6;ctx.lineJoin='round';poly(c.slice(0,6),false);ctx.stroke();
 letras('EL ARCHIVO',0,92,106,'900 #px Figtree','#1a0709',5);ctx.restore();`;
(async()=>{
 const s=http.createServer((q,r)=>{const f=path.join(RAIZ,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'Content-Type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);
 const b=await chromium.launch();
 await Promise.all([['estilo2_vox.html',VOX,'perfil_vox'],['estilo1_vector.html',VEC,'perfil_vectorial']].map(async([h,js,n])=>{
  const p=await b.newPage();p.on('pageerror',e=>console.log(n,e.message));await p.goto('http://localhost:'+s.address().port+'/'+h+'?v=nathan');await p.evaluate('window.listo');
  const u=await p.evaluate('(()=>{window.dibujar=()=>{};'+js+';return cv.toDataURL("image/png")})()');fs.writeFileSync(path.join(__dirname,n+'.png'),Buffer.from(u.split(',')[1],'base64'))}));
 await b.close();s.close()})();
