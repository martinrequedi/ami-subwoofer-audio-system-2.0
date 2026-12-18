import numpy as np
from boxsim import sim
from drivers import D
f=np.array([30,35,40,50,60,80,100.0]); ff=np.arange(20,201,1.0)
V2=np.sqrt(300*2)
print("Litros/sub  :"+"".join(f"{v:7.0f}" for v in f))
base=None
for k in ['MWS822s','GTi84']:
    d=D[k]
    for vb in [5.6,6.4,7.4,8.0,10.0,12.0]:
        r=sim(d,vb,V2,f,2); rr=sim(d,vb,V2,ff,2)
        a=d.Vas*1000/vb
        if vb==5.6: base=r['spl']
        print(f"{k:8s} {vb:5.1f} L "+"".join(f"{v:7.1f}" for v in r['spl'])+f" | Qtc {d.Qts*np.sqrt(1+a):.2f} | x max {rr['x'].max()*1000:.1f} mm ({rr['x'].max()/d.Xlin*100:.0f}% lineal) | vs 5,6 L: "+" ".join(f"{x:+.1f}" for x in (r['spl']-base)[:4]))
# consumo: potencia media real en el sub con ruido rosa filtrado 30-120 Hz al nivel de recorte (factor de cresta 4 = 12 dB)
