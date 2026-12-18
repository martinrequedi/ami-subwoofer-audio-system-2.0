"""Simulador de caja sellada / reflex por parametros concentrados (Thiele-Small).
Fuente de tension (ampli), n altavoces identicos en paralelo, cada uno con su parte de caja.
Salidas: SPL en campo libre semiespacio a 1 m, excursion pico del cono, velocidad en el puerto."""
import numpy as np
RHO=1.2; C=343.0; RC2=RHO*C*C
class Drv:
    def __init__(s,name,Re,Bl,Mms,Fs,Qms,Sd_cm2,Le_mH,Xlin,Xlim,Prms,price=None,depth=None):
        s.name=name; s.Re=Re; s.Bl=Bl; s.Mms=Mms; s.Fs=Fs; s.Qms=Qms; s.Sd=Sd_cm2*1e-4; s.Le=Le_mH*1e-3
        s.Xlin=Xlin*1e-3; s.Xlim=Xlim*1e-3; s.Prms=Prms; s.price=price; s.depth=depth
        w=2*np.pi*Fs; s.Kms=Mms*w*w; s.Rms=w*Mms/Qms
        s.Qes=w*Mms*Re/(Bl*Bl); s.Qts=1/(1/s.Qes+1/Qms); s.Vas=RC2*s.Sd**2/s.Kms
        s.eta=(4*np.pi**2/C**3)*Fs**3*s.Vas/s.Qes; s.sens=112.2+10*np.log10(s.eta)
def sim(d,Vb_L,Vrms,f,n=1,port=None,Ql=10.0):
    """Vb_L: litros netos POR altavoz. port=(area_cm2, largo_cm) por altavoz o None. Devuelve dict."""
    w=2*np.pi*f; s=1j*w; Vb=Vb_L*1e-3; Kb=RC2*d.Sd**2/Vb
    V=Vrms*np.sqrt(2)  # pico
    Ze=d.Re+s*d.Le
    if port is None:
        # (Mms s^2 + (Rms+Bl^2/Ze) s + Kms + Kb) x = Bl V/Ze
        den=d.Mms*s*s+(d.Rms+d.Bl**2/Ze)*s+d.Kms+Kb
        x=d.Bl*V/Ze/den; xp=np.zeros_like(x); Sp=0.0
        Unet=s*d.Sd*x
    else:
        Sp=port[0]*1e-4; Lp=port[1]*1e-2; r=np.sqrt(Sp/np.pi)
        Leff=Lp+1.46*r                      # correccion de extremos (uno embridado, uno libre)
        Mp=RHO*Sp*Leff; wb=np.sqrt(RC2*Sp*Sp/Vb/Mp); Rp=wb*Mp/Ql
        # presion en caja: pb = -(RC2/Vb)(Sd x + Sp xp)
        # cono:  Mms x'' + Rms x' + Kms x = Bl i + pb Sd ; i=(V - Bl x')/Ze
        # puerto: Mp xp'' + Rp xp' = pb Sp
        a11=d.Mms*s*s+(d.Rms+d.Bl**2/Ze)*s+d.Kms+RC2*d.Sd**2/Vb; a12=RC2*d.Sd*Sp/Vb
        a21=RC2*d.Sd*Sp/Vb; a22=Mp*s*s+Rp*s+RC2*Sp*Sp/Vb
        b1=d.Bl*V/Ze
        det=a11*a22-a12*a21
        x=b1*a22/det; xp=-b1*a21/det
        Unet=s*(d.Sd*x+Sp*xp)
    p=RHO*np.abs(s*Unet)*n/(2*np.pi*1.0)/np.sqrt(2)   # Pa rms a 1 m, semiespacio, n fuentes coherentes
    spl=20*np.log10(np.maximum(p,1e-12)/20e-6)
    i=(V-d.Bl*s*x)/Ze
    return dict(spl=spl,x=np.abs(x),vp=(np.abs(s*xp) if port else np.zeros_like(f)),i=np.abs(i)*n/np.sqrt(2),
                fb=(np.sqrt(RC2*Sp*Sp/Vb/(RHO*Sp*(port[1]*1e-2+1.46*np.sqrt(Sp/np.pi))))/2/np.pi if port else None))
def limited(d,Vb_L,Vmax,f,n=1,port=None,xmax=None,vport_max=None):
    """SPL maximo reduciendo la tension en cada frecuencia para no pasar xmax (m) ni vport_max (m/s pico)."""
    r=sim(d,Vb_L,Vmax,f,n,port)
    k=np.ones_like(f)
    if xmax is not None: k=np.minimum(k,xmax/np.maximum(r['x'],1e-9))
    if vport_max is not None and port is not None: k=np.minimum(k,vport_max/np.maximum(r['vp'],1e-9))
    return r['spl']+20*np.log10(k), k
def cabin_gain(f,fc=90.0,maxdb=18.0):
    g=40*np.log10(fc/f); return np.clip(g,0,maxdb)
