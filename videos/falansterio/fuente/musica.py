"""«Vals mariposa»: música original para el reel del falansterio, con instrumentos reales (MuseScore_General, licencia MIT).
uso: python3 musica.py carpeta_temporal salida.wav     (mismas necesidades que utopia/fuente/musica.py, de donde toma el motor)
Empieza gris y mecánica, «se despierta» con la mariposa y calla en la parte del antisemitismo."""
import sys,os
AQ=os.path.dirname(os.path.abspath(__file__));sys.argv=['x','f']+sys.argv[1:3]
M=open(AQ+'/../../utopia/fuente/musica.py').read();cab,_=M.split('def cine():');cola='def toca(p):'+M.split('def toca(p):')[1]
exec(cab.replace('FIN=133.2','FIN=132.8').replace("CORTE=123.65","CORTE=104.95"))
SEC=dict(gris=(0,3.3),brillo=(3.3,7.4),grande=(7.4,10.76),comercio=(10.76,17.4),nombre=(17.4,19.66),revela=(19.66,20.96),aburre=(20.96,25.36),mariposa=(25.36,34),ocho=(34,42.88),palacio=(42.88,55.36),basura=(55.36,57.52),hordas=(57.52,70.4),idea=(70.4,77.6),monedas=(77.6,86.56),garantia=(86.56,90.88),mujeres=(90.88,95.76),notanto=(95.76,101.2),limonada=(101.2,104.95),fracaso=(109.2,115.84),francia=(115.84,122.96),pregunta=(122.96,130.4))
AC.update({'Em':(40,(0,3,7)),'Bm':(35,(0,3,7)),'F#m':(42,(0,3,7)),'A7':(33,(0,4,7,10)),'B7':(35,(0,3,4,7,10)),'Ab':(44,(0,4,7))});AC['B7']=(35,(0,4,7,10))
CFG.update(reloj=(0,1,.6,0,.18),pizz=(45,0,.95,-.2,.25),pizz2=(45,0,.7,.3,.25),bajo=(43,0,.8,0,.25),celesta=(8,0,.6,.35,.45),arpa=(46,0,.8,-.3,.4),flauta=(73,0,.62,.2,.42),clar=(71,0,.6,-.15,.35),fagot=(70,0,.65,.1,.3),violin=(48,0,.55,-.1,.45),cuerdas=(49,0,.6,0,.45),trompa=(60,0,.45,-.25,.5),coro=(52,0,.45,0,.6),bat=(0,1,.72,.05,.18),timbal=(47,0,.8,0,.4),piccolo=(72,0,.42,.3,.35),trompeta=(56,0,.42,-.3,.35),tuba=(58,0,.72,0,.2),campanas=(9,0,.42,.3,.45),piano=(0,0,.75,0,.45),cello=(42,0,.75,.1,.45),acordeon=(21,0,.42,.2,.35))
B=1.44   # un compás de vals
K=lambda t,x,v,p='bat':n(p,t,x,.2,v,.004)
def vals(t,d,a,v,p='pizz',o=62):  # um-pa-pa
    n('bajo',t,AC[a][0],d*.34,v+8);[n(p,t+d/3*j,x,.24,v-6-(j==2)*5) for j in(1,2) for x in voz(a,o,3 if o<65 else 2)]
def aire(t,d,v,niv=1):  # percusión de vals
    K(t,36,v+6);[K(t+d/3*j,42 if niv<3 else 82,v-22) for j in(1,2)];niv>=2 and [K(t+d/3*j,37 if niv<3 else 38,v-12-(j==2)*6) for j in(1,2)]
# tema de la mariposa, 8 compases: (tiempo en corcheas, nota, largo)
TEMA=[[(0,78,2),(2,81,2),(4,86,2)],[(0,85,3),(3,83,1),(4,81,2)],[(0,79,2),(2,83,2),(4,88,2)],[(0,86,3),(3,85,1),(4,83,2)],[(0,81,2),(2,86,1),(3,88,1),(4,90,2)],[(0,88,3),(3,86,1),(4,83,2)],[(0,81,1),(1,83,1),(2,85,2),(4,76,2)],[(0,74,5)]]
ARM=['D','Bm','Em','G','D','G','A7','D']
def tema(p,t,d,i,v,tr=0):[n(p,t+j*d/6,x+tr,l*d/6*.93,v-(j>0)*5) for j,x,l in TEMA[i%8]]
def aleteo(t,v=54,base=81,k=10):[n('celesta',t+j*.055,x,.5,v-abs(j-5)*2,.003) for j,x in enumerate((base,base+5,base+9,base+12,base+17,base+12,base+9,base+12,base+17,base+21)[:k])]
def corre(p,t0,t1,notas,v0,v1):[n(p,t0+(t1-t0)*j/len(notas),x,(t1-t0)/len(notas)*1.2,v0+(v1-v0)*j/len(notas),.003) for j,x in enumerate(notas)]
def pieza():
    # oficina gris: reloj y una sola nota que se repite
    for j in range(7):K(j*.5,76 if j%2 else 77,74,'reloj');n('pizz',j*.5,50 if j%4<3 else 49,.2,58);j%2==0 and n('fagot',j*.5,38,.42,44)
    sube(2.2,3.3,.2);corre('arpa',2.85,3.3,(62,66,69,74,78,81,86,90),50,86);sub(3.3,.4);K(3.3,49,70)
    for t,d,i,k in compases('brillo',B):a=['D','G','A7'][i%3];vals(t,d,a,72);aire(t,d,62,2);tema('flauta',t,d,[0,5,6][i%3],76);tema('celesta',t,d,[0,5,6][i%3],64);[n('cuerdas',t,x,d*1.03,54,.01) for x in voz(a,62,3)]
    for t,d,i,k in compases('grande',B*1.1):a=['Bb','D'][i%2] if k<3 else ['Bm','G','A'][i%3];[n('cuerdas',t,x,d*1.04,70,.01) for x in voz(a,57,4)];n('trompa',t,cerca(a,62),d,66);n('timbal',t,AC[a][0],.8,72);n('bajo',t,AC[a][0],d,72);[n('arpa',t+j*d/6,voz(a,62,4)[(0,1,2,3,2,1)[j]],.6,60) for j in range(6)]
    # el comercio: menor y pícaro
    for t,d,i,k in compases('comercio',B):
        a=['Dm','A7','Dm','Gm','A7'][i%5];vals(t,d,a,64,'pizz2',57);aire(t,d,54);[n('clar',t+j*d/6,x,l*d/6*.7,66) for j,x,l in [[(0,69,1),(1,70,1),(2,69,1),(3,65,2)],[(0,64,1),(1,65,1),(2,64,1),(3,61,2)],[(0,62,1),(2,65,1),(4,69,2)],[(0,70,2),(2,67,1),(3,65,1),(4,62,2)],[(0,61,2),(3,64,1),(4,57,2)]][i%5]];n('fagot',t,AC[a][0]+12,.3,58)
    for t,d,i,k in compases('nombre',.75):[n('cuerdas',t,x,d*1.05,40+i*7,.01) for x in voz('A7',57,4)];n('celesta',t,(85,88,91)[i%3],.8,58);K(t,76,46,'reloj')
    corre('arpa',19.2,19.66,(57,61,64,67,69,73,76,79,81,85),50,84);sub(19.66,.4)
    [n(p,19.66,x,1.25,80) for p,q in(('cuerdas',(50,57,62,66,69)),('trompa',(62,66)),('celesta',(86,90)),('coro',(74,78))) for x in q];n('timbal',19.66,38,1.2,92);K(19.66,49,64);aleteo(20.1)
    # aburrimiento: una máquina que no cambia nunca
    for t,d,i,k in compases('aburre',.62):n('pizz',t,50,.2,72);n('pizz',t+d/2,57,.2,56);n('bajo',t,38,.25,72);n('fagot',t+d/2,53,.2,52);K(t,77,72,'reloj');K(t+d/2,76,50,'reloj');K(t,36,64)
    # pasión mariposa
    for t,d,i,k in compases('mariposa',B):
        a=ARM[(i-1)%8] if i else 'D'
        if i==0:aleteo(t,60);aleteo(t+.6,56,86,8);[n('cuerdas',t,x,d*1.03,46,.01) for x in voz('D',62,3)];continue
        vals(t,d,a,66);i>1 and aire(t,d,56);tema('flauta',t,d,i-1,74);i>2 and [n('arpa',t+j*d/6,voz(a,69,4)[(0,1,2,3,2,1)[j]],.5,46) for j in range(6)]
    for t,d,i,k in compases('ocho',B):a=ARM[i%8] if i<k-1 else 'A7';vals(t,d,a,68);aire(t,d,60,2);tema('clar',t,d,i,68,-12);tema('campanas',t,d,i,50);[n('pizz2',t+j*d/6,voz(a,74,3)[j%3],.2,52) for j in(1,3,5)]
    # palacio: el mismo vals, con toda la orquesta
    sube(43.6,44.9,.12)
    for t,d,i,k in compases('palacio',B*1.04):
        a=['A7','D','Bm','G','A7','D','Bm','Em','A7'][i%9];v=58 if i==0 else 72
        if i:tema('violin',t,d,[0,1,3,6,4,1,2,6][(i-1)%8],v+4,-12);aire(t,d,62,2)
        vals(t,d,a,v);[n('cuerdas',t,x,d*1.04,v-14,.01) for x in voz(a,57,3)];i and n('trompa',t,cerca(a,57),d,v-14);[n('arpa',t+j*d/6,voz(a,62,4)[(0,1,2,3,2,1)[j]],.6,54) for j in range(6)]
    n('timbal',44.93,38,1.2,84)
    # ¿y la basura?: se corta y queda en puntas de pie
    for j,x in enumerate((50,49,48,47,46,45)):n('pizz',55.45+j*.3,x,.2,66+j*2);n('fagot',55.45+j*.3,x-12,.2,54)
    # las Pequeñas Hordas: marcha
    BP=.27;t0=57.62;k=int((70.3-t0)/(BP*4));MAR=[[(0,74,1),(1,74,.5),(1.5,76,.5),(2,78,1),(3,81,1)],[(0,79,1),(1,78,.5),(1.5,76,.5),(2,74,2)],[(0,76,1),(1,76,.5),(1.5,78,.5),(2,79,1),(3,83,1)],[(0,81,1),(1,79,.5),(1.5,76,.5),(2,74,2)]];q=(70.3-t0)/(k*4)
    for i in range(k):
        t=t0+i*q*4;a=['D','G','A','D'][i%4];v=66 if t<63.7 else 80
        for j in(0,2):n('tuba',t+j*q,AC[a][0] if j==0 else AC[a][0]+(7 if AC[a][0]<40 else -5),q*.8,v);K(t+j*q,36,v)
        for j in(1,3):[n('pizz',t+j*q,x,.15,v-10) for x in voz(a,62,3)];K(t+j*q,38,v-14)
        [K(t+(j+.5)*q,38,v-34) for j in(0,1,2)];[K(t+(3.5+z*.25)*q,38,v-26) for z in(0,1)];[n('piccolo',t+j*q,x+12,l*q*.85,v-2) for j,x,l in MAR[i%4]]
        if t>=63.7:[n('trompeta',t+j*q,x-12+(0),l*q*.8,v-8) for j,x,l in MAR[i%4]];i%4==0 and K(t,49,60)
    # la idea: se tensa y se abre
    for t,d,i,k in compases('idea',B):
        a=['Bm','Gm','A7','D','G'][min(4,i)] if k<=5 else ['Bm','G','A7','D','G','D'][i];v=[54,62,76,84,80,78][min(i,5)];[n('cuerdas',t,x,d*1.04,v,.01) for x in voz(a,57,4)];n('bajo',t,AC[a][0],d,v)
        if t<74.4:n('cello',t,cerca(a,57),d,v);[n('pizz2',t+j*d/6,voz(a,50,3)[j%3],.2,v-8) for j in range(6)]
        else:tema('flauta',t,d,[4,5,7][min(2,i-3)] if i>=3 else 4,82);tema('violin',t,d,[4,5,7][min(2,i-3)] if i>=3 else 4,76,-12);aire(t,d,68,2);[n('coro',t,x,d,60,.01) for x in voz(a,69,3)];vals(t,d,a,70)
    sube(73.3,74.6,.18);sub(74.6,.35);aleteo(76.9,58)
    for t,d,i,k in compases('monedas',B):a=['Em','A7','D','G','Em','A7'][i%6];vals(t,d,a,62,'pizz2',62);aire(t,d,50);[n('campanas',t+j*d/6,voz(a,81,3)[z],.4,56) for j,z in((0,0),(1,1),(3,2),(4,1))];i%2 and n('clar',t,cerca(a,71),d*.6,58)
    for t,d,i,k in compases('garantia',B):a=['Bm','G','A7'][i%3];v=52+i*10;[n('cuerdas',t,x,d*1.04,v,.01) for x in voz(a,57,4)];n('bajo',t,AC[a][0],d,v);[n('piano',t+j*d/6,voz(a,62,4)[(0,1,2,3,2,1)[j]],.6,v) for j in range(6)];n('trompa',t,cerca(a,62),d,v-4)
    for t,d,i,k in compases('mujeres',B*1.1):
        a=['G','A7','D'][min(2,i)];v=60+i*10;[n('cuerdas',t,x,d*1.04,v,.01) for x in voz(a,57,4)];n('bajo',t,AC[a][0],d,v+4);n('timbal',t,AC[a][0],.8,v);[n('arpa',t+j*d/12,voz(a,62,6)[(0,1,2,3,4,5,4,3,2,1,2,3)[j]],.5,v-6) for j in range(12)]
        i>=1 and (tema('violin',t,d,[6,4][min(1,i-1)],v+6),n('trompa',t,cerca(a,62),d,v),[n('coro',t,x,d,v-6,.01) for x in voz(a,69,3)])
    # no tanto
    n('celesta',95.9,86,1,56);n('celesta',96.4,85,1,54);n('celesta',96.9,81,1,50);[n('cuerdas',95.8,x,2,44) for x in(57,62,66)];sub(97.9,.4);n('timbal',97.9,38,1.6,90);[n('cuerdas',97.9,x,1.2,66) for x in(50,56,59,65)]
    for j in range(6):K(98.9+j*.36,76 if j%2 else 77,64,'reloj');n('pizz',98.9+j*.36,(50,51)[j%2],.2,60)
    # mar de limonada: vals torcido de feria
    for t,d,i,k in compases('limonada',1.25):a=['D','Ab','A7'][i%3];vals(t,d,a,64,'acordeon',62);aire(t,d,54);[n('clar',t+j*d/6,x,.3,68) for j,x in [((0,78),(1,79),(2,78),(4,74)),((0,75),(1,77),(2,75),(4,72)),((0,73),(2,76),(3,75),(4,73))][i%3]];n('fagot',t,AC[a][0],.3,60)
    # (silencio) … el sueño que no vio
    for t,d,i,k in compases('fracaso',1.66):a=['Dm','Bb','Gm','A'][i%4];[n('piano',t+j*d/6,voz(a,57,4)[(0,1,2,3,2,1)[j]],.45,50-(j>0)*8) for j in range(6)];n('piano',t,AC[a][0],d,46);n('cello',t,[69,65,62,61][i%4],d*1.02,58);i>1 and [n('cuerdas',t,x,d*1.03,38,.01) for x in voz(a,57,2)]
    for t,d,i,k in compases('francia',B):a=['Bb','C','D','G','D'][i%5];v=56+i*7;vals(t,d,a,v);aire(t,d,v-8,1+(i>1));[n('cuerdas',t,x,d*1.04,v-8,.01) for x in voz(a,57,3)];i>1 and tema('violin',t,d,[4,5,7][min(2,i-2)],v,-12);n('trompa',t,cerca(a,62),d,v-12)
    for t,d,i,k in compases('pregunta',B):a=(ARM[:4] if k==5 else ARM[:k-1])[i] if i<k-1 else 'A7';vals(t,d,a,68);aire(t,d,60,2);tema('flauta',t,d,i if i<k-1 else 6,76);tema('celesta',t,d,i if i<k-1 else 6,60);[n('cuerdas',t,x,d*1.03,50,.01) for x in voz(a,62,3)]
    corre('arpa',129.95,130.4,(62,66,69,74,78,81,86,90),54,84);[n(p,130.4,x,1.9,76) for p,q in(('cuerdas',(50,57,62,66)),('flauta',(86,)),('trompa',(62,)),('bajo',(38,))) for x in q];n('timbal',130.4,38,1.4,80);aleteo(130.75,58);n('celesta',131.5,98,1.2,50)
pieza()
cola=cola.split('# silencio después del corte')[0].replace("if CUAL=='a'","if 1").replace("('bajo','grave','taiko','timbal','bat')","('bajo','timbal','bat','tuba','piano')")
exec(cola)
q=np.ones(N);a,b,c=int(104.95*SR),int(105.6*SR),int(109.15*SR);q[a:b]=np.linspace(1,0,b-a)**1.5;q[b:c]=0;mez*=q[:,None]
e=int(.8*SR);mez[-e:]*=(np.linspace(1,0,e)**1.3)[:,None];mez=filt(mez,28);mez/=np.abs(mez).max()/.9
w=wave.open(TMP+'/f_mez.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mez*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',TMP+'/f_mez.wav','-af','acompressor=threshold=-20dB:ratio=2.2:attack=25:release=220:makeup=3dB,equalizer=f=300:t=q:w=1:g=-1.5,equalizer=f=2600:t=o:w=1.8:g=4,treble=g=5:f=4200:w=.6,loudnorm=I=-16:TP=-1.5:LRA=14,aresample=48000',OUT],check=True)
