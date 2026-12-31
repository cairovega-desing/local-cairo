"""Tres músicas originales para el reel de Utopía, con instrumentos reales (banco de sonidos MuseScore_General, licencia MIT).
uso: python3 musica.py a|b|c carpeta_temporal salida.wav     (necesita: apt install fluidsynth musescore-general-soundfont, pip install mido numpy scipy)
Los cambios de clima siguen las partes del video; después de «le cortaron la cabeza» hay silencio."""
import sys,os,subprocess,wave,random,numpy as np,mido
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import butter,sosfilt,fftconvolve
CUAL,TMP,OUT=sys.argv[1:4];os.makedirs(TMP,exist_ok=True);SR=48000;FIN=133.2;N=int(SR*FIN);random.seed(4);rng=np.random.default_rng(4)
SF='/usr/share/sounds/sf3/MuseScore_General.sf3'
# (nombre, desde, hasta): las partes del video
SEC=dict(gancho=(0,11.31),utopia=(11.31,12.3),isla=(12.3,39.85),oro=(39.85,56.14),idea=(56.14,67.6),ingl=(67.6,93.58),sombra=(93.58,105.12),pista=(105.12,117.19),rey=(117.19,123.65),final=(124.45,131.6))
CORTE=123.65
P={}  # pista -> [(t,nota,dur,vel)]
CFG={} # pista -> (programa,canal9?,ganancia,paneo,reverb,[filtro])
EXP={} # pista -> [(t,valor)] volumen expresivo 0..127
def n(p,t,nota,d,v=80,h=.007):
    if nota is None:return
    if t<CORTE<t+d:d=max(.05,CORTE-t)
    P.setdefault(p,[]).append((max(0,t+random.gauss(0,h)),int(nota),d,int(np.clip(v+random.gauss(0,4),8,127))))
def exp(p,t0,v0,t1,v1,k=24):EXP.setdefault(p,[]).extend((t0+(t1-t0)*i/k,v0+(v1-v0)*i/k) for i in range(k+1))
def compases(s,obj):
    a,b=SEC[s];k=max(1,round((b-a)/obj));d=(b-a)/k;return[(a+i*d,d,i,k) for i in range(k)]
AC={'Dm':(38,(0,3,7)),'D':(38,(0,4,7)),'A':(33,(0,4,7)),'Am':(33,(0,3,7)),'C':(36,(0,4,7)),'F':(41,(0,4,7)),'Bb':(34,(0,4,7)),'Gm':(43,(0,3,7)),'G':(43,(0,4,7)),'Eb':(39,(0,4,7)),'C#o':(37,(0,3,6)),'E':(40,(0,4,7)),'Asus':(33,(0,5,7)),'Dsus':(38,(0,5,7))}
def voz(ac,piso,k=3):  # notas del acorde desde 'piso' hacia arriba
    r,iv=AC[ac];o=[];m=piso
    while len(o)<k:
        if (m-r)%12 in iv:o.append(m)
        m+=1
    return o
def cerca(ac,q): # nota del acorde más cercana
    r,iv=AC[ac];return min(range(q-6,q+7),key=lambda m:((m-r)%12 not in iv,abs(m-q)))
HITS=[2.98,16.1,24.2,38.9,50.7,60.3,71.64,83.06,89.0,92.3,96.46,104.45,115.9,121.65]
FXN=np.zeros((N,2))
def suma(x,t,g=1.,pan=0.):
    i=int(t*SR);x=x[-i:] if i<0 else x;i=max(i,0);k=min(len(x),N-i)
    if k>0:FXN[i:i+k,0]+=x[:k]*g*np.sqrt((1-pan)/2);FXN[i:i+k,1]+=x[:k]*g*np.sqrt((1+pan)/2)
def filt(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi:x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x,axis=0)
    return x
def sub(t,g=.5,f=42,d=1.8):s=np.arange(int(d*SR))/SR;suma(np.sin(2*np.pi*(f*s+30*(1-np.exp(-s*25))/25))*np.exp(-s*2.6)*np.clip(s/.003,0,1),t,g)
def sube(t0,t1,g=.2):  # aire que crece hasta un golpe
    k=int((t1-t0)*SR);r=np.linspace(0,1,k);x=filt(rng.standard_normal(k),500,7000)*r**3;x[-400:]*=np.linspace(1,0,400);suma(x,t0,g*.6,-.3);suma(np.roll(x,900),t0,g*.6,.3)

def cine():
    """A. Folía oscura: cuerdas, arpa, coro y tambores en 3/4"""
    CFG.update(arpa=(46,0,.95,-.25,.35),laud=(24,0,.75,.3,.3),cello=(42,0,.75,.12,.4),cuerdas=(49,0,.72,0,.45),grave=(43,0,.8,0,.3),violin=(48,0,.5,-.1,.5),spicc=(45,0,.7,.2,.3),coro=(52,0,.55,0,.6),taiko=(116,0,1.15,0,.35),timbal=(47,0,.9,0,.4),clave=(6,0,.34,.35,.35),campana=(14,0,.4,-.3,.6),trompa=(60,0,.5,-.2,.5),flauta=(74,0,.5,.25,.5),celesta=(8,0,.5,.3,.5))
    FOL=['Dm','A','Dm','C','F','C','Dm','A','Dm','A','Dm','C','F','C','A','Dm'];TOP=[74,73,74,76,77,76,74,73,74,73,74,76,77,76,73,74]
    O=1.8
    def arpa(t,d,ac,v,p='arpa',o=50):
        q=voz(ac,o,4);
        for j,x in enumerate([q[0],q[1],q[2],q[3],q[2],q[1]]):n(p,t+j*d/6,x,min(d*.5,d*(6-j)/6),v-(0 if j==0 else 10))
    def base(t,d,ac,v,p='cuerdas'):
        for x in voz(ac,50,3):n(p,t,x,d*1.05,v,.01)
        n('grave',t,AC[ac][0],d*1.02,v,.01)
    def folia(p,t,d,i,v,tr=0):  # melodía: negra + negra con puntillo + corchea
        m=TOP[i%16]+tr;n(p,t,m,d/3*.95,v-6);n(p,t+d/3,m,d/2*.98,v);n(p,t+d*5/6,m+(2 if TOP[(i+1)%16]>TOP[i%16] else -1 if m%12==2 else 1),d/6,v-12)
    CFG['sonaja']=(0,1,.42,.3,.25)
    def tamb(t,d,v,f=1):
        if f>1:[n('sonaja',t+j*d/6,(70 if j%3 else 82),.15,v-12-(8 if j%2 else 0),.004) for j in range(6)]
        n('taiko',t,48,1,v)
        if f>1:n('taiko',t+d*2/3,50,.6,v-22)
        if f>2:n('taiko',t+d/3,48,.6,v-26);n('taiko',t+d*5/6,53,.4,v-24)
    for t,d,i,k in compases('gancho',O):
        a=FOL[i%8];arpa(t,d,a,66+i*2);tamb(t,d,58+i*4,1+(i>2));n('grave',t,AC[a][0],d,60+i*4)
        for j in range(6):n('spicc',t+j*d/6,voz(a,62,3)[(0,1,2,1,0,1)[j]],.2,44+i*3+(8 if j==0 else 0))
    sube(10.2,11.31);sub(11.31,.55)
    for x in(38,45,50,54,57,62,66,69,74):n('cuerdas' if x>45 else 'grave',11.31,x,2.2,92);n('coro',11.31,x if x>54 else x+12,2.2,80)
    n('timbal',11.31,38,1.5,105);n('campana',11.31,74,3,80)
    for t,d,i,k in compases('isla',O):
        a=FOL[i%16];arpa(t,d,a,64,'laud',50);i>=2 and arpa(t,d,a,48,'arpa',62);base(t,d,a,46 if i<8 else 56);i>=4 and tamb(t,d,60,1 if i<8 else 2)
        if i in range(4,8) or i>=12:folia('flauta',t,d,i,62)
        if i>=8:folia('cello',t,d,i,62,-24)
    for t,d,i,k in compases('oro',O):
        a=FOL[i%8];arpa(t,d,a,66,'clave',62);n('grave',t,AC[a][0],d*.5,58);[n('spicc',t+j*d/3,x,.2,56) for j in(1,2) for x in voz(a,62,2)];folia('celesta',t,d,i,58,12)
        i>=4 and tamb(t,d,58,2)
        if i>=4:base(t,d,a,44)
    for t,d,i,k in compases('idea',O):
        a=['Dm','Bb','F','C','Bb','C','D','D'][min(7,i+8-k)];v=58+i*7;base(t,d,a,v);arpa(t,d,a,v+4);arpa(t,d,a,v-10,'arpa',74);tamb(t,d,v+14,3);[n('coro',t,x,d*1.05,v-4,.01) for x in voz(a,62,3)];folia('violin',t,d,0,v) if 0 else n('violin',t,cerca(a,77),d*1.05,v);n('trompa',t,cerca(a,57),d,v-6)
    sube(58.6,60.3,.16);sub(60.3,.4)
    for t,d,i,k in compases('ingl',O):
        a=['Dm','Dm','Bb','A','Gm','Dm','A','A'][i%8];v=50+(i>=7)*8;base(t,d,a,v);tamb(t,d,76 if i%2==0 else 60,1 if i<6 else 2)
        for j in range(6):n('spicc',t+j*d/6,voz(a,50,3)[0]+(1 if j==4 and a!='Bb' else 0),.18,50+(12 if j in(0,3) else 0))
        if i>=2:n('cello',t,cerca(a,57 if i%2 else 62),d*1.02,60)
        if i>=8:[n('coro',t,x,d*1.05,48,.01) for x in voz(a,57,2)]
    sube(81.6,83.06,.2);sub(83.06,.6);n('timbal',83.06,38,2,112);n('campana',83.06,62,4,96)
    for t,d,i,k in compases('sombra',O*1.02):
        a=['Dm','Eb','Dm','A'][i%4];[n('coro',t,x,d*1.1,50,.01) for x in voz(a,50,2)];n('grave',t,38,d*1.05,58);n('taiko',t,48,1,66);n('taiko',t+d/6,48,1,46);i%2 and n('arpa',t+d/3,voz(a,74,1)[0],1.5,50)
    sub(96.46,.4)
    for t,d,i,k in compases('pista',O):
        a=['Dm','Am','Bb','F','Gm','Dm','A'][i%7];arpa(t,d,a,56,'celesta',74);arpa(t,d,a,50,'arpa',62);[n('cuerdas',t,x,d*1.05,40,.01) for x in voz(a,57,2)];i>=3 and n('flauta',t,cerca(a,76),d*1.02,54);n('grave',t,AC[a][0],d,44)
    for t,d,i,k in compases('rey',O*.9):
        a=['Dm','Bb','Gm','A'][min(3,i)];v=70+i*11;base(t,d,a,v);tamb(t,d,v+16,3);[n('coro',t,x,d*1.05,v-4,.01) for x in voz(a,62,3)];[n('spicc',t+j*d/12,voz(a,62,3)[j%3],.12,v-8+j) for j in range(12)];n('trompa',t,cerca(a,53),d,v)
    sube(122.1,CORTE,.3);sub(CORTE,.75,36,.8)
    for t,d,i,k in compases('final',O):
        a=['Bb','F','C','D'][i];v=54+i*8;base(t,d if i<3 else 1.6,a,v);arpa(t,d,a,60+i*4);i<3 and arpa(t,d,a,46,'celesta',74);n('flauta',t,cerca(a,[77,77,76,78][i]),d if i<3 else 1.7,62);i and tamb(t,d,58+i*4)
    n('campana',129.8,74,3,62);[n('arpa',129.8+j*.07,x,3,66) for j,x in enumerate((50,57,62,66,69,74,78,81))]
def intriga():
    """B. Intriga juguetona: pizzicato, contrabajo, clarinete, clave y chasquidos en 4/4"""
    CFG.update(pizz=(45,0,.95,-.2,.22),pizz2=(45,0,.7,.3,.25),bajo=(32,0,1.05,0,.08),clar=(71,0,.6,.2,.3),fagot=(70,0,.7,-.15,.25),clave=(6,0,.3,.35,.25),marimba=(12,0,.75,.25,.2),bat=(0,1,.62,0,.12),cuerdas=(48,0,.42,0,.4),celesta=(8,0,.55,-.3,.4),trem=(44,0,.5,0,.4),timbal=(47,0,.8,0,.35),vibra=(11,0,.55,.2,.35))
    O=60/112*4
    K=lambda t,x,v:n('bat',t,x,.2,v,.004)
    def ritmo(t,d,i,niv,v=70):  # 1 = escobillas, 2 = + chasquidos, 3 = completo
        c=d/8;sw=c*.14
        for j in range(8):K(t+j*c+(sw if j%2 else 0),42 if niv>1 else 70,v-26+(8 if j%4==2 else 0))
        if niv>=2:
            for j in(2,6):K(t+j*c,39,v-14);K(t+j*c,37,v)
        if niv>=3:
            for j in(0,3,4):K(t+j*c+(sw if j%2 else 0),36,v+12)
            i%4==3 and [K(t+(6+j*.5)*c,41-0*j,v-4+j*6) for j in range(1,4)]
    def bajo(t,d,a,v=82,mod=0):
        c=d/8;r=AC[a][0];q=r+7;sw=c*.14
        for j,x in([(0,r),(3,r),(4,q-12 if q>45 else q),(6,r+12 if r<36 else r)] if mod==0 else [(0,r),(4,r)]):n('bajo',t+j*c+(sw if j%2 else 0),x,c*1.4,v-(j>0)*8,.004)
    def contra(t,d,a,v=62,p='pizz',o=57):
        c=d/8;[n(p,t+j*c,x,.25,v) for j in(1,3,5,7) for x in voz(a,o,2)]
    # tema de 4 compases (corchea, nota, largo)
    TEMA=[[(0,69,1),(1,72,1),(2,74,2),(5,72,1),(6,69,2)],[(0,71,2),(2,67,1),(3,69,1),(4,71,3)],[(0,72,1),(1,71,1),(2,69,2),(5,65,1),(6,69,2)],[(0,67,1),(1,65,1),(2,64,2),(4,61,2),(6,64,1),(7,69,1)]];ACT=['Dm','G','Dm','A']
    def tema(p,t,d,i,v,tr=0,sw=.14):
        c=d/8;[n(p,t+j*c+(sw*c if j%2 else 0),x+tr,l*c*.8,v) for j,x,l in TEMA[i%4]]
    for t,d,i,k in compases('gancho',O):
        a=ACT[i%4];bajo(t,d,a,78);i and contra(t,d,a,58);tema('pizz2',t,d,i,74);ritmo(t,d,i,1 if i<2 else 2)
    [n(p,11.31,x,.9,96) for p,x in(('pizz',50),('pizz',57),('pizz',62),('pizz2',66),('pizz2',69),('pizz2',74),('bajo',38),('celesta',86),('celesta',90),('celesta',81))];K(11.31,49,74);K(11.31,36,100);sub(11.31,.3)
    for t,d,i,k in compases('isla',O):
        a=ACT[i%4] if i%8<4 else ['F','C','Dm','A'][i%4];bajo(t,d,a);contra(t,d,a);ritmo(t,d,i,2 if i<4 else 3)
        if i%8<4:tema('clar' if i<8 else 'pizz2',t,d,i,66);i>=8 and tema('fagot',t,d,i,56,-12)
        else:c=d/8;[n('marimba',t+j*c,voz(a,69,4)[(0,2,1,3,2,1,0,2)[j]],.3,60-(j%2)*8) for j in range(8)]
    for t,d,i,k in compases('oro',O):
        a=['G','C','Am','D'][i%4];bajo(t,d,a,80);contra(t,d,a,56,'clave',62);ritmo(t,d,i,3,66);c=d/8;[n('celesta',t+j*c,voz(a,81,3)[s],.4,66) for j,s in((0,0),(2,1),(3,2),(5,1),(6,0))];i%2 and n('clar',t,cerca(a,71),d*.5,58)
    for t,d,i,k in compases('idea',O):
        a=['Dm','F','Bb','C','D'][min(4,i)];v=60+i*6;bajo(t,d,a,86);ritmo(t,d,i,3,68+i*3);[n('cuerdas',t,x,d*1.03,v,.01) for x in voz(a,62,3)];c=d/8;[n('pizz2',t+j*c,voz(a,69,4)[(0,1,2,3,2,1,2,3)[j]],.25,v) for j in range(8)];contra(t,d,a,v-4)
    sube(59.2,60.3,.1);K(60.3,49,70)
    for t,d,i,k in compases('ingl',O):
        a=['Dm','C#o','Dm','A','Gm','Dm','E','A'][i%8];bajo(t,d,a,80,1);ritmo(t,d,i,1 if i<4 else 2,62);c=d/8;r=voz(a,50,3);[n('pizz',t+j*c,r[s],.2,66) for j,s in((0,0),(3,1),(6,2))]
        [n('trem',t,x,d*1.03,34+i,.01) for x in voz(a,57,2)];i%2==0 and [n('fagot',t+j*c,x,c*l,64) for j,x,l in((0,cerca(a,50),2),(2,cerca(a,50)+1,1),(3,cerca(a,50),3))]
    sube(82.2,83.06,.14);sub(83.06,.5);n('timbal',83.06,38,2,108)
    for t,d,i,k in compases('sombra',O):
        a=['Dm','Eb','Dm','A','Dm'][i%5];c=d/8;n('bajo',t,AC[a][0],d*.6,78);n('bajo',t+c*3.5,AC[a][0],c,62);[K(t+j*c*2,70,40) for j in range(4)];n('clar',t+c*4,cerca(a,57),c*3,54);[n('trem',t,x,d*1.03,34,.01) for x in voz(a,50,2)]
    for t,d,i,k in compases('pista',O):
        a=['Dm','Bb','F','A','Dm','A'][i%6];c=d/8;[n('vibra',t+j*c,voz(a,69,4)[s],c*3,60) for j,s in((0,0),(1,2),(3,3),(6,1))];bajo(t,d,a,70,1);[K(t+j*c,37 if j in(2,6) else 42,42) for j in range(8)];i>1 and contra(t,d,a,48,'pizz',62)
    for t,d,i,k in compases('rey',O/2):
        a=['Dm','C','Bb','Gm','E','A'][min(5,i)];v=66+i*7;c=d/4;[n('pizz',t+j*c,x,.2,v) for j in range(4) for x in voz(a,57,2)];[n('bajo',t+j*c*2,AC[a][0],.3,v+10) for j in(0,1)];K(t,36,v+14);K(t+2*c,37,v);[K(t+j*c,42,v-20) for j in range(4)];[n('trem',t,x,d*1.03,v-14,.01) for x in voz(a,62,3)]
    sube(122.4,CORTE,.18);sub(CORTE,.55,38,.7)
    for t,d,i,k in compases('final',O):
        a=['Bb','C','D'][min(2,i)];tema('pizz2',t,d,i,66,1 if 0 else 0) if 0 else None;c=d/8;[n('marimba',t+j*c,voz(a,69,4)[(0,1,2,3,2,1,2,3)[j]],.3,62) for j in range(8)];bajo(t,d,a,82);contra(t,d,a,58);ritmo(t,d,i,2+(i>0),64);[n('cuerdas',t,x,d,46,.01) for x in voz(a,62,3)]
    [n(p,131.6,x,1.2,92,.002) for p,x in(('pizz',50),('pizz',57),('pizz2',62),('pizz2',66),('pizz2',74),('bajo',38),('celesta',86))];K(131.6,36,96)
def laud():
    """C. Laúd moderno: guitarra de laúd, flauta dulce y ritmo urbano lento"""
    CFG.update(laud=(24,0,1.1,-.15,.25),laud2=(24,0,.6,.45,.35),bajo=(38,0,.62,0,.03),flauta=(74,0,.62,.2,.45),bat=(0,1,.85,0,.1),piano=(4,0,.5,.15,.3),pad=(89,0,.4,0,.4),cuerdas=(49,0,.5,0,.45),coro=(52,0,.45,0,.55),arpa=(46,0,.55,.35,.45),cello=(42,0,.65,-.1,.4))
    O=60/88*4;PR=['Dm','Bb','F','C'];ALT=['Gm','Dm','Bb','A']
    K=lambda t,x,v:n('bat',t,x,.2,v,.004)
    def bat(t,d,i,niv,v=78):
        s=d/16
        if niv>=1:[K(t+j*s+(.12*s if j%4==2 else 0),42,v-30+(10 if j%4==0 else 0)) for j in range(0,16,2)]
        if niv>=2:
            [K(t+j*s,36,v+14) for j in((0,7,10) if i%2==0 else (0,3,10))];[K(t+j*s,x,v+y) for j in(4,12) for x,y in((38,-8),(39,-16))]
        if niv>=3:[K(t+j*s,42,v-36) for j in(3,11,13)];i%4==3 and K(t+14*s,46,v-24)
        for j in((0,7,10) if i%2==0 else (0,3,10)):niv>=2 and suma(np.sin(2*np.pi*(46*(q:=np.arange(int(.45*SR))/SR)+20*(1-np.exp(-q*45))/45))*np.exp(-q*8),t+j*s,.34)
    def rasg(t,d,a,v=74,p='laud',o=50,pat=(0,2,3,1,2,3,1,2)):  # arpegio de laúd
        q=voz(a,o,4);r=AC[a][0]+12;n(p,t,r if r>=40 else r+12,d*.9,v+4);[n(p,t+j*d/8+(.1*d/8 if j%2 else 0),q[s],min(d*.35,d*(8-j)/8-.02),v-(6 if j%2 else 0)) for j,s in enumerate(pat)]
    def bajo(t,d,a,i,v=84):
        s=d/16;r=AC[a][0];r=r if r<40 else r-12;[n('bajo',t+j*s,x,l*s,v,.003) for j,x,l in((0,r,5),(7,r,2),(10,r+7 if r<34 else r,4))]
    ME=[[(0,74,3),(3,76,1),(4,77,3)],[(0,74,2),(2,72,2),(4,70,4)],[(0,69,3),(3,72,1),(4,77,2),(6,76,2)],[(0,76,5)],[(0,74,3),(3,76,1),(4,77,2),(6,79,2)],[(0,82,3),(3,77,1),(4,74,4)],[(0,72,2),(2,74,2),(4,72,2),(6,69,2)],[(0,67,5)]]
    def mel(p,t,d,i,v,tr=0):c=d/8;[n(p,t+j*c,x+tr,l*c*.95,v) for j,x,l in ME[i%8]]
    for t,d,i,k in compases('gancho',O):
        a=PR[i%4];rasg(t,d,a,80);i>=1 and bat(t,d,i,1);i>=2 and bajo(t,d,a,i,70);i>=2 and mel('flauta',t,d,i,60)
    sube(10.4,11.31,.12);sub(11.31,.45,40);[n('laud',11.31+j*.018,x,2,96,.002) for j,x in enumerate((38,45,50,57,62,66))];[n('cuerdas',11.31,x,1.6,66) for x in(50,57,62,66)]
    for t,d,i,k in compases('isla',O):
        a=PR[i%4] if i%8<4 or 1 else ALT[i%4];rasg(t,d,a,76);bajo(t,d,a,i);bat(t,d,i,2 if i<4 else 3);i>=4 and mel('flauta',t,d,i,60);i>=6 and rasg(t,d,a,46,'laud2',62,(3,1,2,0,3,2,1,2));[n('pad',t,x,d*1.03,44,.01) for x in voz(a,57,3)]
    for t,d,i,k in compases('oro',O):
        a=['F','C','Gm','Bb','F','A'][i%6];rasg(t,d,a,76,'laud',57);bajo(t,d,a,i,80);bat(t,d,i,3,74);c=d/8;[n('arpa',t+j*c,voz(a,77,3)[s],.8,58) for j,s in((1,2),(3,1),(4,2),(6,0))];[n('piano',t+c*j,x,c*2,46) for j in(2,6) for x in voz(a,62,3)]
    for t,d,i,k in compases('idea',O):
        a=['Dm','Bb','C','D'][min(3,i)];v=62+i*7;rasg(t,d,a,v+14);rasg(t,d,a,v-8,'laud2',69);bajo(t,d,a,i,88);bat(t,d,i,3,80);[n('cuerdas',t,x,d*1.03,v,.01) for x in voz(a,62,3)];[n('coro',t,x,d*1.03,v-6,.01) for x in voz(a,62,3)];mel('flauta',t,d,i+4,v+4) if i<2 else n('flauta',t,cerca(a,78),d*.8,v)
    sube(59.,60.3,.12)
    for t,d,i,k in compases('ingl',O):
        a=['Dm','Bb','Gm','A'][i%4];rasg(t,d,a,70,'laud',50,(0,1,2,1,3,1,2,1));bajo(t,d,a,i,86);bat(t,d,i,1 if i<2 else 2,76);[n('cuerdas',t,x,d*1.03,48,.01) for x in voz(a,50,3)];i>=1 and n('cello',t,cerca(a,62 if i%2 else 57),d*.98,62)
    sube(81.8,83.06,.18);sub(83.06,.6,40)
    for t,d,i,k in compases('sombra',O):
        a=['Dm','Eb','Dm','A'][i%4];c=d/8;[n('laud',t+j*c,x,c*3,64) for j,x in((0,38),(3,voz(a,57,1)[0]),(6,voz(a,62,1)[0]))];[n('pad',t,x,d*1.03,50,.01) for x in voz(a,50,3)];K(t,36,80);K(t+c*.8,36,60);bat(t,d,i,0)
    for t,d,i,k in compases('pista',O):
        a=['Dm','Bb','F','A'][i%4];rasg(t,d,a,64,'laud',57);rasg(t,d,a,44,'laud2',74,(3,2,1,2,3,1,0,1));bat(t,d,i,1,66);i>=2 and bajo(t,d,a,i,72);n('flauta',t+d/2,cerca(a,77),d*.45,54)
    for t,d,i,k in compases('rey',O/2):
        a=['Dm','C','Bb','A','A'][min(4,i)];v=74+i*8;c=d/4;[n('laud',t+j*c/2,voz(a,50,3)[(0,2,1,2)[j%4]],c,v-(j%2)*8) for j in range(8)];n('bajo',t,AC[a][0]-(12 if AC[a][0]>40 else 0),d*.9,v+8);K(t,36,v+14);K(t+2*c,38,v+2);[K(t+j*c/2,42,v-34) for j in range(8)];[n('cuerdas',t,x,d*1.03,v-12,.01) for x in voz(a,57,3)];[n('coro',t,x,d*1.03,v-18,.01) for x in voz(a,62,3)]
    sube(122.3,CORTE,.2);sub(CORTE,.65,38,.8)
    for t,d,i,k in compases('final',O):
        a=['Bb','C','D'][min(2,i)];rasg(t,d,a,74);bajo(t,d,a,i,80);bat(t,d,i,1+(i>0)*2,72);[n('cuerdas',t,x,d*1.03,52,.01) for x in voz(a,62,3)];n('flauta',t,cerca(a,[77,79,78][min(2,i)]),d*.9,62)
    [n('laud',131.6+j*.025,x,1.5,86,.002) for j,x in enumerate((38,45,50,57,62,66,74))]
{'a':cine,'b':intriga,'c':laud}[CUAL]()
def toca(p):
    pr,bat,g,pan,rev=CFG[p];m=mido.MidiFile(ticks_per_beat=1000);tr=mido.MidiTrack();m.tracks.append(tr);ch=9 if bat else 0
    ev=[(0,0,mido.MetaMessage('set_tempo',tempo=1000000)),(0,1,mido.Message('program_change',program=pr,channel=ch))]
    sig={};L=[]   # si la misma nota se repite, la anterior termina justo antes (si no, su final apaga a la nueva)
    for t,q,d,v in sorted(P[p],reverse=True):d=min(d,sig[q]-t-.012) if q in sig else d;sig[q]=t;d>.02 and L.append((t,q,d,v))
    for t,q,d,v in L:ev+=[(int(t*1000),3,mido.Message('note_on',note=q,velocity=v,channel=ch)),(int((t+d)*1000),2,mido.Message('note_off',note=q,channel=ch))]
    ev.append((int((FIN+1)*1000),4,mido.Message('control_change',control=1,value=0,channel=ch)));ev.sort(key=lambda e:(e[0],e[1]));u=0
    for t,_,e in ev:tr.append(e.copy(time=t-u));u=t
    f=f'{TMP}/{CUAL}_{p}';m.save(f+'.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.6','-r',str(SR),'-F',f+'.wav',SF,f+'.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    w=wave.open(f+'.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2)[:N]/32768.;y=np.zeros((N,2));y[:len(x)]=x
    os.remove(f+'.wav');return p,y
def ir(d,hi,s):
    r=np.random.default_rng(s);k=int(d*SR);t=np.arange(k)/SR;x=np.stack([filt(r.standard_normal(k),220,hi) for _ in(0,1)],1)*np.exp(-t*6.9/d)[:,None];x[:int(.018*SR)]=0;return x/np.sqrt((x**2).sum(0))
sala=ir(2.6 if CUAL=='a' else 1.5,6500,1)
seco=np.zeros((N,2));env=np.zeros((N,2))
with ThreadPoolExecutor(4) as ex:
    for p,y in ex.map(toca,P):
        _,bat,g,pan,rev=CFG[p];r=np.sqrt((y[np.abs(y).max(1)>.003]**2).mean()) if y.any() else 1
        y=y*g*(.05/max(r,1e-4));l=np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414;y=y*l
        if p=='sonaja' or p not in('bajo','grave','taiko','timbal','bat'):y=filt(y,110)
        seco+=y;env+=y*rev;print(p,len(P[p]),round(float(r),4),flush=True)
seco+=FXN*.5;env+=FXN*.12
mez=seco+.55*np.stack([fftconvolve(env[:,c],sala[:,c])[:N] for c in(0,1)],1)
# silencio después del corte
a,b=int((CORTE+.55)*SR),int(124.42*SR);q=np.ones(N);i0=int((CORTE+.12)*SR);q[i0:a]=np.linspace(1,.0,a-i0)**1.5;q[a:b]=0;mez*=q[:,None]
e=int(.9*SR);mez[-e:]*=(np.linspace(1,0,e)**1.3)[:,None]
mez=filt(mez,28);mez/=np.abs(mez).max()/.9
w=wave.open(TMP+f'/{CUAL}_mez.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mez*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',TMP+f'/{CUAL}_mez.wav','-af','acompressor=threshold=-20dB:ratio=2.2:attack=25:release=220:makeup=3dB,equalizer=f=300:t=q:w=1:g=-1.5,equalizer=f=75:t=q:w=1.2:g=-1.5,equalizer=f=2600:t=o:w=1.8:g=6,treble=g=8:f=4200:w=.6,loudnorm=I=-16:TP=-1.5:LRA=14,aresample=48000',OUT],check=True)
