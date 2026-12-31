"""Mezcla voz + música + efectos (todo sintetizado aquí) para los dos estilos."""
import numpy as np,wave,os,sys,json
from scipy.signal import butter,sosfilt,resample_poly
os.chdir(os.path.dirname(os.path.abspath(__file__)));SR=48000;N=SR*10;VOZ=sys.argv[1] if len(sys.argv)>1 else '';CFG=json.load(open('sinc.json'))[VOZ] if VOZ else None;EFECTOS=[];rng=np.random.default_rng(7);TAU=2*np.pi
def bp(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi:x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
T=lambda d:np.arange(int(d*SR))/SR
def pon(m,x,t,g=1.):
    if CFG and (any(m is e for e in EFECTOS) or t>=8.79):t=float(np.interp(t,[b for a,b in CFG['anclas']],[a for a,b in CFG['anclas']]))
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i);m[i:i+n]+=x[:n]*g
def hz(n):return 440*2**((n-69)/12)
def eco(x,w=.25,d=1.8):
    n=int(d*SR);ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*5/d);ir=bp(ir,200,5500);ir/=np.sqrt((ir**2).sum())
    L=len(x)+n;y=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L)[:len(x)];return x+w*y
def boom(f=48,d=1.6):t=T(d);return np.sin(TAU*(f*t+38*(1-np.exp(-t*22))/22))*np.exp(-t*3.2)+bp(rng.standard_normal(len(t)),None,900)*np.exp(-t*22)*.6
def whoosh(d,up=True,lo=300,hi=5000):
    t=T(d);n=rng.standard_normal(len(t));k=t/d;a=bp(n,lo,hi*.3);b=bp(n,hi*.3,hi);e=(k**2 if up else 1)*np.sin(np.pi*np.clip(k,0,1))**.7;return (a*(1-k)+b*k)*e
def papel(d=.22):t=T(d);n=bp(rng.standard_normal(len(t)),1400,9000);g=.4+.6*np.abs(np.interp(t,np.linspace(0,d,14),rng.random(14)));return n*g*np.sin(np.pi*t/d)**.6
def golpe():t=T(.35);return np.sin(TAU*(95*t+4*(1-np.exp(-t*40))))*np.exp(-t*17)+bp(rng.standard_normal(len(t)),500,5000)*np.exp(-t*65)*.7
def ding(f,d=.7):t=T(d);return sum(a*np.sin(TAU*f*r*t)*np.exp(-t*k) for r,a,k in[(1,1,7),(2.76,.6,10),(5.4,.35,15),(8.9,.2,24)])
def tick():t=T(.03);return bp(rng.standard_normal(len(t)),1800,8000)*np.exp(-t*190)
def pop():t=T(.12);return np.sin(TAU*(380*t+900*t*t*3))*np.exp(-t*32)
def tono(f,d,h=6,at=.4,det=.004):
    t=T(d);x=sum(np.sin(TAU*f*k*(1+s*det)*t+rng.random()*6)/k**1.5 for k in range(1,h) for s in(-1,0,1));return x/3*np.clip(t/at,0,1)*np.clip((d-t)/.5,0,1)
def pluck(f,d=.6,b=.5):
    p=int(SR/f);n=int(d*SR);buf=bp(rng.uniform(-1,1,p*3),None,6000)[-p:];o=np.zeros(n)
    for i in range(0,n,p):
        o[i:i+p]=buf[:min(p,n-i)];buf=.996*((1-b)*buf+b*np.roll(buf,1))
    return o*np.clip((n-np.arange(n))/2000,0,1)
def marimba(f,d=.45):t=T(d);return (np.sin(TAU*f*t)+.35*np.sin(TAU*f*3.93*t)*np.exp(-t*20))*np.exp(-t*8.5)
# voz
voz=np.zeros(N)
INI=CFG['inicio'] if CFG else [.05,3.05,6.5,8.95]
for i,t0 in enumerate(INI,1):
    w=wave.open(f"voz/{VOZ+'_' if VOZ else ''}{i}.wav");a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.;a=resample_poly(a,SR,w.getframerate()) if w.getframerate()!=SR else a.copy()
    a=bp(a,85)
    if not VOZ:a=a+.35*bp(a,2800,9000)
    e=np.sqrt(np.convolve(a*a,np.ones(960)/960,'same'))+1e-4;a=a*np.minimum(1.8,(.14/e)**.35);a/=np.sqrt((a[np.abs(a)>.02]**2).mean())
    f=int(.008*SR);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f);pon(voz,a*.15,t0)
def estilo1():
    m=np.zeros(N);fx=np.zeros(N);EFECTOS.append(fx)
    for ns,a,d in[((38,45,50,53),0,3.3),((34,46,50,53),3.0,3.6)]:
        for n in ns:pon(m,tono(hz(n),d,at=.08 if a==0 else .4),a,.12)
    for n in(41,48,53,57,60):pon(m,tono(hz(n),2.5,at=.5),6.5,.09)
    for n in(38,45,50,54,57,62,66,69):pon(m,tono(hz(n),1.3,7,at=.03),8.8,.13)
    for k in range(17):
        b=k*.375
        if b<6.3:pon(m,boom(44,.5),b,.34 if k%2==0 else .18)
    for i in range(24):  # cuerdas en semicorcheas
        t=.05+i*.1875
        if t<2.0 or 3.1<t<6.2:pon(m,bp(pluck(hz((62,65,69,65)[i%4]-(1 if 3<t else 0)*0),.25,.5),200,3500),t,.09)
    for i,n in enumerate((69,72,76,81,84,88,93)):pon(m,ding(hz(n),1.3),6.7+i*.09,.05)
    pon(fx,boom(52,1.8),0,.22 if VOZ else .5);pon(fx,boom(40,2.2),2.2,.95);pon(fx,golpe(),2.24,.5);pon(fx,ding(620,1.2),2.2,.22)
    pon(fx,whoosh(.3),1.92,.5);pon(fx,papel(),1.36,.12);pon(fx,whoosh(.8,lo=60,hi=900),2.95,.6)
    for i in range(12):pon(fx,ding(1700+rng.random()*1700,.5),1.32+i*.045,.05)
    pon(fx,golpe(),3.42,.35);pon(fx,papel(),3.86,.1);pon(fx,boom(60,1.3),4.8,.4)
    for i,n in enumerate((74,78,81,86,90)):pon(fx,ding(hz(n),1.4),4.8+i*.05,.09)
    for i in range(8):pon(fx,tick(),5.42+i/17,.5)
    pon(fx,whoosh(.72,lo=200,hi=6000),5.95,.75);pon(fx,boom(46,1.5),6.6,.55)
    for i in range(6):pon(fx,tick(),7.24+i*.06,.45);pon(fx,pop(),7.24+i*.06,.1);pon(fx,papel(.09),8.78+i*.045,.2);pon(fx,ding(hz((74,78,81,86,90,93)[i]),1.2),8.84+i*.045,.1)
    pon(fx,whoosh(.5),8.3,.35);pon(fx,boom(42,1.2),8.8,.85);return eco(m,.5,2.4),eco(fx,.25)
def estilo2():
    m=np.zeros(N);fx=np.zeros(N);EFECTOS.append(fx);b=60/116/2 # corcheas
    bajo=[38,None,38,45,None,41,43,None, 36,None,36,43,None,40,41,None]
    mel=[62,65,None,69,None,65,None,72, 60,64,None,67,None,64,71,None]
    for i in range(int(10/b)+1):
        t=i*b+(.03 if i%2 else 0)
        if 8.35<t<8.78:continue
        n=bajo[i%16];q=mel[i%16]
        if n:pon(m,bp(pluck(hz(n),.5,.5),None,1800),t,.55)
        if q:pon(m,marimba(hz(q)),t,.17);pon(m,marimba(hz(q+12),.25),t+b/2,.045)
        if i%4==2:s=T(.09);pon(m,bp(rng.standard_normal(len(s)),1500,5000)*(np.exp(-s*55)+.5*np.exp(-np.abs(s-.012)*300)),t,.22)
        if i%4==0:pon(m,boom(55,.3),t,.3)
        pon(m,bp(tick(),5000),t,.2)
    for n in(50,57,62,66,69):pon(m,pluck(hz(n),1.2,.5),8.8+(n-50)*.0015,.28)
    P=lambda t,g=.4,d=.22:pon(fx,papel(d),t,g);G=lambda t,g=.5:pon(fx,golpe(),t,g)
    P(0,.12 if VOZ else .35,.3);G(.32,.12 if VOZ else .3)
    for k in range(5):pon(fx,papel(.07),.72+k*.065,.13)
    P(1.24);G(1.42,.35)
    for i in range(11):pon(fx,ding(1500+rng.random()*1500,.45),1.42+i*.06,.07)
    pon(fx,whoosh(.25,lo=200),2.0,.5);G(2.24,1.1);pon(fx,boom(50,.9),2.24,.6);pon(fx,ding(540,1.3),2.24,.3);P(2.27,.3)
    pon(fx,papel(.32),2.86,.65);P(3.06,.35);G(3.3,.4);P(3.8,.35);G(3.98,.25)
    for i in range(3):pon(fx,pop(),4.66+i*.07,.2+i*.04)
    pon(fx,pop(),4.86,.4);[pon(fx,ding(hz(n),.9),4.88+i*.04,.07) for i,n in enumerate((81,86,90))]
    P(5.42,.3)
    k=0;t=5.52
    while t<6.02:pon(fx,tick(),t,.6);t+=.028
    G(6.05,.6);pon(fx,papel(.2),6.08,.15);pon(fx,papel(.32),6.28,.65);P(6.55,.35);P(6.7,.35);P(7.2,.35);G(7.42,.35);pon(fx,pop(),7.5,.3);P(7.6,.25);G(7.9,.25)
    pon(fx,whoosh(.42),8.38,.4);G(8.81,1.15);pon(fx,boom(46,1.1),8.8,.7);pon(fx,papel(.36),9.02,.22);return eco(m,.12,.7),eco(fx,.1,.8)
for n,f in(('1',estilo1),('2',estilo2)):
    m,fx=f();m*=.075/np.sqrt((m**2).mean());fx*=.55/np.abs(fx).max()
    env=np.sqrt(np.convolve(voz**2,np.ones(4800)/4800,'same'));duck=1-.55*np.clip(env/.08,0,1)
    x=voz*1.25+m*duck*.85+fx*(.55+.45*duck);x[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR));x=np.tanh(x*1.4)/1.4;x/=np.abs(x).max()/.95
    w=wave.open(f'audio{n}{VOZ}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
    print(n,'voz/fondo dB',20*np.log10(np.sqrt((voz[voz!=0]**2).mean())*1.25/np.sqrt(((m*duck*.85+fx*(.55+.45*duck))[voz!=0]**2).mean())))
