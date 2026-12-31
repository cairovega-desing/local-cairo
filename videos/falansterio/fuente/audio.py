"""Audio del video del falansterio: voz de Nathan + efectos atados a las palabras (+ música, si se pide).
uso: python3 audio.py salida.wav [--musica=archivo.wav]"""
import sys,os,json,re,unicodedata,subprocess,io,wave
AQ=os.path.dirname(os.path.abspath(__file__));OUT=os.path.abspath(sys.argv[1])
MUS=next((os.path.abspath(a[9:]) for a in sys.argv if a.startswith('--musica=')),None);sys.argv=['x']
import numpy as np
FIN=132.8
exec(open(AQ+'/../../utopia/fuente/audio.py').read().split('# voz\n')[0].replace('N=SR*10',f'N=int(SR*{FIN})'))  # instrumentos
PAL=json.load(open(AQ+'/voz.json'))['pal'];norm=lambda s:re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
def X(w,d=0):
    for x,t in PAL:
        if t>=d-.05 and norm(x)==norm(w):return t
    raise SystemExit(f'no está {w} desde {d}')
raw=subprocess.run(['ffmpeg','-v','error','-i',AQ+'/voz/nathan.mp3','-af','highpass=f=70,acompressor=threshold=-26dB:ratio=2.5:attack=8:release=140:makeup=6dB,equalizer=f=3500:t=q:w=1:g=1.5','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
voz=np.zeros(N);a=np.frombuffer(raw,np.float32)[:N].astype(float);voz[:len(a)]=a;act=np.abs(voz)>.02;voz*=.15/np.sqrt((voz[act]**2).mean())
# cortes de escena (segundo en que empieza cada una) y lo que pasa adentro: (palabra, desde, efecto)
CORTES=[4.24,7.52,10.88,15.52,17.52,21.08,25.48,30.28,34.04,39.4,43.0,47.88,52.2,55.48,57.64,60.2,63.88,66.28,70.52,74.68,77.72,80.6,86.68,91.0,95.88,98.76,101.32,109.32,111.4,115.96,123.08,128.84]
COSAS=[('trabajar',0,'pop'),('aburrido',0,'GOLPE'),('aburrido',0,'brillo'),('aburrido',0,'alas'),('horas',4,'vidrio'),('odiar',5,'pop'),('lunes',5,'rasga'),
 ('Fourier',7,'GOLPE'),('diseñó',7,'brillo'),('hace',8,'golpe'),('juró',12,'GOLPE'),('comercio',12,'monedas'),('siempre',13,'golpe'),('trabajando',15,'pop'),('eso',16,'golpe'),
 ('rarísimo',17,'fichas'),('falansterio',19,'GOLPE'),('falansterio',19,'fichas'),('falansterio',19,'brillo'),('aburrimos',21,'maquina'),('siempre',22,'golpe'),('lo',24,'golpe'),('mismo',24,'golpe'),
 ('pasión',25,'alas'),('mariposa',25,'brillo'),('necesitamos',27,'pop'),('ir',28,'pop'),('cosa',28,'pop'),('a',29,'pop'),('otra',29,'pop'),('entusiasmo',30,'fuego'),('media',31,'golpe'),('mucho',33,'apaga'),
 ('cambiás',34,'ocho'),('ocho',35,'golpe'),('gente',37,'pop'),('mismo',38,'pop'),('A',39.3,'campana'),('establo',40,'pop'),('A',41,'campana'),('jardín',42,'brillo'),
 ('palacio',44,'GOLPE'),('mil',45,'cuenta'),('personas',46,'golpe'),('Casas',47,'pop'),('talleres',48,'pop'),('comedores',48,'pop'),('unidos',49,'viento'),('calefacción',51,'fuego'),
 ('Ricos',52,'pop'),('pobres',52,'pop'),('juntos',53,'golpe'),('propósito',54,'golpe'),('basura',56,'baja'),('basura',56,'golpe'),('chicos',57,'golpe'),('chicos',57,'risas'),('encanta',58,'brillo'),
 ('ensuciarse',60,'barro'),('sirva',62,'brillo'),('Pequeñas',64,'golpe'),('Hordas',64,'GOLPE'),('Los',63.8,'tambor'),('Limpian',66,'escoba'),('honor',69,'brillo'),('honor',69,'golpe'),
 ('idea',71,'alas'),('gente',72,'maquina'),('trabajo',73.5,'GOLPE'),('trabajo',74.7,'golpe'),('guste',76,'brillo'),('gente',76.5,'golpe'),('sueldo',78,'pop'),('No',78.7,'rasga'),('socio',79.5,'golpe'),
 ('doce',80.6,'monedas'),('cinco',81.5,'monedas'),('cuatro',83,'monedas'),('tres',84.5,'monedas'),('comida',88,'pop'),('ropa',89,'pop'),('techo',89,'golpe'),('garantizados',90,'brillo'),
 ('avanza',91.5,'cadena'),('libertad',93,'GOLPE'),('libertad',93,'cadena'),('mujeres',95,'alas'),('perfecto',96,'brillo'),('No',97.5,'GOLPE'),('No',97.5,'cruje'),('tres',99,'despertador'),
 ('gusto',103,'burbujas'),('limonada',104,'brillo'),('Unidos',111,'pop'),('treinta',112,'fichas'),('duró',115,'baja'),('Francia',116,'golpe'),('estufas',117,'fuego'),('versión',119,'golpe'),
 ('cooperativa',120,'pop'),('ocho',121,'golpe'),('viva',124,'alas'),('cambiar',125,'ocho'),('¿cuáles',127,'golpe'),('elegirías',128,'escribe'),('comentarios',129.5,'golpe'),('comentarios',129.5,'brillo')]
def ruido(d,lo,hi):return bp(rng.standard_normal(int(d*SR)),lo,hi)
def efectos(fx):
    for i,t in enumerate(CORTES):pon(fx,whoosh(.34,lo=150,hi=3500),t-.12-.24,.3)
    for t in np.arange(0,X('aburrido')-.3,.5):pon(fx,tick(),t,1.1);pon(fx,ding(980,.12),t,.03)   # reloj de la oficina gris
    for w,d,k in COSAS:
        t=X(w,d)
        if k=='GOLPE':pon(fx,boom(44,1.7),t,.85);pon(fx,golpe(),t,.45);pon(fx,whoosh(.28,lo=100,hi=2500),t-.28,.28)
        elif k=='golpe':pon(fx,golpe(),t,.5);pon(fx,boom(58,.8),t,.3)
        elif k=='pop':pon(fx,pop(),t,.35)
        elif k=='brillo':[pon(fx,ding(hz(q),1.2),t+j*.05,.075) for j,q in enumerate((74,78,81,86,90))]
        elif k=='alas':
            for j in range(14):s=.075;pon(fx,ruido(s,500,3800)*np.sin(np.pi*T(s)/s)**2,t-.1+j*.085,.3*(1-j/16))
        elif k=='vidrio':
            pon(fx,golpe(),t,.8);[pon(fx,ding(1500+rng.random()*3800,.35),t+rng.random()**2*.55,.09) for _ in range(26)]
        elif k=='rasga':pon(fx,papel(.42),t+.05,.9);pon(fx,papel(.2),t+.1,.5)
        elif k=='monedas':[pon(fx,ding(2100+rng.random()*900,.3),t+j*.07,.1) for j in range(7)]
        elif k=='fichas':[(pon(fx,tick(),t+j*.05,.9),pon(fx,pop(),t+j*.05,.1)) for j in range(11)]
        elif k=='maquina':[(pon(fx,golpe(),t+j*.62,.34),pon(fx,ding(410,.3),t+j*.62,.13),pon(fx,ruido(.12,900,5000)*np.exp(-T(.12)*25),t+j*.62+.3,.16)) for j in range(3)]
        elif k=='fuego':
            d=1.3;s=T(d);pon(fx,ruido(d,90,1400)*np.sin(np.pi*s/d)**.7,t-.25,.55);[pon(fx,tick(),t-.2+rng.random()*d,.3+.5*rng.random()) for _ in range(16)]
        elif k=='apaga':s=T(.8);pon(fx,ruido(.8,2500,9000)*np.exp(-s*5),t,.3)
        elif k=='ocho':[(pon(fx,pop(),t-.1+j*.16,.2),pon(fx,ding(hz(q),.4),t-.1+j*.16,.06)) for j,q in enumerate((62,64,66,69,71,74,76,78))]
        elif k=='campana':pon(fx,ding(784,1.4),t,.17);pon(fx,ding(587,1.6),t+.3,.15)
        elif k=='cuenta':[pon(fx,tick(),t-.15+j*.06,.55) for j in range(14)]
        elif k=='viento':pon(fx,whoosh(1.5,up=False,lo=120,hi=2600),t-.2,.4)
        elif k=='baja':s=T(1.1);pon(fx,np.sin(TAU*(300*s-115*s*s))*np.exp(-s*1.5)*np.clip(s/.05,0,1),t-.3,.16)
        elif k=='risas':[pon(fx,pop(),t+j*.09,.3) for j in range(5)]
        elif k=='barro':
            for j in range(3):s=T(.22);pon(fx,ruido(.22,120,1500)*np.exp(-s*16),t-.05+j*.5,.6);pon(fx,np.sin(TAU*(220*s-380*s*s))*np.exp(-s*18),t-.03+j*.5,.25)
        elif k=='tambor':
            for j in range(9):pon(fx,golpe(),t+j*.27,.3 if j%2 else .5);j%2 and [pon(fx,tick(),t+j*.27+q*.045,.8) for q in range(3)]
        elif k=='escoba':[(lambda s:pon(fx,ruido(.3,1200,7500)*np.sin(np.pi*s/.3)**1.5,t+.1+j*.4,.33))(T(.3)) for j in range(5)]
        elif k=='cadena':[(pon(fx,ding(700+rng.random()*900,.18),t-.05+j*.05,.15),pon(fx,tick(),t-.05+j*.05,.5)) for j in range(9)]
        elif k=='cruje':[pon(fx,bp(golpe(),200),t+j*.055+rng.random()*.03,.5*(1-j*.13)) for j in range(6)]
        elif k=='despertador':
            for j in range(22):pon(fx,ding(1760 if j%2 else 1480,.12),t-.05+j*.055,.11)
        elif k=='burbujas':[(lambda f,s:pon(fx,np.sin(TAU*(f*s+f*4*s*s))*np.exp(-s*38),t+rng.random()*1.4,.16))(300+rng.random()*600,T(.1)) for _ in range(16)]
        elif k=='escribe':[pon(fx,tick(),t-.1+j*.075,.5) for j in range(12)]
fx=np.zeros(N);efectos(fx);fx=eco(fx,.22,1.6)
fx*=.62/np.percentile(np.abs(fx)[np.abs(fx)>.01],99.9)
# la parte del antisemitismo va sin efectos: solo la voz
q=np.ones(N);i0,i1,i2=int(104.75*SR),int(105.1*SR),int(109.0*SR);q[i0:i1]=np.linspace(1,0,i1-i0);q[i1:i2]=0;q[i2-2400:i2]=np.linspace(0,1,2400);fx*=q
env=np.sqrt(np.convolve(voz**2,np.ones(4800)/4800,'same'));duck=1-.55*np.clip(env/.08,0,1);ac=env>.05
fxm=np.clip(fx,-1,1)*(.42+.4*duck)*(.62 if MUS else .8);dB=lambda q:20*np.log10(np.sqrt((voz[ac]**2).mean())*1.25/np.sqrt((q[ac]**2).mean()))
x=(voz*1.25+fxm)[:,None].repeat(2,1);print('voz sobre efectos',round(dB(fxm),1))
if MUS:
    z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',MUS,'-af','equalizer=f=2500:t=o:w=1.6:g=-2.5','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:N].astype(float)
    m=np.zeros((N,2));m[:len(z)]=z;m*=.092/np.sqrt((m**2).mean());m*=np.convolve(1-.62*np.clip(env/.07,0,1),np.hanning(9600)/np.hanning(9600).sum(),'same')[:,None];x=x+m;print('voz sobre música',round(dB(m),1))
k=int(.5*SR);x[-k:]*=np.linspace(1,0,k)[:,None];x=np.tanh(x*1.4)/1.4;x/=np.abs(x).max()/.9
w=wave.open(OUT,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
