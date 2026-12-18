import numpy as np
from boxsim import RC2, RHO
from drivers import D
def simc(d,Vb_L,Vrms,f,n):
    w=2*np.pi*f; s=1j*w; Vb=Vb_L*1e-3; Kb=RC2*d.Sd**2/Vb
    V=Vrms*np.sqrt(2); Ze=d.Re+s*d.Le
    den=d.Mms*s*s+(d.Rms+d.Bl**2/Ze)*s+d.Kms+Kb
    x=d.Bl*V/Ze/den; i=(V-d.Bl*s*x)/Ze
    p=RHO*np.abs(s*s*d.Sd*x)*n/(2*np.pi)/np.sqrt(2); spl=20*np.log10(p/20e-6)
    P=n*0.5*np.real(V*np.conj(i))          # potencia electrica real total (W)
    return spl,P,np.abs(x)
f=np.array([35,40,50,60,80,100.0])
print("Potencia electrica real necesaria para dar 100 dB a 1 m (W):")
print("f            :"+"".join(f"{v:8.0f}" for v in f))
for name,k,vb,n in [("1x MWS822 12,1 L",'MWS822s',12.1,1),("2x MWS822 5,6 L",'MWS822s',5.6,2),("2x MWS822 6,4 L",'MWS822s',6.4,2),("1x GTi84 12,1 L",'GTi84',12.1,1),("2x GTi84 5,6 L",'GTi84',5.6,2)]:
    spl,P,x=simc(D[k],vb,10.0,f,n)
    Pn=P*10**((100-spl)/10)
    print(f"{name:18s}"+"".join(f"{v:8.1f}" for v in Pn))
# potencia real a tension maxima (lo que de verdad consume el canal de sub con seno)
V2=np.sqrt(600.0)
for name,k,vb,n in [("2x MWS822 5,6 L",'MWS822s',5.6,2),("2x GTi84 5,6 L",'GTi84',5.6,2)]:
    spl,P,x=simc(D[k],vb,V2,f,n); print(name,"P real a tope (W):"+"".join(f"{v:8.0f}" for v in P))
