"""Renders del escaneo 3D del hueco detras de los asientos (version rehecha el 15 dic 2026).
Uso: python3 render_escaneo.py <archivo.stl> <carpeta_salida>"""
import sys, struct, os, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

stl, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
b = open(stl, 'rb').read(); n = struct.unpack('<I', b[80:84])[0]
T = np.frombuffer(b[84:84+50*n], dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))['v'].reshape(-1, 3, 3).astype(float)
T = T[:, :, [0, 2, 1]]; T[:, :, 1] *= -1          # Y del escaneo (arriba) -> Z de la grafica
N = np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]); N /= np.linalg.norm(N, axis=1, keepdims=True)+1e-12
light = np.array([0.4, -0.5, 0.75]); light /= np.linalg.norm(light)
shade = 0.35+0.65*np.abs(N @ light)
cols = np.stack([shade*0.80, shade*0.82, shade*0.86, np.ones_like(shade)], 1)
views = {'iso': (25, -60), 'frente': (5, -90), 'lado': (5, 0), 'arriba': (89, -90), 'iso_2': (30, -120)}
for name, (el, az) in views.items():
    fig = plt.figure(figsize=(9, 7)); ax = fig.add_subplot(111, projection='3d')
    pc = Poly3DCollection(T, facecolors=cols, edgecolors='none'); ax.add_collection3d(pc)
    mn, mx = T.reshape(-1, 3).min(0), T.reshape(-1, 3).max(0)
    ax.set_xlim(mn[0], mx[0]); ax.set_ylim(mn[1], mx[1]); ax.set_zlim(mn[2], mx[2])
    ax.set_box_aspect(mx-mn); ax.view_init(el, az)
    ax.set_xlabel('X (m)'); ax.set_ylabel('Z (m)'); ax.set_zlabel('altura (m)')
    ax.set_title(f'Escaneo del hueco (Scaniverse 7 nov 2026) - vista {name}')
    fig.savefig(f'{out}/escaneo_{name}.png', dpi=130, bbox_inches='tight'); plt.close(fig)
    print('ok', name)
