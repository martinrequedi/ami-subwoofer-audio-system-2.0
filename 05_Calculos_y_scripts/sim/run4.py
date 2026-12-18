import numpy as np
from boxsim import sim, limited
from drivers import D
f=np.array([30,35,40,50,60,80,100,120,150.0]); ff=np.arange(20,201,1.0)
V2=np.sqrt(300*2)
print("f (Hz)      :"+"".join(f"{v:7.0f}" for v in f))
res={}
for name,k,vb in [("2x Crunch GTi84 5,6L",'GTi84',5.6),("2x Musway MWS822 5,6L",'MWS822s',5.6),("2x Hifonics ZST8D2 5,6L",'ZST8D2s',5.6),("2x Alpine S2-W8D2 5,5L",'S2W8D2s',5.5),
                  ("2x Crunch GTi84 6,4L (relleno)",'GTi84',6.4),("2x Musway MWS822 6,4L (relleno)",'MWS822s',6.4)]:
    d=D[k]; r=sim(d,vb,V2,f,2); rr=sim(d,vb,V2,ff,2)
    a=d.Vas*1000/vb; qtc=d.Qts*np.sqrt(1+a); fc=d.Fs*np.sqrt(1+a)
    # potencia electrica real media (parte real) a 50 Hz: P = V * I * cos(phi) -> aproximamos con |I| total
    print(f"{name:32s}"+"".join(f"{v:7.1f}" for v in r['spl'])+f" | Qtc {qtc:.2f} fc {fc:.0f} | x max {rr['x'].max()*1000:.1f} mm = {rr['x'].max()/d.Xlin*100:.0f}% del lineal ({d.Xlin*1000:.1f}) | I max {rr['i'].max():.1f} A rms")
    res[name]=r['spl']
b=res["2x Crunch GTi84 5,6L"]
for n,v in res.items(): print(f"{n:32s}"+"".join(f"{x:+7.1f}" for x in (v-b)))
# Excursion por frecuencia para GTi84 y MWS822
for k in ['GTi84','MWS822s','ZST8D2s']:
    d=D[k]; r=sim(d,5.6,V2,f,2); print(k,"x(mm):"+"".join(f"{v*1000:7.1f}" for v in r['x']))
