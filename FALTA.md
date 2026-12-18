# Lo que falta o es una versión nueva

## Archivos que creé y ya no existen (no se pueden regenerar idénticos)
1. **`sistema-audio-ami.pdf`** (4 nov 2026, 4 páginas): resumen del plan antiguo (robafusibles en F18, JBL Stage 82 reflex, Hertz DCX 100.3, M5 EVO, BTS). Ese plan ya no vale, pero si lo tienes descargado del chat, reenvíamelo o mételo tú en `01_Resumen`.
2. **`esquema-caja-sub-ami.png`** (8 nov): esquema con 2× Kicker CompRT 8. En su lugar hay una versión nueva con 2 subs de 20 cm: `06_Imagenes_generadas/esquema-caja-sub-ami_2subs_v2.png`. Si quieres la original, reenvíamela.
3. **Scripts del análisis del escaneo** (8 nov): `stl_info.py`, `render.py`, `render2.py`, `slices.py`, `reorient.py`, `cuts2.py`, `depthmap.py`, `vol.py`, `boxvol.py`, `boxvol2.py`, `figure.py`, `maxcircle.py`, `sim.py` y `build_pdf.py`, y los datos intermedios (`c2_R.npy`, `dm_D.npy`, `dm_axes.npy`, renders `r_*.png`, `s_*.png`, `c2_*.png`). Se perdieron al cambiar el entorno. Sus resultados (medidas, litros, qué cabe) están en el resumen, apartado 3. Hay scripts nuevos que hacen los dibujos (`render_escaneo.py`, `esquema_caja.py`).
   - `layout.py` sí está (recuperado), pero necesita `dm_D.npy` y `dm_axes.npy`, que no existen ya.
4. **`run1.py`**: primera simulación; sustituida por `run2.py`, que sí está.

## Lo que no puedo copiar al pie de la letra
5. **La conversación literal de septiembre al 25 de noviembre** y la del otro chat «Cableado y amplificador Museway». Está resumida con detalle en `01_Resumen`. Para tener el texto exacto: claude.ai → Ajustes → Privacidad → Exportar datos.
6. **Los manuales en PDF** (Musway M5, ficha del Hertz CX 100): desde aquí no puedo descargarlos. Enlaces en el resumen, apartado 11.
7. Algunos resultados de búsquedas web anteriores al 25 nov no se conservaron; lo que sacamos de ellos está en el resumen.

## Lo que me mandaste
Están todos los que tengo: 11 fotos/capturas, el STL y el ZIP del escaneo. Si me mandaste vídeos u otros archivos que no aparezcan en `03_Fotos_y_archivos_que_me_mandaste`, no los tengo: reenvíamelos.
