import numpy as np
from boxsim import RC2, RHO
from drivers import D
f=np.arange(15,250,0.5)
def resp(d,Vb_L,n):
    """Por voltio rms aplicado: presion rms a 1 m (Pa/V), admitancia real total (S), excursion pico por V rms (m/V)."""
    w=2*np.pi*f; s=1j*w; Vb=Vb_L*1e-3; Kb=RC2*d.Sd**2/Vb
    Ze=d.Re+s*d.Le
    den=d.Mms*s*s+(d.Rms+d.Bl**2/Ze)*s+d.Kms+Kb
    x=d.Bl/Ze/den                         # m por V (fasor)
    i=(1-d.Bl*s*x)/Ze                     # A por V
    p=RHO*np.abs(s*s*d.Sd*x)*n/(2*np.pi)  # Pa por V
    return p, n*np.real(i), np.abs(x)
def band(f1,f2,slope_lp=4,slope_hp=4):
    """Espectro de tension tipo 'musica de graves': rosa entre f1 y f2 con flancos LR4."""
    H=1/(1+(f1/f)**(2*slope_hp))*1/(1+(f/f2)**(2*slope_lp))   # |H|^2 aprox Butterworth
    S=H/f                                                       # densidad rosa
    return S/np.trapezoid(S,f)                                      # normalizada a 1 V^2 rms total
def run(name,k,vb,n,Vsine,S,crest=3.5):
    d=D[k]; p,g,x=resp(d,vb,n)
    Vrms=Vsine*np.sqrt(2)/crest                                 # rms tal que el pico llega al recorte
    P=Vrms**2*np.trapezoid(S*g,f)                                   # W reales
    spl=10*np.log10(Vrms**2*np.trapezoid(S*p**2,f)/(20e-6)**2)
    xr=Vrms*np.sqrt(np.trapezoid(S*x**2,f))*crest                   # excursion pico aprox (m)
    return P,spl,xr*1000
V4=np.sqrt(180*4); V2=np.sqrt(300*2)
cfg=[("1x GTi84 12,1 L (4 ohm)",'GTi84',12.1,1,V4),("1x MWS822 12,1 L (4 ohm)",'MWS822s',12.1,1,V4),("1x MWS844 12,1 L (2 ohm)",'MWS844p',12.1,1,V2),
     ("1x Alpine S2-W8D4 12 L (2 ohm)",'S2W8D4p',12.0,1,V2),("2x GTi84 5,6 L (2 ohm)",'GTi84',5.6,2,V2),("2x MWS822 5,6 L (2 ohm)",'MWS822s',5.6,2,V2),("2x MWS822 6,4 L (2 ohm)",'MWS822s',6.4,2,V2)]
for lab,(f1,f2) in {"808 / trap (35-60 Hz)":(35,60),"bombo house (50-90 Hz)":(50,90),"graves completos (30-100 Hz)":(30,100)}.items():
    S=band(f1,f2); print("\n==",lab,"== musica al borde del recorte (cresta 11 dB)")
    ref=None
    for name,k,vb,n,V in cfg:
        P,spl,xr=run(name,k,vb,n,V,S)
        if ref is None: ref=(P,spl)
        Peq=P*10**((ref[1]-spl)/10)       # potencia para igualar el SPL de la referencia
        print(f"{name:32s} SPL {spl:6.1f} dB | P real {P:6.1f} W = {P/0.85/13.8:4.1f} A | x pico ~{xr:4.1f} mm | para igualar a la ref: {Peq:6.1f} W | dB por W: {spl-10*np.log10(P):5.1f}")
