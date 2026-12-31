// uso: node render.js pagina.html salida.mp4 fps [t1,t2,... = solo fotos sueltas a carpeta]
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),http=require('http'),path=require('path');
const [,,pag,out,fps_,fotos]=process.argv,fps=+fps_,DUR=+(process.env.DUR||10),INI=+(process.env.INI||0),N=DUR*fps,K=+(process.env.K||4);
(async()=>{
 const srv=http.createServer((q,r)=>{const f=path.join(process.env.RAIZ||__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.png':'image/png','.jpg':'image/jpeg'}[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0);
 const base=`http://127.0.0.1:${srv.address().port}/`,b=await chromium.launch();
 const abrir=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.error('ERR',e.message));await p.goto(base+pag);await p.evaluate(()=>window.listo);return p};
 const foto=(p,t,q)=>p.evaluate(([t,q])=>{window.dibujar(window.tiempo(t));return document.getElementById('c').toDataURL('image/jpeg',q)},[t,q]).then(u=>Buffer.from(u.split(',')[1],'base64'));
 if(fotos){const p=await abrir();fs.mkdirSync(out,{recursive:true});for(const t of fotos.split(','))fs.writeFileSync(`${out}/f_${(+t).toFixed(2).padStart(6,'0')}.jpg`,await foto(p,+t,.9));}
 else{const partes=await Promise.all([...Array(K).keys()].map(async k=>{const p=await abrir(),a=Math.round(N*k/K),z=Math.round(N*(k+1)/K),f=`${out}.p${k}.mp4`;
   const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',fps,'-i','-','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-threads','1',f],{stdio:['pipe','inherit','inherit']});
   for(let i=a;i<z;i++){const d=await foto(p,INI+i/fps,.94);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}
   ff.stdin.end();await new Promise(r=>ff.on('close',r));return f}));
  fs.writeFileSync(out+'.txt',partes.map(f=>`file '${path.resolve(f)}'`).join('\n'));execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',out+'.txt','-c','copy',out]);partes.forEach(f=>fs.unlinkSync(f));fs.unlinkSync(out+'.txt')}
 await b.close();srv.close()})();
