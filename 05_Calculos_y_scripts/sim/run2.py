import numpy as np
from boxsim import sim, limited, cabin_gain, RHO
from drivers import D
f=np.array([35,40,50,60,80,100.0]); ff=np.arange(25,151,1.0)
V4=np.sqrt(180*4); V2=np.sqrt(300*2)
cfgs=[
 ("A 1x GTi84, 12,1 L, 4 ohm (180 W)",        'GTi84',  12.1, V4, 1),
 ("B 1x MWS844, 12,1 L, 2 ohm (300 W)",       'MWS844p',12.1, V2, 1),
 ("C 1x Alpine S2-W8D4, 12,0 L, 2 ohm (300 W)",'S2W8D4p',12.0, V2, 1),
 ("D 2x GTi84, 5,6 L c/u, 2 ohm (300 W)",     'GTi84',   5.6, V2, 2),
 ("D' 2x GTi84, 6,4 L c/u (aire 3 cm)",       'GTi84',   6.4, V2, 2),
 ("D'' 2x GTi84, 5,6 L + relleno (~6,5 L)",   'GTi84',   6.5, V2, 2),
 ("F 1x JBL Stage 82*, 12,1 L, 4 ohm (180 W)",'JBL810', 12.1, V4, 1),
]
print("f (Hz):                                        "+"".join(f"{v:7.0f}" for v in f))
out={}
for name,k,vb,V,n in cfgs:
    d=D[k]; r=sim(d,vb,V,f,n); rr=sim(d,vb,V,ff,n)
    hard,_=limited(d,vb,V,f,n,xmax=d.Xlim); clean,_=limited(d,vb,V,f,n,xmax=d.Xlin)
    a=d.Vas*1000/vb
    print(f"\n{name:46s} Qtc={d.Qts*np.sqrt(1+a):.2f} fc={d.Fs*np.sqrt(1+a):.0f} Hz | excursion max {rr['x'].max()*1000:.1f} mm (lineal {d.Xlin*1000:.1f}, tope {d.Xlim*1000:.0f}) | corriente max {rr['i'].max():.1f} A rms")
    print("   a tope  :                                   "+"".join(f"{v:7.1f}" for v in hard))
    print("   limpio  :                                   "+"".join(f"{v:7.1f}" for v in clean))
    print("   cabina~ :                                   "+"".join(f"{v:7.0f}" for v in hard+cabin_gain(f)))
    out[name.split()[0]]=(hard,clean)
h0,c0=out['A']
print("\nFrente a A (dB):  graves 35-60 Hz a tope / limpio | pegada 80-100 Hz")
lo=f<=60; hi=f>=80
for name,k,vb,V,n in cfgs:
    h,c=out[name.split()[0]]
    print(f"  {name:46s} {np.mean((h-h0)[lo]):+5.1f} / {np.mean((c-c0)[lo]):+5.1f} | {np.mean((h-h0)[hi]):+5.1f}")
# consumo estimado
print("\nConsumo estimado en la bateria (13,8 V, rendimiento 85 %, 1 A en reposo, delanteros 2x50 W):")
for label,Psub in [("1 sub a 4 ohm (180 W)",180),("2 subs a 2 ohm (300 W)",300)]:
    row=[]
    for nm,kf in [("musica alta (1/8)",1/8),("musica muy comprimida (1/4)",1/4),("bajo sostenido (1/2)",1/2),("pico (seno a tope)",1.0)]:
        I=1+(Psub+100)*kf/0.85/13.8
        row.append(f"{nm}: {I:4.1f} A")
    print("  "+label+" -> "+" | ".join(row))
