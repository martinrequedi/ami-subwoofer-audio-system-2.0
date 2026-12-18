import sys, numpy as np
from scipy import ndimage
D=np.load(sys.argv[1]); U0,Y0,d,nu,ny=np.load(sys.argv[2]); nu=int(nu); ny=int(ny)
Us=U0+np.arange(nu)*d; Ys=Y0+np.arange(ny)*d; Dn=np.where(np.isnan(D),0.5,D)
seat=lambda Y:0.05-(0.05/0.28)*Y
def check(gap, OD, depth, magnet_d, label):
    Wf=seat(Ys)[:,None]-gap                      # plano frontal (cara exterior del frontal)
    face=(Dn<Wf-0.015)&(Ys[:,None]>0.006)&(Us[None,:]>-0.40)&(Us[None,:]<0.36)
    dist=ndimage.distance_transform_edt(np.pad(face,1,constant_values=False))[1:-1,1:-1]*d
    need=OD/2+0.008                               # 8 mm de margen alrededor de la pestaña
    ok=dist>=need
    # fondo: detras del plano frontal hace falta depth + 6 mm (holgura+tela) + 12 mm pared trasera + 10 mm de aire
    deep=(Dn<Wf-(depth+0.006+0.012+0.010))
    # el iman (diametro magnet_d) debe caer en zona 'deep'
    r=int(round(magnet_d/2/d)); yy,xx=np.ogrid[-r:r+1,-r:r+1]; disk=(xx*xx+yy*yy)<=r*r
    deep_ok=ndimage.binary_erosion(deep,structure=disk)
    both=ok&deep_ok
    cols=np.where(both.any(0))[0]
    print(f"{label}: aire {gap*100:.0f} cm -> ", end="")
    if len(cols)==0:
        print("NO cabe con margen (cara:",ok.any(),", fondo:",deep_ok.any(),")"); return
    print(f"centros validos U {Us[cols[0]]*100:.0f}..{Us[cols[-1]]*100:.0f} cm (ancho {((Us[cols[-1]]-Us[cols[0]]))*100:.0f} cm); alturas de centro {Ys[np.where(both.any(1))[0][0]]*100:.1f}-{Ys[np.where(both.any(1))[0][-1]]*100:.1f} cm; caben {int((Us[cols[-1]]-Us[cols[0]])//(OD+0.02))+1} en fila")
for gap in (0.03,0.04,0.05):
    check(gap,0.214,0.077,0.126,"Crunch GTi84 / Musway (Ø214, fondo 77)")
for gap in (0.03,0.04):
    check(gap,0.196,0.094,0.120,"Alpine S2-W8 (Ø196, fondo 94)")
for gap in (0.02,0.03,0.04):
    check(gap,0.270,0.088,0.150,"10\" Audison APS 10 D (Ø270, fondo 88)")
