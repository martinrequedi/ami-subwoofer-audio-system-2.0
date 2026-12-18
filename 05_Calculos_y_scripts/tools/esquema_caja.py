"""Esquema de la caja del sub (2x Musway MWS822 / Crunch GTi84) en el hueco detras de los asientos.
Version rehecha el 15 dic 2026 con las medidas sacadas del escaneo. Uso: python3 esquema_caja.py <salida.png>"""
import sys, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

out = sys.argv[1]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(15, 6.5), gridspec_kw={'width_ratios': [2.2, 1]})

# ---- Vista frontal (desde los asientos) ----
U = np.array([-30, -25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 30.5])
H = np.array([25.0, 26.0, 26.5, 27.0, 27.5, 27.5, 27.5, 27.0, 26.8, 26.5, 26.0, 25.0, 25.0])  # altura libre de la cara frontal (cm)
a1.fill_between(U, 0, H, color='#e8eef6', label='Hueco libre (escaneo)')
a1.plot(U, H, color='#2b5c8a')
for cx in (-14.5, 10.0):                      # dos subs de 214 mm, centros a ~14 cm de altura
    a1.add_patch(Circle((cx, 14.0), 10.7, fill=False, lw=2, color='#c0392b'))
    a1.add_patch(Circle((cx, 14.0), 9.1, fill=False, lw=1, ls='--', color='#c0392b'))
    a1.add_patch(Circle((cx, 14.0), 6.3, color='#c0392b', alpha=.15))
    a1.text(cx, 14, 'Ø214\nagujero 182', ha='center', va='center', fontsize=9)
a1.annotate('', xy=(-30.5, -2), xytext=(30.5, -2), arrowprops=dict(arrowstyle='<->'))
a1.text(0, -3.8, '61 cm de ancho', ha='center')
a1.text(-29.5, 25.6, '25 cm', fontsize=8); a1.text(-4, 28.2, '27,5 cm', fontsize=8)
a1.set_xlim(-34, 34); a1.set_ylim(-6, 31); a1.set_aspect('equal')
a1.set_title('Vista frontal: caben 2 subs de 20 cm en fila (centros validos U -26..19 cm, altura 12-17 cm)')
a1.set_xlabel('cm (0 = centro del hueco)'); a1.set_ylabel('cm desde el suelo'); a1.legend(loc='lower right', fontsize=8)

# ---- Vista lateral ----
Y = np.linspace(0, 28, 50)
seat = 20 - (5/28)*Y                          # respaldo: 20 cm de la pared abajo, 15 cm a 28 cm de altura
a2.fill_betweenx(Y, 0, seat, color='#e8eef6')
a2.plot(seat, Y, color='#7f8c8d', lw=2); a2.text(16.5, 24, 'respaldo', rotation=-80, fontsize=8)
a2.axvline(0, color='k', lw=3); a2.text(0.3, 29, 'pared trasera', fontsize=8)
a2.axvline(13, color='#2b5c8a', ls=':'); a2.text(13.2, 1, 'plano de la pared (13 cm)', fontsize=7, rotation=90)
box = Polygon([[0.4, 0], [seat[-1]-4.2+0.0, 0], [seat[-1]-4.0, 26], [0.4, 26]], closed=True, fill=False, lw=2, color='#27ae60')
front = [[0.4, 0], [20-4.4, 0], [15-4.4, 26], [0.4, 26]]
a2.add_patch(Polygon(front, closed=True, fill=False, lw=2, color='#27ae60'))
a2.add_patch(Rectangle((15-4.4-7.8-1.2, 6), 7.8, 16, color='#c0392b', alpha=.25))
a2.text(4.4, 13, 'caja impresa\n12 mm pared\n~13,3 L\n(5,6-6,4 L por sub)', fontsize=8)
a2.text(15.8, 4, '4 cm\naire', fontsize=8)
a2.set_xlim(-2, 24); a2.set_ylim(-2, 31); a2.set_aspect('equal')
a2.set_title('Vista lateral (cm)'); a2.set_xlabel('cm desde la pared trasera')
fig.suptitle('Caja del subwoofer - Citroen Ami (esquema aproximado, escaneo +-5 mm)', fontsize=13)
fig.savefig(out, dpi=150, bbox_inches='tight'); print('ok', out)
