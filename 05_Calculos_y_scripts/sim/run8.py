import numpy as np
# Comprobacion de los delanteros Hertz CX 100 (ficha tecnica Hertz rev18A): Re 3.1, Fs 100, Qms 4.1, Qes 1.00, Qts 0.81, Vas 2 L, Bl 3.3, Mms 5.1 g, D 86.5 mm, Xmax 2.3 mm
c=343.0; rho=1.2
Re,Fs,Qms,Qes,Vas,Bl,Mms,Dm,Xmax=3.1,100.0,4.1,1.00,2.0e-3,3.3,5.1e-3,0.0865,2.3e-3
Sd=np.pi*(Dm/2)**2; Qts=1/(1/Qms+1/Qes)
eta=(4*np.pi**2/c**3)*Fs**3*Vas/Qes; s1w=112.2+10*np.log10(eta)
print(f"Sd {Sd*1e4:.1f} cm2  Qts {Qts:.2f}  eta {eta*100:.2f}%  sens {s1w:.1f} dB/1W  = {s1w+10*np.log10(2.83**2/Re):.1f} dB/2.83V")
# sensibilidad por formula directa p = rho*Sd*Bl*V/(2*pi*Re*Mms)
p=rho*Sd*Bl*2.83/(2*np.pi*Re*Mms); print(f"directa: {20*np.log10(p/20e-6):.1f} dB/2.83V")
V=np.sqrt(45*4.0)   # M5: 45 W a 4 ohm
s283=20*np.log10(p/20e-6)
one=s283+20*np.log10(V/2.83)
print(f"1 altavoz a tope (45 W): {one:.1f} dB a 1 m | 1 par (+3..+6): {one+3:.1f}-{one+6:.1f} | 2 pares (+9..+12): {one+9:.1f}-{one+12:.1f}")
# excursion con paso alto LR4 a fc, tension maxima, altavoz en pantalla infinita y en caja cerrada de Vb litros
def exc(fc_hp,Vb=None):
    f=np.arange(60,600,1.0); w=2*np.pi*f; s=1j*w
    Kms=(2*np.pi*Fs)**2*Mms; Rms=2*np.pi*Fs*Mms/Qms
    K=Kms+(rho*c*c*Sd**2/Vb if Vb else 0)
    H=1/(1+(fc_hp/f)**4)                      # modulo LR4
    x=Bl*V*np.sqrt(2)*H/Re/np.abs(Mms*s*s+(Rms+Bl**2/Re)*s+K)
    return x.max()*1000, f[x.argmax()]
for fc in (120,150,180,200):
    print(f"paso alto {fc} Hz: x pico max {exc(fc)[0]:.2f} mm (a {exc(fc)[1]:.0f} Hz) en hueco abierto | caja 2 L: {exc(fc,2e-3)[0]:.2f} mm | Xmax 2.3 mm")
for Vb in (1,2,3,4):
    a=Vas/(Vb*1e-3); print(f"caja cerrada {Vb} L: fc {Fs*np.sqrt(1+a):.0f} Hz, Qtc {Qts*np.sqrt(1+a):.2f}")
