"""Audio del video completo (133 s): voz de Nathan + música por secciones + efectos atados a las palabras.
uso: python3 audio_completo.py voz_nathan.wav [1|2] [--musica=archivo.mp3]  ->  completo1.wav (vectorial) y completo2.wav (vox)"""
import sys,json,re,unicodedata,subprocess,io
MUS=next((a[9:] for a in sys.argv if a.startswith('--musica=')),None);sys.argv=[a for a in sys.argv if not a.startswith('--musica=')]
VOZF=sys.argv[1];SOLO=sys.argv[2:];sys.argv=['x','nathan']
import numpy as np,os,wave
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'audio.py')).read()
FIN=133.2
exec(src.split('# voz\n')[0].replace('N=SR*10',f'N=int(SR*{FIN})'))      # instrumentos
exec('def estilo1'+src.split('def estilo1',1)[1].split("\nfor n,f in(('1'")[0]) # efectos del comienzo
J=json.load(open('nathan.json'));PAL=J['pal'];L=lambda i:PAL[J['subs'][i][0]][1]
norm=lambda s:re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
CT=0
def C(w,n=1):
    k=0
    for x,t in PAL:
        if t>=CT-.05 and norm(x)==norm(w):
            k+=1
            if k==n:return t
    raise SystemExit(f'no está {w} desde {CT}')
# voz: se deja como vino, solo limpieza de graves, compresión suave y nivel
raw=subprocess.run(['ffmpeg','-v','error','-i',VOZF,'-af','highpass=f=70,acompressor=threshold=-26dB:ratio=2.5:attack=8:release=140:makeup=6dB,equalizer=f=3500:t=q:w=1:g=1.5','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
voz=np.zeros(N);a=np.frombuffer(raw,np.float32)[:N].astype(float);voz[:len(a)]=a;act=np.abs(voz)>.02;voz*=.15/np.sqrt((voz[act]**2).mean())
INICIOS=[None]+[L(i) for i in(3,5,8,12,17,20,24,27,29,33,37,43,46,50,54,57,60,63,65,69,71,76,78,83,88)];INICIOS[0]=12.2
def cosas():
    """(tiempo, tipo) de todo lo que pasa en pantalla desde el segundo 12,2"""
    global CT;o=[];A=lambda t,k:o.append((t,k))
    plan=[[('chiste',1,'pop'),('clave',1,'GOLPE'),('clave',1,'brillo')],
     [('nada',1,'crujido'),('dueño',1,'golpe')],
     [('cerradura',1,'metal'),('cada',1,'pop'),('sortean',1,'GOLPE'),('sortean',1,'brillo')],
     [('mercado',1,'pop'),('llevás',1,'pop'),('pagar',1,'golpe')],
     [('seis',1,'reloj'),('trabajan',1,'golpe'),('nobles',1,'golpe'),('mirando',1,'crujido')],
     [('abogados',1,'golpe'),('abogado',1,'GOLPE')],
     [('oro',1,'brillo'),('encadenar',1,'cadena'),('joyas',1,'brillo'),('chicos',1,'pop')],
     [('embajadores',1,'golpe'),('impresionar',1,'brillo')],
     [('confunde',1,'pop'),('esclavos',1,'GOLPE')],
     [('grita',1,'pop'),('mirá',1,'pop'),('bebé',1,'pop'),('bebé',1,'golpe')],
     [('idea',1,'golpe'),('oro',1,'brillo'),('nosotros',1,'golpe'),('vale',2,'GOLPE')],
     [('valer',1,'baja'),('robos',1,'crujido'),('fraudes',1,'crujido'),('pobreza',1,'crujido')],
     [('Hablaba',2,'viento'),('Inglaterra',1,'GOLPE')],
     [('cercaban',1,'crujido'),('ovejas',1,'golpe'),('calle',1,'golpe')],
     [('robaban',1,'golpe'),('horca',1,'GOLPE')],
     [('fabrican',1,'metal'),('ladrones',1,'metal'),('castigan',1,'GOLPE')],
     [('gente',1,'pop'),('reglas',1,'GOLPE')],
     [('perfecta',1,'brillo'),('No',1,'GOLPE')],
     [('esclavos',1,'cadena'),('igual',1,'golpe')],
     [('permiso',1,'golpe'),('dos',1,'golpe'),('esclavo',1,'cadena'),('vos',1,'GOLPE')],
     [('pista',1,'pop'),('nombre',1,'brillo')],
     [('Utopía',1,'pop'),('no',1,'golpe'),('lugar',1,'pop'),('buen',1,'golpe'),('lugar',2,'pop')],
     [('perfecto',1,'brillo'),('no',1,'viento'),('no',1,'golpe')],
     [('canciller',1,'golpe'),('no',1,'GOLPE'),('cortaron',1,'filo'),('cabeza',1,'CORTE')],
     [('inventar',1,'brillo'),('país',1,'pop'),('cuál',1,'golpe'),('primera',1,'escribe')],
     [('comentarios',1,'golpe'),('comentarios',1,'brillo')]]
    for i,(t0,e) in enumerate(zip(INICIOS,plan)):
        CT=t0;A(t0-.12,'corte')
        for w,n,k in e:A(C(w,n),k)
    return o
def efectos(fx,v):  # v=1 cine, v=2 papel
    def cadena(t):
        for i in range(9):pon(fx,ding(700+rng.random()*900,.18),t-.05+i*.05,.16);pon(fx,tick(),t-.05+i*.05,.5)
        pon(fx,golpe(),t,.7)
    for t,k in cosas():
        if k=='corte':
            if v==1:pon(fx,whoosh(.34,lo=150,hi=3500),t-.24,.3)
            else:pon(fx,papel(.32),t-.12,.5);pon(fx,golpe(),t+.16,.22)
        elif k=='GOLPE':
            if v==1:pon(fx,boom(44,1.7),t,.85);pon(fx,golpe(),t,.45);pon(fx,whoosh(.28,lo=100,hi=2500),t-.28,.28)
            else:pon(fx,golpe(),t,1.);pon(fx,boom(52,.7),t,.45);pon(fx,papel(),t+.03,.25)
        elif k=='golpe':pon(fx,golpe(),t,.5 if v==1 else .6);v==2 and pon(fx,papel(.18),t-.08,.3);v==1 and pon(fx,boom(58,.8),t,.3)
        elif k=='pop':pon(fx,pop(),t,.35);v==2 and pon(fx,papel(.15),t-.06,.28)
        elif k=='brillo':[pon(fx,ding(hz(n),1.2),t+i*.05,.075) for i,n in enumerate((74,78,81,86,90))]
        elif k=='metal':pon(fx,ding(410,.7),t,.3);pon(fx,ding(655,.5),t+.02,.2);pon(fx,golpe(),t,.5)
        elif k=='cadena':cadena(t)
        elif k=='crujido':[pon(fx,bp(golpe(),200),t+j*.055+rng.random()*.03,.5*(1-j*.13)) for j in range(6)]
        elif k=='reloj':[pon(fx,tick(),t-.1+j*.16,.9) for j in range(6)];pon(fx,ding(520,1.3),t+.86,.25)
        elif k=='viento':pon(fx,whoosh(1.1,up=False,lo=120,hi=2600),t-.3,.45)
        elif k=='baja':s=T(1.1);pon(fx,np.sin(TAU*(300*s-115*s*s))*np.exp(-s*1.5)*np.clip(s/.05,0,1),t-.3,.16)
        elif k=='filo':pon(fx,whoosh(max(.4,CAB-t),lo=300,hi=9000),t,.55)
        elif k=='CORTE':pon(fx,golpe(),t,1.1);pon(fx,boom(38,2.4),t,1.1);pon(fx,ding(1480,1.6),t,.16);pon(fx,ding(2230,1.2),t,.1)
        elif k=='escribe':[pon(fx,tick(),t-.1+j*.075,.5) for j in range(12)]
CT=INICIOS[23];CAB=C('cabeza');CT=0
# secciones: (desde, hasta, clima)
SEC=[(0,12.2,'gancho'),(12.2,INICIOS[6],'isla'),(INICIOS[6],INICIOS[10],'oro'),(INICIOS[10],INICIOS[12],'idea'),(INICIOS[12],INICIOS[17],'inglaterra'),(INICIOS[17],INICIOS[20],'sombra'),(INICIOS[20],INICIOS[23],'pista'),(INICIOS[23],CAB,'rey'),(CAB+1.0,FIN,'final')]
def musica1():
    m=np.zeros(N);AC={'gancho':[(38,45,50,53),(34,46,50,53)],'isla':[(38,50,57,62),(34,46,53,62),(41,48,57,60),(36,48,55,64)],'oro':[(38,50,54,57),(43,50,55,59),(35,47,54,62),(43,47,55,62)],'idea':[(34,46,53,62),(36,48,55,64),(38,50,57,65),(38,50,57,66)],'inglaterra':[(38,45,50,53),(37,45,49,52),(36,43,51,55),(34,41,50,53)],'sombra':[(38,45,50,53),(39,46,51,54)],'pista':[(38,50,57,64),(34,46,57,62)],'rey':[(38,45,50,53),(34,41,50,58),(33,45,49,52)],'final':[(34,46,53,62),(41,48,57,65),(36,48,55,64),(38,50,54,69)]}
    B=.375
    for a,b,c in SEC:
        n=max(1,round((b-a)/3));d=(b-a)/n;ch=AC[c]
        for i in range(n):
            for q in ch[i%len(ch)]:pon(m,tono(hz(q),d+.5,at=.35),a+i*d,.11 if c!='pista' else .08)
            if c in('isla','oro','idea','final','rey'):
                k=int(d/(B/2));up=[q+12 for q in ch[i%len(ch)][1:]];up+=[up[1]]
                for j in range(k):pon(m,bp(pluck(hz(up[j%4]+(12 if c=='oro' and j%8==4 else 0)),.3,.5),200,4200),a+i*d+j*d/k,.12 if j%4==0 else .08)
        t=a;j=0
        while t<b-.15:
            if c in('gancho','isla','idea','rey'):pon(m,boom(44,.5),t,.32 if j%2==0 else .16)
            elif c=='oro' and j%2==0:pon(m,boom(50,.35),t,.22)
            elif c in('inglaterra','sombra'):j%4 in(0,1) and pon(m,boom(40,.6),t,.42 if j%4==0 else .24)
            elif c=='final' and t>a+3 and j%2==0:pon(m,boom(46,.5),t,.24)
            if c in('isla','oro','idea') and j%2:pon(m,bp(tick(),4000),t,.25)
            t+=B;j+=1
        if c in('idea','rey'):s=T(b-a);pon(m,bp(rng.standard_normal(len(s)),600,5000)*(s/s[-1])**3,a,.12)
    return eco(m,.45,2.4)
def musica2():
    m=np.zeros(N);b=60/116/2
    RIF={'gancho':([38,None,38,45,None,41,43,None,36,None,36,43,None,40,41,None],[62,65,None,69,None,65,None,72,60,64,None,67,None,64,71,None]),
     'isla':([38,None,45,None,43,None,45,None,34,None,41,None,36,None,43,None],[69,None,65,62,None,65,69,None,70,None,65,62,None,67,64,None]),
     'oro':([43,None,50,None,38,None,45,None,40,None,47,None,36,None,43,45],[74,71,None,67,None,71,74,76,None,72,67,None,72,None,76,79]),
     'idea':([38,38,None,38,None,41,None,43,34,34,None,34,None,36,None,36],[62,None,65,None,69,None,72,None,74,None,72,None,70,None,67,None]),
     'inglaterra':([38,None,None,38,None,None,37,None,36,None,None,36,None,None,33,None],[62,None,None,None,65,None,None,61,None,None,60,None,None,None,57,None]),
     'sombra':([38,None,None,None,39,None,None,None],[None,None,62,None,None,None,63,None]),
     'pista':([38,None,None,45,None,None,50,None,34,None,None,41,None,None,46,None],[None,74,None,None,69,None,None,76,None,74,None,None,70,None,None,69]),
     'rey':([38,38,38,None,38,38,41,None,36,36,36,None,33,33,37,None],[62,None,62,None,65,None,64,None,60,None,60,None,57,None,61,None]),
     'final':([34,None,41,None,36,None,43,None,41,None,48,None,38,None,45,None],[70,None,74,77,None,74,76,79,None,77,72,None,74,None,78,81])}
    pesado={'gancho':1,'isla':1,'oro':1,'idea':1,'inglaterra':.5,'sombra':.25,'pista':.45,'rey':1,'final':.9};i=0
    while i*b<FIN-.6:
        t=i*b+(.03 if i%2 else 0);sc=[c for a,z,c in SEC if a<=i*b<z]
        j=i;i+=1
        if not sc:continue
        c=sc[0];bj,ml=RIF[c];p=pesado[c]
        if any(0<h-t<.24 for h in CALLA):continue   # silencio cortito antes de los golpes
        n=bj[j%len(bj)];q=ml[j%len(ml)]
        if n:pon(m,bp(pluck(hz(n),.5,.5),None,1800),t,.55)
        if q:pon(m,marimba(hz(q)) if c not in('inglaterra','sombra','rey') else bp(pluck(hz(q),.4,.5),None,3500),t,.17 if c not in('inglaterra','sombra','rey') else .3);pon(m,marimba(hz(q+12),.25),t+b/2,.045*p)
        if j%4==2 and p>=.45:s=T(.09);pon(m,bp(rng.standard_normal(len(s)),1500,5000)*(np.exp(-s*55)+.5*np.exp(-np.abs(s-.012)*300)),t,.22*p)
        if j%4==0:pon(m,boom(55,.3),t,.3*max(p,.5))
        pon(m,bp(tick(),5000),t,.2*p)
    for n in(46,53,58,62,65,74):pon(m,pluck(hz(n),1.2,.5),FIN-1.0+(n-46)*.0015,.28)
    return eco(m,.12,.7)
CALLA=[t for t,k in cosas() if k in('GOLPE','CORTE')]
for v,mus,gan in((1,musica1,estilo1),(2,musica2,estilo2)):
    if SOLO and str(v) not in SOLO:continue
    EFECTOS.clear();fx=gan()[1]*(1 if v==1 else .9)   # efectos de los primeros 12 s
    CFG0,CFG=CFG,None;g=np.zeros(N);efectos(g,v);m=None if MUS else mus();CFG=CFG0
    fx=fx+eco(g,.22 if v==1 else .1,1.6 if v==1 else .8)
    fx*=.62/np.percentile(np.abs(fx)[np.abs(fx)>.01],99.9)
    env=np.sqrt(np.convolve(voz**2,np.ones(4800)/4800,'same'));duck=1-.55*np.clip(env/.08,0,1)
    if MUS:   # música ya hecha, en estéreo: baja cuando hay voz y vuelve en las pausas
        z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',MUS,'-af','equalizer=f=2500:t=o:w=1.6:g=-2.5','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:N].astype(float)
        m=np.zeros((N,2));m[:len(z)]=z;m*=.092/np.sqrt((m**2).mean());baja=np.convolve(1-.62*np.clip(env/.07,0,1),np.hanning(9600)/np.hanning(9600).sum(),'same')
        fon=m*baja[:,None]+(np.clip(fx,-1,1)*(.42+.4*duck)*.62)[:,None];x=voz[:,None]*1.25+fon;x[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
        x=np.tanh(x*1.4)/1.4;x/=np.abs(x).max()/.9;w=wave.open(f'completo{v}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
        ac=env>.05;d=lambda q:20*np.log10(np.sqrt((voz[ac]**2).mean())*1.25/np.sqrt((q[ac]**2).mean()));print(v,'voz sobre música',round(d(m*baja[:,None]),1),'| sobre todo el fondo',round(d(fon),1));continue
    m*=.075/np.sqrt((m**2).mean())
    # la música muere con el hachazo
    q=np.ones(N);i0,i1=int(CAB*SR),int((CAB+1.0)*SR);q[i0:i1]=np.linspace(.0,0,i1-i0);q[i1:i1+SR]=np.linspace(0,1,SR)
    fon=(m*duck*.85*q+np.clip(fx,-1,1)*(.42+.4*duck))*(.84 if v==1 else 1);x=voz*1.25+fon
    x[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR));x=np.tanh(x*1.4)/1.4;x/=np.abs(x).max()/.9
    w=wave.open(f'completo{v}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
    ac=env>.05;print(v,'voz sobre fondo (dB):',round(20*np.log10(np.sqrt((voz[ac]**2).mean())*1.25/np.sqrt((fon[ac]**2).mean())),1))
