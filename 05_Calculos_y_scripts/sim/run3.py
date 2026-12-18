import numpy as np
from boxsim import sim, limited, cabin_gain
from drivers import D
f=np.array([35,40,50,60,80,100.0]); ff=np.arange(25,151,1.0)
V4=np.sqrt(180*4); V2=np.sqrt(300*2)
cfgs=[
 ("A  1x GTi84 12,1L 4ohm 180W",'GTi84',12.1,V4,1),
 ("G  1x Audison APS 8 D 12,1L 2ohm 300W",'APS8Dp',12.1,V2,1),
 ("H  1x Musway MWS822 serie 4ohm 180W",'MWS822s',12.1,V4,1),
 ("I  2x Musway MWS822 (serie c/u, paralelo=2ohm) 5,6L c/u",'MWS822s',5.6,V2,2),
 ("J  2x Alpine S2-W8D2 (serie c/u, paralelo=2ohm) 5,5L c/u",'S2W8D2s',5.5,V2,2),
 ("K  1x Hifonics MRW84 12,0L 4ohm 180W",'MRW84',12.0,V4,1),
 ("D  2x GTi84 5,6L c/u 2ohm 300W",'GTi84',5.6,V2,2),
]
out={}
for name,k,vb,V,n in cfgs:
    d=D[k]; rr=sim(d,vb,V,ff,n)
    hard,_=limited(d,vb,V,f,n,xmax=d.Xlim); clean,_=limited(d,vb,V,f,n,xmax=d.Xlin)
    a=d.Vas*1000/vb
    print(f"{name:58s} Qtc={d.Qts*np.sqrt(1+a):.2f} fc={d.Fs*np.sqrt(1+a):.0f} xmax={rr['x'].max()*1000:.1f}mm (lin {d.Xlin*1000:.1f})")
    print("    tope  :"+"".join(f"{v:7.1f}" for v in hard)); print("    limpio:"+"".join(f"{v:7.1f}" for v in clean))
    out[name.split()[0]]=(hard,clean)
h0,c0=out['A']; lo=f<=60; hi=f>=80
for name,k,vb,V,n in cfgs:
    h,c=out[name.split()[0]]
    print(f"  {name:58s} {np.mean((h-h0)[lo]):+5.1f} / {np.mean((c-c0)[lo]):+5.1f} | {np.mean((h-h0)[hi]):+5.1f}")
# desplazamiento de aire
for k,n in [('GTi84',1),('GTi84',2),('S2W8D4p',1),('MWS844p',1),('APS8Dp',1)]:
    d=D[k]; print(k,n,"Vd lineal cm3:",round(d.Sd*d.Xlin*1e6*n))
# sensibilidad a la ganancia de cabina: version prudente 6 dB/oct
def cg(f,fc=80,slope=20,maxdb=12): return np.clip(slope*np.log10(fc/f),0,maxdb)
for nm in ['A','D']:
    h,c=out[nm]; print(nm,"cabina prudente:",np.round(h+cg(f)), " optimista:",np.round(h+cabin_gain(f)))
