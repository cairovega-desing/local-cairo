// Estilo Vox: escenas desde «Pero lo del oro no es un chiste»
const J=(s,t,a)=>tiem(s,t,a);
// recorte que entra: d = i(zq) d(er) b(ajo) t(echo) p(op)
function R(n,x,y,w,r,t0,q,d='b',o={}){let k=P(q,t0,t0+(o.dur||.34));if(k<=0)return;let ex=0;if(o.sale)ex=ei(P(q,o.sale,o.sale+.35));const e=d==='p'?back(k):eo5(k),v=1-e,im=I[n];
  const dx=(d==='i'?-1300:d==='d'?1300:0)*v+(o.sx||0)*ex,dy=(d==='b'?1500:d==='t'?-1500:0)*v+(o.sy||0)*ex;
  at(x+dx+J(w+x,q,3),y+dy+(o.bob?Math.abs(Math.sin(q*o.bob+x))*-16:0),(r||0)+v*(d==='i'?-.25:.25)*(d==='p'?.4:1)+J(x,q,.01)+ex*.5,d==='p'?Math.max(.001,e):1,()=>{if(o.esp)ctx.scale(-1,1);rec(im,0,0,w,0,{ax:.5,ay:o.ay==null?.5:o.ay,b:o.b||30,sy:o.sy2||16})})}
const cabe=(s,sz,m=800)=>{ctx.font=`400 ${sz}px DMSerif`;return Math.min(sz,sz*m/ctx.measureText(s).width)};
const TOP=(txt,t0,q,o={})=>cinta(540,345,txt,P(q,t0,t0+.24),o.r==null?-.045:o.r,{tex:I.amar,seed:o.seed||txt.length,dx:o.dx||-1300,...o,s:cabe(txt,o.s||150)});
const ROJA=(x,y,txt,t0,q,o={})=>cinta(x,y,txt,P(q,t0,t0+.2),o.r==null?.045:o.r,{bg:ROJO,fg:'#fff6e2',s:cabe(txt,o.s||140,o.m||(y<400?800:700)),seed:o.seed||7,dx:o.dx||1300,des:'rgba(120,20,8,.6)',dir:-1});
const MAQ=(x,y,txt,t0,q,o={})=>cinta(x,y,txt,P(q,t0,t0+.22),o.r==null?.03:o.r,{bg:PAPEL,f:'Maquina',s:o.s||74,h:1.6,px:70,seed:o.seed||17,dx:o.dx||1200,oy:.08,fg:o.fg||TINTA,des:'rgba(243,234,214,.8)'});
const cruz=(x,y,r,k,col='#ffd23f',w=26)=>{trazo(curva([x-r,y-r*.9],[x-r*.3,y-r*.2],[x+r*.2,y+r*.4],[x+r,y+r*.95]),P(k,0,.5),col,w);trazo(curva([x+r*.95,y-r],[x+r*.3,y-r*.3],[x-r*.4,y+r*.3],[x-r*.95,y+r]),P(k,.5,1),col,w)};
const raya=(x,y,w,k,col='#ffd23f',g=24)=>trazo([...curva([x-w/2,y+10],[x-w/6,y-22],[x+w/6,y+24],[x+w/2,y-10])],k,col,g);
const chispas=(x,y,r0,k,n=18,col=TINTA,g=10)=>{if(k<=0||k>=1)return;ctx.strokeStyle=col;ctx.lineWidth=g;ctx.lineCap='round';for(let i=0;i<n;i++){const a=i/n*TAU+.1,b=r0+k*160,e=b+90*(1-k);ctx.beginPath();ctx.moveTo(x+Math.cos(a)*b,y+Math.sin(a)*b);ctx.lineTo(x+Math.cos(a)*e,y+Math.sin(a)*e);ctx.stroke()}};
const disco=(im,x,y,q,a,s=1)=>at(x,y,q*.06,lerp(.8,1,back(P(q,a,a+.35)))*s,()=>ctx.drawImage(im,-im.width/2,-im.height/2));
const fondo=(im,m,cuadros)=>{papel(im,0,0,1.12);if(m)mapa(m);if(cuadros){ctx.save();ctx.globalAlpha=.12;ctx.fillStyle='#2a0805';for(let y=0;y<15;y++)for(let x=0;x<8;x++)if((x+y)%2)ctx.fillRect(x*150-60,y*150-120,150,150);ctx.restore()}};
const camV=(t,a,b,gs=[],z=.055)=>{let g=0;gs.forEach(x=>g+=golpe(t,x,24));return{p:.01+z*P(t,a,b),x:8-14*P(t,a,b),y:-6*P(t,a,b),sx:Math.sin(t*88)*g,sy:Math.cos(t*73)*g}};
function hojaPapel(x,y,w,h,r,seed,f){at(x,y,r,1,()=>{const b=[[-w/2,-h/2],[w/2,-h/2-8],[w/2+8,h/2],[-w/2-6,h/2+8]];sombra(38,22);ctx.fillStyle='#fbf3df';poly(rasgado(b,18,12,seed));ctx.fill();nosombra();f&&f()})}
function txt(s,x,y,sz,f='DMSerif',col=TINTA,al_='center'){ctx.font=`${f==='Mano'?700:400} ${sz}px ${f}`;ctx.fillStyle=col;ctx.textAlign=al_;ctx.textBaseline='middle';ctx.fillText(s,x,y)}
const maquina=(s,x,y,sz,k,col=TINTA)=>txt(s.slice(0,Math.ceil(s.length*clamp(k))),x,y,sz,'Maquina',col,'left');
function sello2(x,y,s,t0,q,r=-.12,col='#b3261a',sz=92){const k=P(q,t0,t0+.14);if(k<=0)return;ctx.font=`400 ${sz}px Maquina`;const w=ctx.measureText(s).width+60;at(x,y,r,lerp(2,1,eo5(k)),()=>{ctx.globalAlpha*=.88*clamp(k*3);ctx.strokeStyle=col;ctx.lineWidth=9;ctx.strokeRect(-w/2,-sz*.72,w,sz*1.44);ctx.lineWidth=3;ctx.strokeRect(-w/2+13,-sz*.72+13,w-26,sz*1.44-26);txt(s,0,sz*.1,sz,'Maquina',col)})}
function globo(x,y,w,h,k,px,py,lin_,sz=84){if(k<=0)return;at(x,y,-.02,back(k),()=>{sombra(30,18);ctx.fillStyle='#fffaf0';ctx.strokeStyle=TINTA;ctx.lineWidth=9;ctx.beginPath();ctx.ellipse(0,0,w/2,h/2,0,0,TAU);ctx.fill();nosombra();ctx.stroke();ctx.beginPath();ctx.moveTo(-50+px*.25,h/2-22);ctx.lineTo(px,py);ctx.lineTo(50+px*.25,h/2-18);ctx.closePath();ctx.fill();ctx.beginPath();ctx.moveTo(-50+px*.25,h/2-16);ctx.lineTo(px,py);ctx.lineTo(50+px*.25,h/2-14);ctx.stroke();lin_.forEach((s,i)=>txt(s,0,(i-(lin_.length-1)/2)*sz*.98+6,sz,'DMSerif'))})}
function cadenas(x0,y0,x1,y1,k,w=120){const L=Math.hypot(x1-x0,y1-y0),n=Math.ceil(L/(w*1.05)),a=Math.atan2(y1-y0,x1-x0);for(let i=0;i<n*k;i++){const c=i/n;at(lerp(x0,x1,c),lerp(y0,y1,c),a,1,()=>{sombra(18,12,.5);const g=ctx.createLinearGradient(0,-w*.4,0,w*.4);[[0,'#8a5312'],[.3,'#ffe28a'],[.55,ORO],[1,'#6b3f0c']].forEach(([o,c])=>g.addColorStop(o,c));ctx.strokeStyle='#fbf3df';ctx.lineWidth=w*(i%2?.2:.31);const e=()=>{ctx.beginPath();i%2?ctx.roundRect(-w*.62,-w*.03,w*1.24,w*.06,w*.03):ctx.roundRect(-w*.62,-w*.3,w*1.24,w*.6,w*.3);ctx.stroke()};e();nosombra();ctx.strokeStyle='#4a2a08';ctx.lineWidth=w*(i%2?.15:.24);e();ctx.strokeStyle=g;ctx.lineWidth=w*(i%2?.11:.19);e()})}}
function rota(im,x,y,w,k,r=0,ang=.12){ // recorte rasgado en dos
  const h=w*im.height/im.width,z=[];for(let i=0;i<=18;i++)z.push([(i%2?1:-1)*(10+rnd(i)*20)+lerp(-w*.1,w*.1,i/18),-h/2-20+(h+40)*i/18]);
  for(const s of[-1,1])at(x+s*k*150,y+k*k*70,r+s*k*ang,1,()=>{ctx.beginPath();ctx.moveTo(s*w,-h);z.forEach(p=>ctx.lineTo(...p));ctx.lineTo(s*w,h);ctx.closePath();ctx.save();ctx.clip();rec(im,0,0,w,0,{});ctx.restore();if(k>0){ctx.strokeStyle='#fffaf0';ctx.lineWidth=9;poly(z,false);ctx.stroke()}})}
function britania(k,esc=1){ctx.save();ctx.scale(esc,esc);const g=GB.slice(0,Math.max(2,Math.floor(GB.length*k)));sombra(30,18);ctx.fillStyle='#fbf3df';poly(k<1?g:GB,k>=1);ctx.lineWidth=26;ctx.strokeStyle='#fbf3df';ctx.lineJoin='round';ctx.stroke();ctx.fill();nosombra();ctx.save();poly(GB);ctx.clip();ctx.strokeStyle='rgba(27,24,22,.5)';ctx.lineWidth=2.4;for(let y=-560;y<560;y+=9){ctx.beginPath();for(let x=-300;x<=300;x+=20){const yy=y+Math.sin(x*.02+y*.013)*12;x>-300?ctx.lineTo(x,yy):ctx.moveTo(x,yy)}ctx.stroke()}ctx.restore();ctx.strokeStyle=TINTA;ctx.lineWidth=5;poly(GB);ctx.stroke();ctx.restore()}

const ESC=()=>[
{a:TB+.02,f(t,q){const c1=C('chiste'),c2=C('clave'),c=camV(t,this.a,17,[c1,c2]);
  capa(c,.3,()=>fondo(I.papel,.2));capa(c,.55,()=>disco(I.sol,540,880,q,this.a));
  capa(c,1.2,()=>{R('pot',540,930,800,-.05,this.a,q,'b');chispas(540,930,460,P(q,this.a+.25,this.a+.7))});
  capa(c,1.5,()=>{trazo(elipse(540,930,455,440),P(q,c2-.45,c2+.05),'#ffd23f',22);R('llave',800,1270,430,.1,c2-.05,q,'d')});
  capa(c,1.9,()=>{TOP('No es un chiste',c1-.45,q,{s:140});if(q>c2-.2)ROJA(420,1345,'La clave',c2-.02,q,{r:-.05,s:170,dx:-1300})})}},
{a:L(3)-.15,f(t,q){const n=C('nada'),k=eio(P(q,n,n+.4)),c=camV(t,this.a,20,[n]);
  capa(c,.3,()=>fondo(I.papel,.25));capa(c,.55,()=>disco(I.sol,540,860,q,this.a,.95));
  capa(c,.9,()=>R('isla',560,760,820,-.03,this.a+.05,q,'t'));
  capa(c,1.4,()=>{const e=eo5(P(q,C('nadie')-.1,C('nadie')+.25));if(e>0){rota(I.escritura,540,1120+(1-e)*1300,660,k,-.06);if(k<=0)al(e,()=>at(515,955+(1-e)*1300,-.06,1,()=>txt('ES MÍO',0,0,96,'Maquina',ROJO)))}});
  capa(c,1.9,()=>TOP('Nadie es dueño',C('dueño')-.1,q,{s:150}))}},
{a:L(5)-.15,f(t,q){const z=C('cerradura'),d=C('cada'),s=C('sortean'),c=camV(t,this.a,25,[z,s]);
  capa(c,.3,()=>fondo(I.rojo,0,1));capa(c,.55,()=>disco(I.solc,540,900,q,this.a));
  if(q<d-.12){capa(c,1.1,()=>[200,540,880].forEach((x,i)=>{const t0=this.a+.1+i*.12,ab=eio(P(q,t0+.45,t0+.95));if(P(q,t0,t0+.3)<=0)return;at(x,960+(1-eo5(P(q,t0,t0+.34)))*1300,0,1,()=>{ctx.fillStyle='#ffcf4a';ctx.fillRect(-138,-262,276,524);ctx.save();ctx.translate(-140,0);ctx.transform(1-.62*ab,-.12*ab,0,1,0,0);ctx.translate(140,0);rec(I.puerta,0,0,310,0,{});ctx.restore()})}));
    capa(c,1.6,()=>{R('candado',540,980,400,.06,C('tienen')-.1,q,'t',{sale:z+.55,sy:1400});if(q<z+.55)cruz(540,1000,210,P(q,z-.02,z+.3))});
    capa(c,1.9,()=>TOP('Sin cerradura',z-.12,q,{s:160}))}
  else{const v=q-d,w=v*1.5+Math.max(0,q-C('casas'))*3.2*(1-P(q,s-.1,s+.3)*.6);
    capa(c,1,()=>{ctx.strokeStyle=TINTA;ctx.lineWidth=9;ctx.setLineDash([26,20]);ctx.beginPath();ctx.ellipse(540,930,370,370,0,0,TAU);ctx.stroke();ctx.setLineDash([]);
      for(let i=0;i<7;i++){const a=i/7*TAU+w,e=back(P(q,d+i*.05,d+.25+i*.05));at(540+Math.cos(a)*370,930+Math.sin(a)*370,Math.sin(a)*.12,Math.max(.001,e),()=>{rec(I.casa,0,0,215,0,{b:18,sy:10});txt(String((i*3+2)%9+1),8,-32,58,'Maquina',ROJO)})}});
    capa(c,1.6,()=>{if(q<s){R('mano',540,960,330,Math.sin(q*9)*.12,d+.1,q,'b')}else{R('casa',540,930,520,-.04,s,q,'p');at(560,860,-.04,back(P(q,s+.05,s+.25)),()=>txt('7',0,0,150,'Maquina',ROJO));chispas(540,930,330,P(q,s,s+.45),20)}});
    capa(c,1.9,()=>TOP('Cada 10 años',d-.05,q,{s:166,seed:5}));if(q>s-.05)capa(c,1.9,()=>ROJA(560,1385,'¡sorteo!',s,q,{s:150}))}}},
{a:L(8)-.15,f(t,q){const s=C('Sin'),m=C('mercado'),c=camV(t,this.a,28.6,[s+.05]);
  capa(c,.3,()=>fondo(I.azul,.12));
  capa(c,.7,()=>{const k=eo5(P(q,this.a+.05,this.a+.4));ctx.save();ctx.translate(0,(k-1)*900);sombra(30,20);for(let i=0;i<8;i++){ctx.fillStyle=i%2?'#fbf3df':ROJO;ctx.beginPath();ctx.moveTo(i*150-60,440);ctx.lineTo(i*150+90,440);ctx.lineTo(i*150+90,690);ctx.arc(i*150+15,690,75,0,Math.PI);ctx.closePath();ctx.fill()}nosombra();ctx.restore()});
  const F=[['pan',330,240],['queso',520,220],['uvas',690,190],['manzana',420,170],['pez',620,230],['zanahoria',760,180]];
  capa(c,1.1,()=>{F.forEach(([n,x,w],i)=>{const t0=m-.35+i*.17,k=P(q,t0,t0+.42);if(k<=0)return;at(lerp(x+(x-540)*.8,x,k),lerp(480,1010-(i%3)*34,ei(k)),(1-k)*3*(i%2?1:-1)+(i-3)*.12,1,()=>rec(I[n],0,0,w,0,{b:20,sy:12}))});
    const g=C('llevás'),lv=eio(P(q,g-.05,g+.5));at(lv*20,-lv*30+Math.sin(q*12)*lv*(1-lv)*50,0,1,()=>R('canasta',540,1130,760,.02,this.a+.12,q,'b'))});
  capa(c,1.7,()=>{const k=P(q,s-.35,s-.1);if(k>0){at(815,1290+(1-eo5(k))*900,.12,1,()=>{ctx.save();const cae=ei(P(q,C('pagar')+.15,C('pagar')+.6));ctx.translate(0,cae*900);ctx.rotate(cae*.7);sombra(26,16);ctx.fillStyle='#fbf3df';poly([[-190,0],[-120,-100],[200,-100],[200,100],[-120,100]]);ctx.fill();nosombra();ctx.strokeStyle=TINTA;ctx.lineWidth=6;ctx.stroke();ctx.fillStyle='#3f7678';ctx.beginPath();ctx.arc(-118,0,18,0,TAU);ctx.fill();ctx.stroke();txt('PRECIO',50,8,82,'Maquina');raya(40,0,300,P(q,s,s+.25),ROJO,20);ctx.restore()})}});
  capa(c,1.9,()=>{if(q<s)TOP('¿Necesitás algo?',this.a+.05,q,{s:132});if(q>s-.1)TOP('Sin pagar',s-.05,q,{s:200,seed:3,dx:1300})})}},
{a:L(12)-.15,f(t,q){const h=C('seis'),b=C('¿Y'),tr=C('trabajan'),n=C('nobles'),m=C('mirando'),c=camV(t,this.a,35.8,[h,m]);
  capa(c,.3,()=>fondo(I.ama2,.14));
  const sub=eio(P(q,tr-.45,tr));
  capa(c,1,()=>at(540,lerp(920,720,sub),0,lerp(1,.62,sub),()=>{const k=back(P(q,this.a,this.a+.35));ctx.scale(Math.max(.001,k),Math.max(.001,k));sombra(40,24);ctx.fillStyle='#fbf3df';poly([...Array(90).keys()].map(i=>{const a=i/90*TAU,r=410+rnd(i)*9;return[Math.cos(a)*r,Math.sin(a)*r]}));ctx.fill();nosombra();ctx.strokeStyle=TINTA;ctx.lineWidth=14;ctx.beginPath();ctx.arc(0,0,368,0,TAU);ctx.stroke();
    const p=eio(P(q,h-.15,h+.9));ctx.fillStyle=ROJO;ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,350,-Math.PI/2,-Math.PI/2+Math.PI*p);ctx.fill();
    for(let i=0;i<12;i++){const a=i/12*TAU-Math.PI/2;txt(String(i||12),Math.cos(a)*298,Math.sin(a)*298+8,70,'Maquina',i/12<=p*.5&&p>0?'#fff6e2':TINTA)}
    ctx.strokeStyle=TINTA;ctx.lineCap='round';ctx.lineWidth=20;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(Math.sin(Math.PI*p)*200,-Math.cos(Math.PI*p)*200);ctx.stroke();ctx.fillStyle=TINTA;ctx.beginPath();ctx.arc(0,0,24,0,TAU);ctx.fill()}));
  capa(c,1.5,()=>{if(q>b-.1&&q<tr)mano('¿y cómo alcanza?',250,1390,118,P(q,b,b+.6),TINTA,-.05);
    [['campesino',190],['campesina',420],['hombre',650],['campesina',880],['campesino',300],['mujer',540],['campesino',780]].forEach(([p,x],i)=>R(p,x,i<4?1210:1420,p==='hombre'||p==='mujer'?250:330,0,tr+i*.13,q,'b',{bob:7}))});
  capa(c,1.8,()=>{if(q>n-.4){R('sillon',560,1080,860,0,n-.35,q,'d',{sale:m+.55,sx:1400});R('noble',470,870,440,.05,n-.2,q,'d',{sale:m+.55,sx:1400});if(q<m+.6)cruz(500,960,330,P(q,m-.05,m+.3),ROJO,34)}});
  capa(c,1.9,()=>{if(q<tr)TOP('6 horas por día',h-.15,q,{s:150,tex:null,bg:TINTA,fg:'#ffd23f',des:'rgba(27,24,22,.8)'});else TOP('Trabajan casi todos',tr-.05,q,{s:118,tex:null,bg:TINTA,fg:'#ffd23f',des:'rgba(27,24,22,.8)',dx:1300})})}},
{a:L(17)-.15,f(t,q){const n=C('abogados'),l=C('Lo'),u=C('abogado.'),c=camV(t,this.a,39.6,[n+.1,u]);
  capa(c,.3,()=>fondo(I.rojo,0,1));capa(c,.55,()=>disco(I.solc,540,900,q,this.a));
  if(q<l+.1)capa(c,1.3,()=>{R('abogado',540,1000,760,.02,this.a+.05,q,'b',{sale:l-.2,sx:-1500});if(q<l-.2)cruz(540,960,330,P(q,n+.05,n+.4),'#ffd23f',36)});
  capa(c,1.3,()=>{const k=eo5(P(q,l-.15,l+.3));if(k>0){rec(I.more,lerp(1500,500,k),1850,1060,lerp(.2,0,k)+J(3,q,.006),{ay:1,b:46});R('pluma',900,1130,330,-.1,l+.2,q,'d')}});
  capa(c,1.9,()=>{if(q<l-.15)TOP('Cero abogados',n-.2,q,{s:160});else{TOP('Lo escribió…',l-.05,q,{s:166,seed:4});if(q>u-.4)ROJA(590,1330,'un abogado',u-.05,q,{s:170})}})}},
{a:L(20)-.15,f(t,q){const e=C('encadenar'),j=C('joyas'),h=C('chicos'),c=camV(t,this.a,45,[e+.1,h]);
  capa(c,.3,()=>fondo(I.negro));
  if(q<j-.25){capa(c,.8,()=>[250,540,830].forEach((x,i)=>R(i%2?'parada':'parado',x,1010,300,0,C('Sirve')-.2+i*.1,q,'b')));
    capa(c,1.5,()=>{cadenas(-80,820,1180,1010,eo(P(q,e-.1,e+.4)),150);cadenas(1180,1180,-80,1290,eo(P(q,e+.15,e+.6)),150);if(q<C('Sirve'))R('o_moneda',540,930,620,Math.sin(q*2)*.1,this.a+.05,q,'p')})}
  else{capa(c,.55,()=>disco(I.sol,540,900,q,j-.25));capa(c,1.2,()=>{R('nene',330,1130,520,-.05,j-.15,q,'i');R('oso',800,1230,440,.1,C('cosa')-.1,q,'d');R('o_corona',330,800,400,-.12,C('cosa')+.05,q,'t');R('o_perlas',815,1010,250,.15,C('de')+.1,q,'t')});
    capa(c,1.6,()=>{for(let i=0;i<9;i++){const d=q-(j-.1+i*.13);if(d>0){const y=-100+d*900+d*d*900;if(y<2100)at(120+rnd(i+4)*840,y,d*4+i,1,()=>rec(I[['o_anillo','o_gema','o_moneda'][i%3]],0,0,150+rnd(i)*60,0,{b:16,sy:10}))}}})}
  capa(c,1.9,()=>{if(q<e-.1)TOP('¿Y el oro?',this.a+.05,q,{s:200});else if(q<j-.25)TOP('Para encadenar',e-.05,q,{s:148,seed:6,dx:1300});else{TOP('¿Las joyas?',j-.1,q,{s:176,seed:8});if(q>h-.3)ROJA(540,1420,'para jugar',h-.1,q,{s:150})}})}},
{a:L(24)-.15,f(t,q){const e=C('embajadores'),o=C('oro'),im=C('impresionar'),c=camV(t,this.a,48.9,[im],.07);
  capa(c,.3,()=>fondo(I.papel,.22));capa(c,.55,()=>{disco(I.sol,540,860,q,this.a);if(q>im-.2){ctx.strokeStyle=ROJO;ctx.lineWidth=14;ctx.lineCap='round';const r=P(q,im-.1,im+.2),b=Math.floor(t*6)%2*14;for(let i=0;i<26;i++){const a=i/26*TAU+.06;ctx.beginPath();ctx.moveTo(540+Math.cos(a)*(455+b),860+Math.sin(a)*(455+b));ctx.lineTo(540+Math.cos(a)*(455+b+130*r),860+Math.sin(a)*(455+b+130*r));ctx.stroke()}}});
  capa(c,.9,()=>R('nave',lerp(900,760,P(q,this.a,46)),780,520,Math.sin(q*2.4)*.03,this.a+.05,q,'d',{sale:e-.1,sx:1300}));
  capa(c,1.3,()=>{R('o_emb2',860,1130,470,.02,e-.05,q,'d',{bob:6});R('o_emb3',215,1150,440,-.02,e+.12,q,'d',{bob:6});R('o_emb1',540,1060,640,0,e+.25,q,'d',{bob:6})});
  capa(c,1.6,()=>{for(let i=0;i<14;i++){const k=(q*1.3+rnd(i))%1,on=q>o-.1;if(on)at(140+rnd(i+3)*800,640+rnd(i+8)*760,q+i,Math.sin(k*Math.PI)*1.2,()=>{ctx.fillStyle='#fff6cf';ctx.strokeStyle=TINTA;ctx.lineWidth=4;poly([[0,-42],[9,-9],[42,0],[9,9],[0,42],[-9,9],[-42,0],[-9,-9]]);ctx.fill();ctx.stroke()})}});
  capa(c,1.9,()=>TOP('Los embajadores',e-.2,q,{s:138}))}},
{a:L(27)-.15,f(t,q){const e=C('esclavos'),c=camV(t,this.a,51,[e]);
  capa(c,.3,()=>fondo(I.ama2,.12));
  capa(c,1,()=>{R('o_emb1',540,830,560,0,this.a+.02,q,'t',{bob:5})});
  capa(c,1.4,()=>['vieja','hombre','mujer','nena','hombre','mujer'].forEach((n,i)=>R(n,[130,390,690,950,250,820][i],i<4?1330:1500,[320,330,360,320,300,300][i],Math.sin(q*5+i)*.05,this.a+.1+i*.08,q,'b',{esp:i%2})));
  capa(c,1.7,()=>{const k=P(q,C('confunde')-.1,C('confunde')+.1);[[250,1080],[560,1090],[850,1090]].forEach(([x,y],i)=>at(x,y,Math.sin(q*4+i)*.12,back(P(q,C('confunde')-.1+i*.12,C('confunde')+.15+i*.12)),()=>txt('?',0,0,190,'DMSerif',ROJO)));cadenas(150,1010,930,1010,eo(P(q,e-.1,e+.25)),110)});
  capa(c,1.9,()=>ROJA(540,345,'¿Esclavos?',e-.08,q,{s:210,r:-.05,dx:-1300}))}},
{a:L(29)-.15,f(t,q){const g=C('grita'),m=C('¡mirá'),j=C('joyas'),b=C('bebé'),c=camV(t,this.a,55.8,[m,b+.05]);
  capa(c,.3,()=>fondo(I.rojo,0,1));capa(c,.55,()=>disco(I.solc,680,820,q,this.a));
  capa(c,1,()=>{R('o_emb1',760,980,620,.02,this.a+.35,q,'d');if(q>b-.05){const k=back(P(q,b-.02,b+.2));at(762,905,Math.sin(q*8)*.05,Math.max(.001,k),()=>rec(I.bebe,0,0,330,0,{b:22}));at(762,745,-.06,Math.max(.001,k),()=>rec(I.o_corona,0,0,270,0,{b:12}))}});
  capa(c,1.5,()=>{R('nene',290,1300,560,-.04+Math.sin(q*11)*.03*P(q,g,g+.1),this.a+.05,q,'i');R('dedo',560,1290,330,-.42,C('ese')-.1,q,'i')});
  capa(c,1.8,()=>{if(q<j-.25)globo(480,560,820,300,P(q,m-.1,m+.12),-200,520,['¡Mirá ese','grandote!'],124);else globo(500,540,900,310,P(q,j-.25,j-.05),-220,540,['¡Usa joyas como','un bebé!'],112)});
  capa(c,1.9,()=>{if(q<m-.12)TOP('Y un nene grita:',this.a+.1,q,{s:130})})}},
{a:L(33)-.15,f(t,q){const o=C('oro'),n=C('nosotros'),v=C('vale',2),c=camV(t,this.a,60.8,[o,v],.07),g=back(P(q,o-.15,o+.15)),z=1+.22*eo(P(q,v-.1,v+.2));
  capa(c,.3,()=>fondo(I.papel,.2));capa(c,.55,()=>disco(I.solc,540,860,q,this.a));
  capa(c,1,()=>{if(q>v-.1){ctx.strokeStyle='#c98a12';ctx.lineWidth=16;ctx.lineCap='round';const b=Math.floor(t*6)%2*16;for(let i=0;i<24;i++){const a=i/24*TAU;ctx.beginPath();ctx.moveTo(540+Math.cos(a)*(440+b),860+Math.sin(a)*(440+b));ctx.lineTo(540+Math.cos(a)*(540+b),860+Math.sin(a)*(540+b));ctx.stroke()}}
    if(g>0)at(540,860,Math.sin(q*1.5)*.05,Math.max(.001,g)*z,()=>rec(I.o_moneda,0,0,600,0,{b:44}))});
  capa(c,1.3,()=>{if(q<o+.3)R('more',540,1230,900,0,this.a,q,'b',{sale:o-.2,sy:1600})});
  capa(c,1.5,()=>[[130,1390,300],[330,1470,280],[540,1420,320],[750,1480,280],[950,1390,300],[230,1650,260],[860,1650,260]].forEach(([x,y,w],i)=>R(i%3==1?'puno':'mano',x,y-60*P(q,v-.1,v+.1)+Math.sin(q*7+i)*12,w,(x-540)*.0004,n-.1+i*.07,q,'b',{esp:x>540})));
  capa(c,1.9,()=>{if(q<o-.1)TOP('La idea',this.a+.05,q,{s:220});else if(q<n)TOP('El oro vale…',o-.05,q,{s:176,seed:5,dx:1300});else TOP('…si todos lo creemos',n-.02,q,{s:116,seed:9})})}},
{a:L(37)-.15,f(t,q){const v=C('valer'),r=C('robos'),f=C('fraudes'),p=C('pobreza'),c=camV(t,this.a,67.2,[v+.05,r+.1,f+.1,p+.1]);
  capa(c,.3,()=>fondo(I.negro));
  const k=eio(P(q,v-.05,v+.45)),sub=eio(P(q,C('dice')-.1,C('dice')+.4));
  capa(c,1,()=>at(540,lerp(900,640,sub),0,lerp(1,.62,sub),()=>{ctx.save();ctx.filter=k>0?`grayscale(${k}) brightness(${1-.35*k})`:'none';if(k<=0)R('o_moneda',0,0,640,Math.sin(q*2)*.06,this.a+.02,q,'t');else rota(I.o_moneda,0,0,640,k*.55,0,.16);ctx.restore()}));
  capa(c,1.4,()=>[['Los robos',C('acabarían')-.1,r,1000,-.03],['Los fraudes',f-.25,f,1180,.025],['La pobreza',p-.35,p,1360,-.02]].forEach(([s,a,b,y,rr],i)=>{MAQ(540,y,s,a,q,{r:rr,s:112,seed:20+i,dx:i%2?-1200:1200});raya(540,y,690,P(q,b+.12,b+.4),ROJO,30)}));
  capa(c,1.9,()=>{if(q<C('dice')-.1)TOP('¿Y si no valiera?',C('dejara')-.35,q,{s:140});else TOP('Según el libro…',C('dice')-.05,q,{s:146,seed:6,dx:1300})})}},
{a:L(43)-.15,f(t,q){const i=C('isla'),n=C('Inglaterra'),c=camV(t,this.a,72.4,[n],.07),gi=P(q,C('Hablaba',2)-.15,n);
  capa(c,.3,()=>fondo(I.rojo,0,1));capa(c,.55,()=>disco(I.solc,640,820,q,this.a));
  capa(c,1,()=>{const s=Math.cos(eio(gi)*Math.PI);at(660,870,.02,1,()=>{ctx.scale(Math.max(.02,Math.abs(s)),1);if(s>0)R('isla',0,0,700,0,this.a+.15,q,'d');else britania(1,.92)});if(gi>=1)trazo(elipse(735,1125,150,120),P(q,n+.1,n+.45),'#ffd23f',16)});
  capa(c,1.5,()=>{const k=eo5(P(q,this.a,this.a+.4));rec(I.more,lerp(-560,250,k),1900,780,lerp(-.2,0,k)+J(3,q,.006),{ay:1,b:46})});
  capa(c,1.9,()=>{if(gi<.6)TOP('¿Solo una isla?',C('solo')-.2,q,{s:146});else TOP('Inglaterra',n-.12,q,{s:216,seed:4,dx:1300})})}},
{a:L(46)-.15,f(t,q){const cc=C('cercaban'),o=C('ovejas'),cp=C('campesinos'),ca=C('calle'),c=camV(t,this.a,77.6,[cc,ca]);
  capa(c,.3,()=>fondo(I.papel,.14));
  capa(c,.7,()=>{sombra(24,-8,.3);ctx.fillStyle='#8f9a55';poly([[-80,900],...[...Array(14).keys()].map(i=>[-60+i*95,860+Math.sin(i*.9)*34]),[1200,900],[1200,2100],[-80,2100]]);ctx.fill();nosombra();ctx.strokeStyle='rgba(27,24,22,.35)';ctx.lineWidth=3;for(let i=0;i<120;i++){const x=rnd(i)*1160-40,y=930+rnd(i+9)*900;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+7,y-20);ctx.lineTo(x+14,y);ctx.stroke()}});
  capa(c,.9,()=>{R('casas',300,790,460,0,this.a+.05,q,'p');R('casa',800,800,300,0,this.a+.15,q,'p');if(q>ca-.5){R('casarota',800,800,310,0,ca-.4,q,'p');R('casarota',300,790,330,0,ca-.3,q,'p')}});
  capa(c,1.2,()=>{for(let i=0;i<10;i++){const k=back(P(q,cc-.1+i*.05,cc+.15+i*.05));if(k>0)at(40+i*112,1090,J(i,q,.02),1,()=>{ctx.scale(1,k);sombra(12,8);ctx.fillStyle='#fbf3df';ctx.fillRect(-34,-138,68,190);nosombra();ctx.fillStyle='#6b4a2c';poly([[-26,46],[-26,-100],[0,-132],[26,-100],[26,46]]);ctx.fill();ctx.strokeStyle=TINTA;ctx.lineWidth=5;ctx.stroke()})}const kk=P(q,cc+.2,cc+.55);if(kk>0){ctx.fillStyle='#4e3520';ctx.fillRect(-20,1010,1120*kk,22);ctx.fillRect(-20,1080,1120*kk,22)}});
  capa(c,1.5,()=>[[250,1330,420,0],[760,1300,400,1],[520,1500,440,0],[120,1560,360,1],[930,1540,380,0]].forEach(([x,y,w,e],i)=>R('oveja',x,y,w,0,o-.25+i*.12,q,'p',{esp:e,bob:3})));
  capa(c,1.8,()=>{if(q>cp-.2){const an=P(q,C('quedaban')-.1,ca+.7);R('triste',300-an*200,1290,400,-.02,cp-.15,q,'b',{bob:6});R('trista',640-an*240,1300,400,.02,cp-.02,q,'b',{bob:6})}});
  capa(c,1.9,()=>{if(q<o-.2)TOP('Campos cercados',cc-.15,q,{s:134});else if(q<ca-.3)TOP('Entran ovejas',o-.1,q,{s:160,seed:4,dx:1300});else ROJA(540,345,'Sale la gente',ca-.2,q,{s:164,r:-.045,dx:-1300})})}},
{a:L(50)-.15,f(t,q){const ti=C('tierra'),tr=C('trabajo'),r=C('robaban'),ca=C('castigo'),h=C('horca'),c=camV(t,this.a,83.6,[r,h+.05]);
  const os=P(q,ca-.3,ca);capa(c,.3,()=>{fondo(I.negro);if(q>h-.05)al(P(q,h-.05,h+.1),()=>fondo(I.rojo,0,1))});
  if(q<ca-.25){capa(c,1,()=>{if(q<C('muchos')+.3){const sl={sale:C('muchos')-.2,sy:1300,bob:4};al(1,()=>disco(I.sol,540,1080,q,this.a-1));R('triste',330,1180,470,-.03,this.a-.05,q,'b',sl);R('trista',740,1200,450,.03,this.a+.08,q,'b',sl)}MAQ(540,q<C('muchos')-.1?560:lerp(560,720,eo5(P(q,C('muchos')-.1,C('muchos')+.2))),'sin tierra',ti-.2,q,{s:110,r:-.03,seed:3});MAQ(540,q<C('muchos')-.1?730:lerp(730,900,eo5(P(q,C('muchos')-.1,C('muchos')+.2))),'sin trabajo',tr-.2,q,{s:110,r:.03,seed:8,dx:-1200});});
    capa(c,1.3,()=>{R('pan',540,1230,520,-.05,C('muchos')-.15,q,'b',{sale:r+.35,sx:1300});R('mano',760,1200,430,-1.1,r-.1,q,'d',{sale:r+.35,sx:1300})});}
  else capa(c,1,()=>{if(q<h-.05){at(540,900,Math.sin(q*3)*.06,back(P(q,ca-.2,ca+.1)),()=>txt('¿?',0,0,520,'DMSerif','#fbf3df'))}
    else{const k=P(q,h-.05,h+.3),sw=Math.sin((q-h)*2.6)*.1*Math.exp(-(q-h)*.4);at(540,420,sw,1,()=>{const cu=(cl,w)=>{ctx.strokeStyle=cl;ctx.lineWidth=w;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(0,-500);ctx.lineTo(0,360);ctx.moveTo(0,380);ctx.bezierCurveTo(-230,560,-190,860,0,870);ctx.bezierCurveTo(190,860,230,560,0,380);ctx.stroke()};ctx.translate(0,(1-eo5(k))*-900);sombra(30,20);cu('#fbf3df',58);nosombra();cu(TINTA,44);ctx.setLineDash([9,17]);cu('#c9a56a',30);ctx.setLineDash([]);for(let i=0;i<7;i++){ctx.fillStyle='#c9a56a';ctx.strokeStyle=TINTA;ctx.lineWidth=6;ctx.beginPath();ctx.roundRect(-46,210+i*28,92,30,14);ctx.fill();ctx.stroke()}})}});
  capa(c,1.9,()=>{if(q<r-.15);else if(q<ca-.25)TOP('Robar para comer',r-.1,q,{s:134});else if(q<h-.08)TOP('¿El castigo?',ca-.2,q,{s:176,seed:6,dx:1300});else TOP('La horca',h-.05,q,{s:220,seed:3})})}},
{a:L(54)-.15,f(t,q){const p=C('primero'),fa=C('fabrican'),l=C('ladrones'),d=C('después'),k=C('castigan'),c=camV(t,this.a,89.3,[],.09);
  capa(c,.3,()=>fondo(I.papel,.2));
  capa(c,1,()=>{const e=eo5(P(q,this.a,this.a+.4));hojaPapel(540,940+(1-e)*1500,900,1010,-.025,44,()=>{txt('UTOPÍA · LIBRO I',0,-420,50,'Maquina','#8a7a62');ctx.strokeStyle='#8a7a62';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-370,-375);ctx.lineTo(370,-375);ctx.stroke();
     const m=(x,y,w,k)=>{if(k>0){ctx.save();ctx.globalAlpha*=.8;ctx.fillStyle='#ffd23f';poly(rasgado([[x-14,y-52],[x-14+(w+28)*k,y-58],[x-14+(w+28)*k,y+46],[x-14,y+52]],30,8,3));ctx.fill();ctx.restore()}};
     m(-370,-115,560,P(q,l-.05,l+.35));m(-370,265,590,P(q,k-.05,k+.4));
     maquina('Primero fabrican',-370,-240,76,P(q,p-.05,fa+.45));maquina('ladrones,',-370,-115,108,P(q,l-.15,l+.25),ROJO);maquina('y después los',-370,140,96,P(q,d-.25,d+.45));maquina('castigan.',-370,265,108,P(q,k-.15,k+.25),ROJO);0})});
  capa(c,1.6,()=>{R('puno',890,1370,300,.2,l-.1,q,'d',{sale:d,sx:900});R('libro',215,1480,360,-.12,this.a+.3,q,'i')});
  capa(c,1.9,()=>TOP('Dice el libro:',this.a+.2,q,{s:146}))}},
{a:L(57)-.15,f(t,q){const p=C('problema'),g=C('gente'),r=C('reglas'),c=camV(t,this.a,92.7,[g+.1,r]);
  capa(c,.3,()=>fondo(I.ama2,.14));
  const cir=[['reglas',540,640],['pobreza',850,960],['robo',540,1270],['castigo',230,960]];
  capa(c,1,()=>{cir.forEach(([s,x,y],i)=>{const t0=this.a+.15+i*.14,n=cir[(i+1)%4],a=Math.atan2(n[2]-y,n[1]-x);const x1=x+Math.cos(a)*170,y1=y+Math.sin(a)*110,x2=n[1]-Math.cos(a)*160,y2=n[2]-Math.sin(a)*105;flecha(curva([x1,y1],[x1+Math.cos(a-.5)*60,y1+Math.sin(a-.5)*60],[x2-Math.cos(a+.5)*60,y2-Math.sin(a+.5)*60],[x2,y2]),P(q,t0+.15,t0+.45),TINTA,12);
     const es=i===0&&q>r-.1;cinta(x,y,s,P(q,t0,t0+.2),(i%2?.04:-.04),{bg:es?ROJO:PAPEL,fg:es?'#fff6e2':TINTA,f:'Maquina',s:es?104:84,h:1.6,px:56,seed:30+i,dx:i%2?900:-900,oy:.08,des:es?'rgba(201,64,42,.8)':'rgba(243,234,214,.8)'})});
    trazo(elipse(540,640,330,130),P(q,r+.05,r+.4),ROJO,20)});
  capa(c,1.5,()=>{R('triste',540,950,330,0,g-.3,q,'p');cruz(540,950,170,P(q,g+.02,g+.35),ROJO,30)});
  capa(c,1.9,()=>{if(q<g-.1)TOP('¿Dónde está la falla?',this.a+.1,q,{s:108,tex:null,bg:TINTA,fg:'#ffd23f',des:'rgba(27,24,22,.8)'});else if(q<r-.12)TOP('¿En la gente?',g-.08,q,{s:160,tex:null,bg:TINTA,fg:'#ffd23f',des:'rgba(27,24,22,.8)',dx:1300});else TOP('¡En las reglas!',r-.1,q,{s:152,tex:null,bg:TINTA,fg:'#ffd23f',des:'rgba(27,24,22,.8)'})})}},
{a:L(60)-.15,f(t,q){const p=C('perfecta'),n=C('No'),k=eio(P(q,n,n+.4)),c=camV(t,this.a,97.2,[n]);
  capa(c,.3,()=>{fondo(I.papel,.24);if(q>n)al(P(q,n,n+.2)*.75,()=>fondo(I.negro))});capa(c,.55,()=>disco(I.sol,540,860,q,this.a));
  capa(c,1,()=>{if(k<=0){R('isla',540,900,880,-.02,this.a+.05,q,'b');R('nave',830,1290,330,Math.sin(q*2.5)*.04,this.a+.35,q,'d')}else rota(I.isla,540,900,880,k*.8,-.02,.1)});
  capa(c,1.9,()=>{TOP('¿Es perfecta?',p-.2,q,{s:166});if(q>n-.05)ROJA(560,1370,'No tanto',n,q,{s:210,r:-.06,dx:-1300})})}},
{a:L(63)-.15,f(t,q){const e=C('esclavos'),to=C('Todos'),i=C('igual'),c=camV(t,this.a,100.2,[e,i]);
  capa(c,.3,()=>fondo(I.negro));
  if(q<to-.12){capa(c,1,()=>{R('triste',540,980,700,0,this.a+.02,q,'b')});capa(c,1.5,()=>{cadenas(-80,1130,1180,1220,eo(P(q,e-.1,e+.2)),170);cadenas(-80,1420,1180,1320,eo(P(q,e+.05,e+.35)),170)})}
  else{capa(c,.4,()=>al(P(q,to-.12,to),()=>fondo(I.azul,.1)));capa(c,1.2,()=>{let j=0;for(let f=0;f<3;f++)for(let x=0;x<6;x++,j++)R('parado',110+x*172+(f%2?0:0),760+f*330,150,0,to-.1+j*.055,q,'p');});if(q>i)capa(c,1.5,()=>chispas(540,1050,380,P(q,i,i+.4),22,'#fff6e2'))}
  capa(c,1.9,()=>{if(q<to-.12)TOP('Hay esclavos',e-.2,q,{s:176});else TOP('Todos iguales',to+.05,q,{s:166,seed:4,dx:1300})})}},
{a:L(65)-.15,f(t,q){const s=C('permiso'),d=C('dos'),e=C('esclavo'),v=C('vos'),c=camV(t,this.a,104.9,[s,d+.1,v]);
  capa(c,.3,()=>fondo(I.azul,.16));
  if(q<e-.12){capa(c,1,()=>{R('camina',870-P(q,this.a,e)*120,1230,330,0,C('viajás')-.2,q,'d',{bob:7});
     const k=eo5(P(q,this.a+.05,this.a+.4));hojaPapel(470,960+(1-k)*1400,640,860,-.06,51,()=>{ctx.fillStyle='#7d2417';poly(rasgado([[-300,-410],[300,-410],[300,410],[-300,410]],24,5,9));ctx.fill();ctx.strokeStyle='#e6b450';ctx.lineWidth=6;ctx.strokeRect(-262,-372,524,744);txt('PASAPORTE',0,-290,84,'Maquina','#f0c768');txt('Reino de Utopía',0,-205,54,'DMSerif','#f0c768');ctx.save();ctx.globalAlpha=.9;ctx.drawImage(I.isla,-150,-150,300,300*I.isla.height/I.isla.width);ctx.restore()})});
    capa(c,1.4,()=>{sello2(470,960,'SIN PERMISO',s-.05,q,-.16,'#ffe9a8',88);sello2(470,1190,'2.ª VEZ',d+.02,q,.1,'#ffd23f',150)})}
  else{capa(c,.5,()=>{al(P(q,e-.12,e),()=>fondo(I.negro))});capa(c,1,()=>disco(I.sol,540,900,q,v-.2,.95));capa(c,1.2,()=>{if(q<v-.1)R('camina',540,960,520,0,e-.12,q,'p');else R('vos',540,960,680,0,v-.08,q,'p')});capa(c,1.6,()=>{cadenas(-80,700,1180,820,eo(P(q,e,e+.35)),150);cadenas(1180,1230,-80,1330,eo(P(q,e+.15,e+.5)),150)})}
  capa(c,1.9,()=>{if(q<d-.1)TOP('¿Viajar?',C('viajás')-.2,q,{s:200});else if(q<e-.12)TOP('A la segunda…',d-.05,q,{s:156,seed:5,dx:1300});else if(q>v-.15)ROJA(540,345,'El esclavo: vos',v-.1,q,{s:150,r:-.045,dx:-1300})})}},
{a:L(69)-.15,f(t,q){const n=C('nombre'),c=camV(t,this.a,107,[n]);
  capa(c,.3,()=>fondo(I.papel,.28));capa(c,.55,()=>disco(I.sol,540,900,q,this.a));
  capa(c,1,()=>R('isla',540,900,820,.02,this.a,q,'b'));
  capa(c,1.5,()=>{const z=eio(P(q,this.a+.2,n+.2)),x=lerp(820,540,z),y=lerp(1330,900,z);at(x,y,.0,1,()=>{sombra(40,26);ctx.strokeStyle=TINTA;ctx.lineWidth=52;ctx.lineCap='round';ctx.beginPath();ctx.moveTo(190,190);ctx.lineTo(370,390);ctx.stroke();ctx.lineWidth=34;ctx.beginPath();ctx.arc(0,0,260,0,TAU);ctx.stroke();nosombra();ctx.save();ctx.beginPath();ctx.arc(0,0,245,0,TAU);ctx.clip();ctx.fillStyle='#fbf3df';ctx.fillRect(-300,-300,600,600);txt('Utopía',lerp(-200,0,z),10,190,'DMSerif');ctx.fillStyle='rgba(255,255,255,.18)';ctx.beginPath();ctx.ellipse(-90,-120,110,50,-.6,0,TAU);ctx.fill();ctx.restore()})});
  capa(c,1.9,()=>TOP('La pista',this.a+.05,q,{s:210}))}},
{a:L(71)-.15,f(t,q){const n=C('«no'),l=C('lugar'),p=C('Pero'),e=C('eutopía'),b=C('«buen'),l2=C('lugar',2),c=camV(t,this.a,113.9,[l,l2],.05);
  capa(c,.3,()=>fondo(I.papel,.26));
  const ficha=(y,a,pre,sig,tn,t1,col,seed)=>{const k=eo5(P(q,a,a+.35));if(k<=0)return;hojaPapel(540,y+(1-k)*1500,930,430,seed%2?.015:-.02,seed,()=>{ctx.textBaseline='middle';ctx.font='400 176px DMSerif';const w1=ctx.measureText(pre).width,w2=ctx.measureText('topía').width,x0=-(w1+w2)/2,ab=eio(P(q,tn-.35,tn))*30;txt(pre,x0-ab,-84,176,'DMSerif',col,'left');txt('topía',x0+w1+ab,-84,176,'DMSerif',TINTA,'left');
     const s1=P(q,tn-.05,tn+.2),s2=P(q,t1-.05,t1+.2);if(s1>0){trazo(curva([x0-ab,10],[x0+w1*.3,22],[x0+w1*.6,4],[x0+w1-ab,14]),s1,col,11);al(s1,()=>txt(sig,x0-ab+w1/2-(pre==='U'?0:0),104,100,'Mano',col))}if(s2>0){trazo(curva([x0+w1+ab,12],[x0+w1+w2*.4,26],[x0+w1+w2*.7,4],[x0+w1+w2+ab,14]),s2,TINTA,11);al(s2,()=>txt('lugar',x0+w1+w2*.5+ab,104,100,'Mano',TINTA))}})};
  capa(c,1,()=>{ficha(760,this.a+.02,'U','no',n,l,ROJO,61);ficha(1230,p-.05,'Eu','buen',b,l2,'#2f6f72',62)});
  capa(c,1.5,()=>{if(q>p&&q<b)[0,1,2].forEach(i=>{const k=(q*1.6+i*.33)%1;ctx.strokeStyle=`rgba(201,64,42,${1-k})`;ctx.lineWidth=9;ctx.beginPath();ctx.arc(930,995,30+k*90,-1,1);ctx.stroke()})});
  capa(c,1.9,()=>{if(q<p)TOP('En griego',this.a+.05,q,{s:196});else TOP('Suenan casi igual',p-.02,q,{s:124,seed:5,dx:1300})})}},
{a:L(76)-.15,f(t,q){const p=C('perfecto'),n=C('no'),c=camV(t,this.a,116.9,[n]),k=eio(P(q,n-.15,n+.5));
  capa(c,.3,()=>fondo(I.azul,.2));
  capa(c,.8,()=>{if(k>0){ctx.save();ctx.translate(540,900);const w=880,h=w*I.isla.height/I.isla.width;ctx.filter='brightness(0) opacity(.42)';ctx.drawImage(I.isla,-w/2,-h/2,w,h);ctx.filter='none';ctx.restore()}});
  capa(c,1.2,()=>at(540+k*260,900-k*1500,-.02+k*.5,1,()=>R('isla',0,0,880,0,this.a+.02,q,'b')));
  capa(c,1.5,()=>al(P(q,n+.2,n+.45),()=>mano('acá no hay nada',190,900,118,P(q,n+.3,n+.75),'#fbf3df',-.08)));
  capa(c,1.9,()=>{TOP('El lugar perfecto…',p-.35,q,{s:122});if(q>n-.05)ROJA(560,1375,'no existe',n,q,{s:210,r:-.05,dx:-1300})})}},
{a:L(78)-.15,f(t,q){const cc=C('canciller'),h=C('Hasta'),n=C('no'),r=C('rey'),co=C('cortaron'),z=C('cabeza'),c=camV(t,this.a,124,[n,r,z]);
  const cor=eio(P(q,z-.12,z+.12));
  capa(c,.3,()=>{fondo(q<h-.1?I.papel:I.rojo,q<h-.1?.2:0,q>=h-.1);if(q>co-.1)al(P(q,co-.1,co+.1)*.7,()=>fondo(I.negro))});capa(c,.55,()=>disco(I.solc,540,860,q,this.a));
  capa(c,1.2,()=>{const e=eo5(P(q,this.a,this.a+.4)),mv=eio(P(q,h-.2,h+.2))*(1-eio(P(q,co-.3,co))),x=lerp(-560,540-mv*230,e),w=1010,H_=w*I.more.height/I.more.width,cy=1850-H_*.60;
    if(cor<=0)rec(I.more,x,1850,w,J(3,q,.006),{ay:1,b:46});else for(const s of[0,1]){ctx.save();const zz=[...Array(23).keys()].map(i=>[x-620+i*56,cy+(i%2?16:-16)+rnd(i)*14]);if(!s)ctx.translate(cor*70,-cor*120),ctx.rotate(cor*.02);ctx.beginPath();ctx.moveTo(x-620,s?2100:-300);zz.forEach(p=>ctx.lineTo(...p));ctx.lineTo(x+620,s?2100:-300);ctx.closePath();ctx.save();ctx.clip();rec(I.more,x,1850,w,0,{ay:1,b:46});ctx.restore();ctx.restore()}});
  capa(c,1.5,()=>{R('noble',850,1230,560,0,h-.05,q,'d',{esp:1,sale:co-.3,sx:1300});if(q>cc-.2&&q<h)ROJA(640,1330,'canciller',cc-.05,q,{s:170});if(q>n-.1&&q<co-.2)globo(790,640,430,250,P(q,n-.08,n+.1),-330,150,['¡No!'],190);
    if(q>co-.15)R('hacha',lerp(1000,760,ei(P(q,z-.35,z-.05))),lerp(560,1010,ei(P(q,z-.35,z-.05))),470,lerp(.6,-.7,ei(P(q,z-.35,z-.05))),co-.15,q,'d',{sale:z+.15,sx:1200})});
  capa(c,1.9,()=>{if(q<h-.1)TOP('Moro, canciller',cc-.3,q,{s:146});else if(q<co-.12)TOP('Le dijo que no al rey',n-.3,q,{s:108,seed:4,dx:1300});else TOP('Y pagó con la cabeza',co-.05,q,{s:110,seed:8})})}},
{a:L(83)-.15,f(t,q){const s=C('si'),i=C('inventar'),p=C('país'),ce=C('cero'),r=C('regla'),c=camV(t,this.a,131,[r],.07);
  capa(c,.3,()=>fondo(I.papel,.26));capa(c,.55,()=>disco(I.sol,540,860,q,this.a));
  if(q<C('¿cuál')-.12){capa(c,1.1,()=>{at(540,900,0,1,()=>{if(q<i+.2)R('more',0,260,860,0,this.a,q,'b',{sale:i-.2,sy:1500});if(q>=i-.1){const g=ISLAP,z=P(q,i-.1,p+.1);ctx.fillStyle='rgba(251,243,223,.9)';if(z>=1){sombra(30,18);poly(g);ctx.fill();nosombra()}ctx.setLineDash([]);trazo(g,z,TINTA,14);[['casa',-150,90,200,0],['casa',160,120,180,.14],['castillo',0,-90,280,.28],['campesino',-250,-60,150,.42],['oveja',240,-60,160,.52]].forEach(([n,x,y,w,d])=>R(n,x,y,w,0,p+.1+d,q,'p',{b:14,sy2:8}))}})});
    capa(c,1.5,()=>{const k=P(q,i-.1,p+.1);if(k>0&&k<1){const g=ISLAP[Math.floor(k*(ISLAP.length-1))];at(540+g[0]+120,900+g[1]-120,.1+Math.sin(q*30)*.05,1,()=>rec(I.pluma,0,0,300,0,{}))}})}
  else capa(c,1.2,()=>{const k=eo5(P(q,C('¿cuál')-.12,C('¿cuál')+.25));hojaPapel(540,930+(1-k)*1500,880,900,-.03,71,()=>{txt('MI PAÍS',0,-340,70,'Maquina','#8a7a62');maquina('Regla n.º 1:',-360,-190,116,P(q,C('primera')-.25,r+.1),ROJO);ctx.strokeStyle=TINTA;ctx.lineWidth=5;for(let j=0;j<3;j++){ctx.beginPath();ctx.moveTo(-360,20+j*130);ctx.lineTo(360,20+j*130);ctx.stroke()}if(Math.floor(q*3)%2)txt('|',-340,-35,110,'Maquina',TINTA,'left')});R('pluma',830,1270,360,-.05+Math.sin(q*6)*.05,r-.2,q,'d')});
  capa(c,1.9,()=>{if(q<s-.2)TOP('Su pregunta sigue viva',this.a+.1,q,{s:104});else if(q<C('¿cuál')-.12)TOP('Un país desde cero',C('desde')-1.2,q,{s:120,seed:5,dx:1300});else TOP('¿Tu primera regla?',C('primera')-.3,q,{s:120,seed:8})})}},
{a:L(88)-.15,f(t,q){const l=C('comentarios'),c=camV(t,this.a,FIN,[l]);
  capa(c,.3,()=>fondo(I.papel,.24));capa(c,.55,()=>disco(I.sol,540,860,q,this.a));
  capa(c,1,()=>{R('isla',560,880,820,.02,this.a,q,'b')});capa(c,1.4,()=>{R('more',250,1500,620,-.02,this.a+.08,q,'i');R('pot',860,1290,400,.06,this.a+.16,q,'d')});
  capa(c,1.8,()=>{const b=Math.sin(q*9)*16;flecha(curva([560,1650+b],[575,1700+b],[565,1760+b],[560,1830+b]),P(q,l-.2,l+.15),ROJO,26)});
  capa(c,1.9,()=>{TOP('Te leo abajo',this.a+.1,q,{s:176})})}}];
const ISLAP=(()=>{const o=[];for(let i=0;i<=80;i++){const a=i/80*TAU-1.2,r=1+.07*Math.sin(i*.9)+.04*Math.sin(i*2.1)-.42*Math.exp(-Math.pow((((a+TAU)%TAU)-.35)/.22,2))*0;o.push([Math.cos(a)*400*r,Math.sin(a)*330*r])}return o})();
function acabado(t){ctx.save();ctx.globalCompositeOperation='multiply';ctx.globalAlpha=.3;ctx.drawImage(I.papel,-20,-20,W+40,H+40);ctx.restore();ctx.save();ctx.globalCompositeOperation='overlay';ctx.globalAlpha=.13;ctx.drawImage(grano[Math.floor(t*12)%4],0,0,W,H);ctx.restore();
  const f=Math.floor(t*12);ctx.fillStyle='rgba(255,250,235,.7)';for(let i=0;i<7;i++){const s=rnd(f%997*13+i);ctx.fillRect(rnd(f%991+i*7)*W,rnd(f%983*3+i*11)*H,1+s*5,1+rnd(i+f%977)*4)}const v=ctx.createRadialGradient(540,900,640,540,960,1320);v.addColorStop(0,'rgba(60,30,10,0)');v.addColorStop(1,'rgba(50,24,8,.55)');ctx.fillStyle=v;ctx.fillRect(0,0,W,H)}
function chip(t){const i=SUBT.findIndex(([a,b],k)=>t>=PALB[a][1]-.06&&(k+1>=SUBT.length||t<PALB[SUBT[k+1][0]][1]-.06));if(i<0||t>FIN-.25)return;const s=PALB.slice(SUBT[i][0],SUBT[i][1]+1).map(x=>x[0]).join(' ');ctx.font='800 56px Figtree';const w=ctx.measureText(s).width+56;ctx.fillStyle='rgba(20,17,15,.88)';ctx.beginPath();ctx.roundRect(540-w/2,1536,w,92,14);ctx.fill();ctx.fillStyle='#fff';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(s,540,1585)}
let ESV=null;const primera=window.dibujar,DIRS=['arriba','izq'];
window.dibujar=t=>{if(t<TB)return primera(t);ESV=ESV||ESC();ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';ctx.filter='none';
  const i=elegir(ESV,t),e=ESV[i],q=paso(t),k=P(paso(t,24),e.a,e.a+.26);
  if(k<1){if(i)ver(ESV[i-1],t,q);else E3(9.7);const p=hoja(I.papel,k,DIRS[i%2],40+i*7);ctx.save();poly(p);ctx.clip();ver(e,t,q);ctx.restore()}else ver(e,t,q);
  acabado(t);chip(t)};
const listo0=window.listo;window.listo=(async()=>{await listo0;await cargarVoz();for(const n of 'oveja casa casarota casas llave puerta candado canasta pan queso uvas manzana pez zanahoria olla campesino campesina sillon noble abogado escritura parado parada nene nena vieja hombre mujer bebe oso dedo vos mano puno balanza hacha triste trista camina libro pluma castillo o_cadena o_corona o_emb1 o_emb2 o_emb3 o_anillo o_gema o_perlas o_moneda'.split(' '))I[n]=await cargar('img/r_'+n+'.webp');for(const[k,f]of[['ama2','papel_ama2'],['azul','papel_azul'],['negro','papel_negro']])I[k]=await cargar('img/'+f+'.jpg')})();
