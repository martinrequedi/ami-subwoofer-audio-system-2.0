# Sistema de audio Citroën Ami: lista de componentes

Copia del documento guardado en el proyecto de Claude «Sistema de audio ami» (claude/lista-componentes-ami-2026-11-25.md). Actualizada el 25 nov 2026 (tarde). Sustituye a todas las listas anteriores, incluida la de esa mañana (1 Crunch GTi84 + 1 par de Crunch GTS42, pensada para 220 €).

## Presupuesto vigente

- **350 € solo para subwoofer y delanteros** (los delanteros son los coaxiales de 10 cm de la guantera). Confirmado por Papareque el 25 nov.
- Bluetooth y cables van aparte (unos 102 €).
- Ampli Musway M5 ya comprado (530 €).
- Condiciones: compatible con el M5, que la batería no sea el cuello de botella, que el sub aproveche bien el hueco y que todo se venda en tiendas europeas (nada de eBay).

## Lista de compra (precios vistos el 25 nov 2026)

| Pieza | Modelo | Cantidad | Precio | Tienda |
|---|---|---|---|---|
| Subwoofer | Musway MWS822 (20 cm, 2+2 Ω, 250 W RMS, Ø214 mm, agujero 182 mm, fondo 78 mm) | 2 | 116,10 € c/u = 232,20 € | SoloCarAudio (España). También 102,99 € c/u en masori.de (Black Deal) y 129 € en mtaudio.eu |
| Delanteros | Hertz CX 100 (10 cm coaxial, 4 Ω, 40 W continuos / 120 W pico, Ø102,5 mm, agujero 93 mm, fondo 43,5 mm, tweeter orientable) | 2 pares | 48,60 € el par = 97,20 € | SoloCarAudio (España). En masori.de, 79 € el par |
| **Total sub + delanteros** | | | **329,40 €** | Envío gratis desde 99 € (península) |

Aparte (sin cambios): Musway BTS 39 €, portafusibles estanco ESX DFH-WP-ATC con fusible de 40 A 13,90 €, cable de 10 mm² 3 m 14,70 €, cable de altavoz 2×2,5 mm² 10 m 18,99 €, robafusibles MINI + fusible de 3 A ~9 €, terminales y pasamuros ~6 €. Total ≈ 102 €.

Sistema completo: 530 + 329 + 102 ≈ 961 €. Aparte, filamento de la caja y relleno acústico.

## Por qué estos

- **Dos subs:** en el hueco caben dos de 20 cm. Cada MWS822 con sus dos bobinas en serie queda a 4 Ω; los dos en paralelo dan 2 Ω y el M5 entrega sus 300 W.
- **Por qué no un sub más caro:** simuladas cuatro parejas de 20 cm que caben (Crunch GTi84, Musway MWS822, Hifonics ZST8D2, Alpine S2-W8D2), todas quedan a menos de 1,5 dB entre sí. El techo lo ponen los 300 W del M5 y los litros de la caja.
- **Por qué Musway y no Crunch:** suenan igual de fuerte, pero a tope el cono del Musway trabaja al 68-72 % de su recorrido lineal (10 mm) y el del Crunch al 90-96 % (7,5 mm). Más margen, menos distorsión, y aprovecha más litros si se consiguen.
- **Cuatro coaxiales en vez de dos:** el M5 tiene 4 canales de 45 W y con un par sobraban dos. Con dos pares las voces suben unos 6 dB, que era el punto débil del sistema.
- **Hertz CX 100:** 43,5 mm de fondo, tweeter orientable (útil en la guantera), recorrido de cono publicado (2,3 mm) y 40 W continuos para los 45 W del ampli.

## Cálculos del sub (caja sellada, 300 W a 2 Ω, nivel a 1 m al aire libre)

| Pareja (5,6 L por sub) | 35 Hz | 40 Hz | 50 Hz | 60 Hz | 80 Hz | 100 Hz | 150 Hz | Recorrido a tope |
|---|---|---|---|---|---|---|---|---|
| 2× Musway MWS822 | 99,4 | 101,8 | 105,7 | 108,7 | 112,3 | 113,3 | 112,4 | 6,8 mm (68 % del lineal) |
| 2× Crunch GTi84 | 99,0 | 101,5 | 105,7 | 108,8 | 112,4 | 113,3 | 112,8 | 6,8 mm (90 %) |
| 2× Hifonics ZST8D2 | 99,0 | 101,2 | 105,0 | 108,0 | 111,8 | 112,8 | 110,1 | 6,4 mm (64 %) |
| 2× Alpine S2-W8D2 | 98,5 | 100,7 | 104,5 | 107,4 | 111,2 | 112,9 | 112,5 | 6,6 mm (51 %) |

- Frente a un solo sub en 12 L (180 W): la pareja da +3 a +5 dB en grave profundo y +6 dB en pegada. Con música (señal con picos), +4 a +5 dB.
- Dentro del Ami hay que sumar la ganancia de la cabina: estimación de 108-116 dB entre 35 y 60 Hz. Es un cálculo, no una medida.
- **Litros:** cada litro extra por sub sube unos 0,7 dB el grave profundo. Con 6,4 L por sub (relleno acústico o 3 cm de aire delante), +0,7 dB; con 8 L, +1,6 dB; con 10 L, +2,4 dB. Por encima de 7 L por sub el Crunch GTi84 se sale de su recorrido lineal; el Musway aguanta hasta unos 12 L.
- El volumen por sub queda por debajo de los 9-15 L que recomienda Musway: suena más fuerte pero el grave es algo menos seco (Qtc ≈ 1,0). Se corrige con el ecualizador del M5.
- Caja reflex y radiador pasivo descartados: en este volumen no dan más que dos subs sellados.

## Cálculos de los delanteros (Hertz CX 100, 45 W por canal)

- Sensibilidad real calculada con sus parámetros: unos 85 dB con 1 W (Hertz anuncia 92 dB).
- Un par a tope: unos 103-106 dB a 1 m. Dos pares: unos 109-112 dB. PartyBox 310: 104 dB a 1 m (RTINGS).
- Paso alto a 180 Hz (24 dB/oct) para que el cono no pase de sus 2,3 mm; a 150 Hz solo si el altavoz queda abierto por detrás.
- Detrás de cada coaxial: hueco abierto hacia el salpicadero o caja de 2-3 L. En 1 L la resonancia sube a 173 Hz y suena nasal.

## Batería y consumo

- La batería de 12 V (4 Ah) solo cubre picos; lo sostenido lo da el convertidor del coche. Su potencia sigue sin aparecer publicada (buscado también en foros del Ami, Rocks-e y Topolino).
- Consumo estimado con todo el equipo: unos 5 A con música alta, unos 10 A a tope con música muy cargada de graves, picos cortos de hasta 40 A.
- A igual volumen, dos subs gastan lo mismo o menos que uno.
- Prueba previa posible: con el cable del ampli ya instalado, conectar dos bombillas H7 de 55 W (unos 9-10 A) con el coche encendido. Si el tester marca 13 V o más tras 10 minutos, el convertidor da para todo.
- Prueba con el equipo montado: 13 V o más en los bornes del ampli, bien; por debajo de 12,5 V de forma sostenida, bajar volumen.

## Conexión

- **Subs:** en cada MWS822, unir el − de una bobina con el + de la otra (serie, 4 Ω). Los dos subs en paralelo al canal de sub del M5 (2 Ω). Nunca las bobinas en paralelo: quedaría 0,5 Ω.
- **Delanteros:** un coaxial por canal (canales 1 a 4).
- **Alimentación:** positivo directo a la batería con cable de 10 mm² y fusible de 40 A a menos de 30 cm de ella; masa a una parte metálica del chasis o al negativo de la batería; encendido (REM IN) desde F18 con robafusibles y fusible de 3 A.

## Ajustes iniciales del DSP

- Sub: paso bajo a 120-150 Hz y subsónico a 28-30 Hz.
- Delanteros: paso alto a 180 Hz (24 dB/oct). Un par a gama completa y el otro solo para medios (paso bajo hacia 3 kHz) para que no se pisen los agudos.

## Alternativas

- **Ahorro en el sub:** 2× Crunch GTi84 (79 € c/u en masori con 2 unidades; 99 € en magistralsound.es, mtaudio.eu y otras). Mismo volumen, menos margen. Ahorra 34-74 €. Misma caja (agujero 182 mm, fondo 77 mm).
- **Si solo caben dos coaxiales:** un par de Hertz CX 100 (48,60 €); total 280,80 €.
- **Si la guantera no tiene 43,5 mm de fondo:** Crunch DSX42 (34 mm, 33,30 € en SoloCarAudio).

## Descartados

- Kicker CompRT 8: no se vende en tiendas europeas.
- Subs de 25 cm: no caben con margen.
- JBL Stage 82: menos grave limpio en esta caja.
- ESX SXT8D2 y SXE8D2: 121-123 mm de fondo, no caben.
- Un solo sub de gama alta (Audison APS 8 D, 189 €): +3 dB sobre un sub básico; la pareja da +5 a +6 dB por poco más.
- Audison APX 4 (99 € el par): recorrido de cono de solo 1,3 mm. Focal ICU 100 (85,50 €): 49 mm de fondo. Alpine S2-S40 (69 €): sin datos de recorrido.
- Musway BTS-HD y BTA2: no aportan nada con iPhone y PC con Windows.

## Pendiente de comprobar

- Que caben cuatro coaxiales de Ø102,5 mm en la guantera, con 43,5 mm de fondo.
- Plantilla de cartón de Ø214 mm para confirmar que caben los dos subs.
- Stock real en SoloCarAudio (la web no lo muestra).
- Prueba de voltaje.

(Fuentes: ver 01_Resumen/RESUMEN-COMPLETO.md, apartado 11.)
