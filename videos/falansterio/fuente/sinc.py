# Segundo de cada palabra. Uso: python3 sinc.py carpeta_del_modelo_ctc  ->  voz.json
import sys,json,re,subprocess,unicodedata,numpy as np,sherpa_onnx as so
D=sys.argv[1]+'/';r=so.OfflineRecognizer.from_nemo_ctc(model=D+'model.onnx',tokens=D+'tokens.txt',num_threads=4)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz/nathan.mp3','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
N=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalnum() and ord(c)<128)
H=[]                                   # (letra, segundo) de lo reconocido, por tramos con solape
paso=20
for i in range(0,len(a),16000*paso):
    s=r.create_stream();s.accept_waveform(16000,np.concatenate([a[max(0,i-16000):i+16000*(paso+1)],np.zeros(8000,np.float32)]));r.decode_stream(s);b=max(0,i-16000)/16000
    for t,x in zip(s.result.tokens,s.result.timestamps):
        x+=b
        if i/16000<=x<i/16000+paso:
            for c in N(t.replace('▁','')):H.append((c,x))
T=open('../voz.txt').read();W=[w for w in re.findall(r'\S+',T)];G=[];
for k,w in enumerate(W):
    for q,c in enumerate(N(w)):G.append((c,k,q))
n,m=len(G),len(H);C=np.zeros((n+1,m+1));C[:,0]=np.arange(n+1);C[0]=np.arange(m+1)
for i in range(1,n+1):
    for j in range(1,m+1):C[i,j]=min(C[i-1,j-1]+(G[i-1][0]!=H[j-1][0])*1.2,C[i-1,j]+1,C[i,j-1]+1)
i,j=n,m;ini={};err=0
while i and j:
    d=(G[i-1][0]!=H[j-1][0])*1.2
    if abs(C[i,j]-C[i-1,j-1]-d)<1e-6:
        if d==0:ini.setdefault(G[i-1][1],[]).append((G[i-1][2],H[j-1][1]))
        err+=d>0;i-=1;j-=1
    elif abs(C[i,j]-C[i-1,j]-1)<1e-6:i-=1;err+=1
    else:j-=1;err+=1
P=[]
for k,w in enumerate(W):
    v=sorted(ini.get(k,[]));P.append([w,round(v[0][1]-.055*v[0][0],2) if v else None])
for k in range(len(P)):
    if P[k][1] is None or (k and P[k][1]<=P[k-1][1]):print('revisar',k,P[k]);P[k][1]=round((P[k-1][1] if k else 0)+.12,2)
# los años dichos con letras no se reconocen: se reparten entre la palabra anterior y el final de la frase
q=[k for k,w in enumerate(W) if w=='mil' and W[k+1]=='novecientos'][0];A,Z=P[q-1][1]+.36,122.55;pes=[3,11,7,1,4]
for k in range(5):P[q+k][1]=round(A+(Z-A)*sum(pes[:k])/26,2)
# subtítulos: por oración; si pasa de 52 letras se corta en la coma o en el medio
S=[];b=0
for k,w in enumerate(W):
    if re.search(r'[.?!:]$',w):S.append([b,k]);b=k+1
Q=[]
larg=lambda a,z:len(' '.join(W[a:z+1]))
def corta(a,z):
    if larg(a,z)<=52:Q.append([a,z]);return
    m=(larg(a,z))/2;c=[k for k in range(a+1,z-1) if W[k].endswith(',')] or [k-1 for k in range(a+2,z-1) if W[k] in('que','y','para','cuando','con','hizo','por','donde','hasta')] or list(range(a+2,z-2))
    k=min(c,key=lambda k:abs(larg(a,k)-m));corta(a,k);corta(k+1,z)
for a,z in S:
    if Q and W[Q[-1][1]]=='Pero...':Q[-1][1]=z
    else:corta(a,z)
json.dump({'pal':P,'subs':Q},open('voz.json','w'),ensure_ascii=False);print('letras distintas',round(err),'de',n if 0 else len(G))
for i,(x,y) in enumerate(Q):print(i,P[x][1],' '.join(f'{w}' for w,_ in P[x:y+1]))
