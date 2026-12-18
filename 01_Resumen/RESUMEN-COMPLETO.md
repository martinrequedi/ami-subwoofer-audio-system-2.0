# Sistema de audio DIY para el Citroën Ami: resumen completo

Proyecto de Papareque. Conversación del 9 de septiembre al 15 de diciembre de 2026.
Este resumen junta todo lo hablado: objetivos, medidas, decisiones (incluidas las que se cambiaron después), cálculos, problemas resueltos, pendientes y fuentes.
Lo último decidido manda: si algo de un apartado antiguo choca con «Estado actual», vale «Estado actual».

---

## 1. Estado actual (15 dic 2026)

### Lo que ya tienes
- **Ampli: Musway M5 EVO** (con DSP, 5 canales). Costó 530 €. Es la versión EVO: trae un arnés corto (20 cm) de cables abiertos, no el cable ISO de 2,5 m del M5 normal.
- Tester Fluke T5-1000.
- Impresora Prusa MK3S+ para la caja y los soportes.
- PC con Windows para configurar el DSP.

### Lista de compra vigente (precios vistos el 25 nov 2026)

| Pieza | Modelo | Cantidad | Precio | Tienda |
|---|---|---|---|---|
| Subwoofer | Musway MWS822 (20 cm, 2+2 Ω, 250 W RMS, Ø214 mm, agujero 182 mm, fondo 78 mm, Xmax lineal 10 mm) | 2 | 116,10 € c/u = 232,20 € | SoloCarAudio (España). También 102,99 € c/u en masori.de (Black Deal) y 129 € en mtaudio.eu |
| Delanteros | Hertz CX 100 (coaxial 10 cm, 4 Ω, 40 W continuos / 120 W pico, Ø102,5 mm, agujero 93 mm, fondo 43,5 mm, tweeter orientable) | 2 pares | 48,60 € el par = 97,20 € | SoloCarAudio. En masori.de, 79 € el par |
| **Total sub + delanteros** | | | **329,40 €** | Envío gratis en SoloCarAudio desde 99 € (península) |
| Bluetooth | Musway BTS | 1 | 39 € | Aznar Electrónica / monsteraudio.de (49 € en masori) |
| Fusible del cable de corriente | Portafusibles estanco ESX DFH-WP-ATC con fusible de 40 A | 1 | 13,90 € | masori.de |
| Cable de corriente | 10 mm² cobre (Four Connect Stage2), 3 m | 3 m | 14,70 € | masori.de |
| Cable de altavoz | 2×2,5 mm² cobre, 10 m | 1 | 18,99 € | masori.de |
| Encendido (REM) | Robafusibles MINI Littelfuse (FHM200BP / 0FHM0200ZP) + fusible de 3 A | 1 | ~9 € | DigiKey o similar |
| Varios | Terminales, pasamuros, bridas, termorretráctil (ya lo tienes) | | ~6 € | ferretería |

- Bluetooth y cables: unos 102 €. Sistema completo: 530 + 329 + 102 ≈ 961 €. Aparte: filamento de la caja y relleno acústico (fibra de almohada).
- Presupuesto vigente: **350 € solo para sub + delanteros** (confirmado por ti el 25 nov). Bluetooth y cables, aparte.

### Alternativas dentro de la misma lista
- **Ahorro en el sub:** 2× Crunch GTi84 (79 € c/u en masori; 71,78 € en otra ficha de masori; 99 € en magistralsound.es y mtaudio.eu). Suena igual de fuerte pero con menos margen de cono. Misma caja (agujero 182 mm, fondo 77 mm). Ahorra 34-74 €.
- **Si en la guantera solo caben 2 coaxiales:** un par de Hertz CX 100 → total 280,80 €.
- **Si la guantera no tiene 43,5 mm de fondo:** Crunch DSX42 (34 mm de fondo, 33,30 € en SoloCarAudio).

---

## 2. Objetivos y condiciones que pusiste

- Que suene **igual o mejor que tu JBL PartyBox 310 dentro del Ami** («o es igual de potente o no me renta»).
- Prioridad: el «boom» del subwoofer, que retumbe y sea profundo, pero con calidad («prefiero que suene bien a que suene súper mega fuerte»).
- Bien equilibrado, sin cuellos de botella, y sin gastar en potencia que la batería no pueda aprovechar.
- Sub moderno y fácil de encontrar (no uno antiguo).
- Componentes de **tiendas europeas, nada de eBay**.
- Solo tiene que funcionar **con el coche encendido**.
- Fuente: iPhone por Bluetooth. El cable solo si se nota la mejora (no se nota: el iPhone manda AAC y no tiene jack).
- Tú diseñas e imprimes en 3D la caja y los soportes (caja impresa por piezas y forrada con tela).
- Que no quede chapuza.
- Explicaciones no muy técnicas. Que lo revise todo yo, dos veces, sin preguntarte lo que puedo comprobar.

### Presupuesto: cómo fue cambiando
1. Septiembre: «más de 750 € imposible» (todo incluido).
2. Noviembre: 750 € en total con el ampli (530 €) ya comprado → quedaban ~220 €.
3. **25 nov (vigente): 350 € solo para sub + delanteros**; Bluetooth y cables aparte.

---

## 3. El coche: datos eléctricos y medidas

### Sistema eléctrico del Ami
- Batería de tracción de 48 V. Un convertidor DC/DC la pasa a 12 V. **La potencia de ese convertidor no está publicada** (buscado en español, inglés, francés y alemán; foros del Ami, Opel Rocks-e y Fiat Topolino). Va protegido con el fusible F7 de 50 A.
- Batería auxiliar de 12 V: VRLA 12 V 4 Ah 70 A (EN), marca Leoch / Mopar, expuesta bajo el coche. Los 70 A son corriente de arranque en frío (un golpe corto); de capacidad solo tiene 4 Ah. Sirve para los picos del bombo; lo sostenido lo da el convertidor.
- Fusibles tipo **MINI**.

### Fusibles relevantes (caja de fusibles del Ami)
| Fusible | Valor | Función | Notas |
|---|---|---|---|
| F3 | 15 A | Bomba del lavaparabrisas | |
| F7 | 50 A | Batería / convertidor DC/DC | Todo el lado de 12 V del coche |
| F12 | 15 A | Limpiaparabrisas, +batería permanente | Columna central arriba. Tiene corriente siempre: descartado (vaciaría la batería) |
| **F18** | 15 A | Limpiaparabrisas, +después de contacto | Caja inferior, columna izquierda, el azul de arriba. **Medido por ti: 0 V con la llave quitada, ~14 V (14-14,15 V) con el coche encendido.** El contacto de entrada (el que da corriente) es el **más cercano al conductor** |

### Medición con el Fluke T5-1000 (problema resuelto)
- Al principio no marcaba nada: en tensión el T5 se usa con las dos puntas (roja y negra) y el selector en V; se mide entre un contacto del fusible y masa, o con el modo de detección. Resuelto: F18 da 14 V en DC con el coche encendido y nada con la llave quitada.
- Sacar el fusible: con la mano no salía; con alicates o el extractor de fusibles, tirando recto hacia fuera. No importa el sentido al volver a meter un fusible MINI. Lo volviste a poner y todo funcionaba.

### Hueco del subwoofer (detrás de los asientos)
- Primero se pensó en el hueco del copiloto (35 cm de fondo, hasta 41 cm de alto por un tope, 24-25 cm de ancho). Después decidiste **el hueco detrás de los asientos**.
- Tus medidas a mano: ~61 cm de ancho, 20 cm de fondo abajo y 15 cm arriba, 28 cm de alto junto al asiento y 23 cm junto a la pared.
- **Escaneo 3D (Scaniverse, 7 nov 2026; precisión ±5 mm)**, analizado:
  - ~61 cm de ancho; hueco de 13 cm de fondo (pared trasera al plano de la pared); altura 23-25 cm atrás, subiendo hasta ~27-27,5 cm delante en el centro (25-26 cm en los lados).
  - Respaldo del asiento: 20 cm de la pared trasera en el suelo y 15 cm a 28 cm de altura.
  - Volumen bruto hasta el asiento: ~29 L.
  - Caja impresa (paredes de 12 mm + 2 mm de tela + 4 mm de holgura): **13,3 L interiores dejando 4 cm de aire delante de los conos** (14,8 L con 3 cm; 11,9 L con 5 cm).
  - Altura libre de la cara frontal según la posición U (cm desde el centro): 25,0 (−30), 26-27 (−25 a −15), 27,5 (−10 a 0), 27-26,5 (5 a 15), 26-25 (20 a 25).
  - Círculo más grande que cabe en el frontal: Ø28,4 cm (4 cm de aire, ≥1,5 cm detrás de la pestaña), Ø27,4 (≥3 cm), Ø25,4 (≥7 cm).
  - **Qué cabe:** dos subs de Ø214 mm (GTi84 / Musway) en fila, con 3-5 cm de aire; centros válidos U −26 a 19 cm, a 12-17 cm de altura. Alpine S2-W8 (Ø196, 94 mm de fondo): también dos. **Un sub de 25 cm (Audison APS 10 D, Ø270) solo cabe dejando 2 cm de aire: sin margen, descartado.**
  - Las tiras LED que había durante el escaneo se quitan; no cuentan.
- Material de la caja: impresa en 3D (estimación 2,3-2,9 kg de PETG para toda la caja); no usar PLA cerca del sol (se deforma); la caja debe ser hermética y rígida; el ampli no se monta sobre la caja del sub (lo dice el manual) y necesita ventilación.

### Delanteros (guantera)
- Van en la guantera, con poco hueco y fondo: **5,25" no cabe**; tamaño 10 cm (4") y fondo ~45 mm como máximo.
- Detrás de cada coaxial: hueco abierto hacia el salpicadero o 2-3 L de aire (en 1 L la resonancia sube a 173 Hz y suena nasal).
- Pendiente: medir si caben 4 de Ø103 mm con 43,5 mm de fondo.

---

## 4. Ampli Musway M5 / M5 EVO (del manual oficial)

- Canales 1-4: 4 × 45 W RMS a 4 Ω, 4 × 50 W a 3 Ω (altavoces de 3-4 Ω).
- Canal 5 (sub): 180 W a 4 Ω, 300 W a 2 Ω (mínimo 2 Ω).
- Bluetooth solo con dongle: BTS, BTS-HD o BTA2. Entrada AUX RCA de 2-6 V (el móvil se queda corto). Óptica Toslink PCM 96/24.
- Funciona de 7,5 a 17 V. Consumo en reposo 1 A; apagado <0,1 mA (no hace falta relé).
- Fusible interno de 40 A. **El manual pide un fusible adicional en el cable de 35-50 A a menos de 30 cm de la batería.**
- Cable de corriente: 6 mm² hasta 1,2 m; 10 mm² de 1,2 a 3,1 m; 16 mm² de 3,1 a 4,9 m. Masa del mismo grosor y lo más corta posible, a chasis.
- Esperar ~8 s tras dar corriente antes del encendido. Modos de encendido SPK / REM; REM IN de 5 a 15 V.
- DSP: cortes de 6 a 48 dB/oct, ecualizador paramétrico de 31 bandas, retardo por canal, 6 presets, subsónico, realce de graves. Software para Windows por micro-USB.
- Medidas 150 × 45 × 105 mm, 1 kg. No montarlo sobre la caja del sub.
- Incluye (M5 normal): arnés ISO de 20 pines, adaptadores de sub de 4 pines (dos + y dos −), adaptador REM de 2 pines, fusible de 40 A de repuesto y llave Allen de 4 mm. En el **EVO** el arnés es corto, de 20 cm con cables abiertos (comprobar que vengan los adaptadores de sub y REM en la caja).

### Arnés del M5 EVO (decidido el 3 dic)
- **No hace falta comprar el arnés ISO del M5 normal**: el Ami no tiene radio ni conectores ISO; habría que cortarlo igualmente.
- El arnés corto del EVO es el correcto: de cada par sale el cable de altavoz 2×2,5 mm² hasta cada coaxial. Las entradas de señal del arnés no se usan (la música entra por Bluetooth): aislarlas una a una y recogerlas.
- Para que no quede chapuza: empalmes a tope crimpados con crimpadora de verdad (o soldadura; Wago dentro de una cajita también vale), termorretráctil encima, empalmes escalonados, cada par etiquetado (izq/der, canal 1-4), mazo con cinta de tela o funda trenzada, y polaridad + / − correcta en los cuatro coaxiales.

---

## 5. Plan eléctrico definitivo

- **Positivo del ampli directo al borne + de la batería auxiliar de 12 V** con cable de 10 mm² (aclarado por ti el 25 nov: va enchufado directo a la batería; el robafusibles es solo para el REM).
- **Fusible de 40 A en portafusibles estanco a menos de 30 cm de la batería**, en el propio cable. No quita potencia (el ampli lleva dentro otro de 40 A); protege el cable si se pela y toca metal. Es lo único que no se debe quitar.
- **Masa**: cable del mismo grosor, lo más corto posible, a una parte metálica del chasis o al negativo de la batería (la carrocería del Ami es de plástico).
- **Encendido (REM IN)**: robafusibles MINI en **F18** con fusible de **3 A** en el circuito nuevo; interruptor del ampli en REM. Así solo funciona con el coche encendido (clave con una batería de 4 Ah).
- El ampli mejor cerca de la batería / delante (tramo corto de 10 mm²), y el cable de sub hacia atrás.
- Cargadores y ventiladores extra: aparcado («de momento me la suda»). Si se hace: en otro robafusibles (F3 si marca 0 V con el coche apagado) con fusible de 5 A.

### Consumo estimado
- Con todo el equipo: ~5 A con música alta; ~10 A a tope con música muy cargada de graves; picos cortos de hasta ~40 A (los cubre la batería).
- Cálculos antiguos (1 sub a 4 Ω / 2 subs a 2 Ω, 13,8 V, rendimiento 85 %, 1 A en reposo): música alta ~4 / 5 A; muy comprimida ~7 / 9,5 A; bajo sostenido ~13 / 18 A; pico con tono puro ~25 / 35 A.
- A igual volumen, dos subs gastan lo mismo o menos que uno.
- La batería de 4 Ah sola, a 10 A, duraría unos 15-20 minutos: quien la recarga con el coche encendido es el convertidor.

### Pruebas de voltaje
- **Prueba previa (antes de comprar los altavoces):** con el cable del ampli instalado, conectar dos bombillas H7 de 55 W (~10 A) entre ese cable y masa, con el coche encendido. Si a los 10 minutos el tester marca **13 V o más**, el convertidor da para todo. Ojo: las bombillas queman.
- **Prueba con el equipo montado:** música alta, tester en los bornes del ampli. ≥13 V bien; por debajo de 12,5 V de forma sostenida, bajar volumen (el convertidor no repone lo que se gasta).

---

## 6. Conexión de los altavoces

- **Subs MWS822 (doble bobina 2+2 Ω):** en cada sub, unir el − de una bobina con el + de la otra (serie → 4 Ω). Los dos subs en **paralelo** al canal de sub del M5 → 2 Ω → 300 W. **Nunca** las bobinas en paralelo (0,5 Ω: el ampli se protege o se daña).
- El adaptador de sub de 4 pines trae dos + y dos −: con dos subs, un par para cada uno.
- **Delanteros:** un coaxial por canal (1 a 4).

### Ajustes iniciales del DSP
- Sub: paso bajo a 120-150 Hz; subsónico a 28-30 Hz. (Con un solo sub se había propuesto paso bajo a 80 Hz.)
- Delanteros Hertz CX 100: paso alto a **180 Hz, 24 dB/oct** (para que el cono no pase de sus 2,3 mm); 150 Hz solo si el altavoz queda abierto por detrás. Un par a gama completa y el otro solo medios (paso bajo hacia 3 kHz) para que no se pisen los agudos.
- Retardo por canal para centrar el sonido delante de ti (vas sentado a un lado); ecualizador para corregir el grave algo «hinchado» de la caja pequeña (Qtc ≈ 1,0).

---

## 7. Cálculos acústicos

Simulador propio (parámetros Thiele-Small, caja sellada y reflex), scripts en `05_Calculos_y_scripts`. Niveles a 1 m al aire libre (semiespacio), a la tensión máxima del M5 (26,8 V a 4 Ω, 24,5 V a 2 Ω). Dentro del Ami hay que sumar la ganancia de la cabina (estimación, no medida).

### Un sub frente a dos (run2 / run3)
| Configuración | Qtc / fc | 35 Hz | 40 | 50 | 60 | 80 | 100 | Recorrido máx. | vs A grave (tope/limpio) | vs A pegada |
|---|---|---|---|---|---|---|---|---|---|---|
| A: 1× GTi84, 12,1 L, 4 Ω 180 W | 0,86 / 58 | 97,0 | 99,2 | 102,5 | 104,7 | 106,5 | 107,0 | 10,2 mm (lineal 7,5 / tope 15) | ref | ref |
| B: 1× MWS844, 12,1 L, 2 Ω 300 W | 0,81 / 55 | 99,2 | 101,3 | 104,4 | 106,3 | 108,1 | 108,6 | 13,4 (10/15) | +1,9 / +2,5 | +1,6 |
| C: 1× Alpine S2-W8D4, 12 L, 2 Ω 300 W | 0,84 / 61 | 97,9 | 100,1 | 103,5 | 106,0 | 108,6 | 109,4 | 12,6 (13/20) | +1,0 / +3,0 | +2,3 |
| D: 2× GTi84, 5,6 L c/u, 2 Ω 300 W | 1,07 / 72 | 99,0 | 101,5 | 105,7 | 108,8 | 112,4 | 113,3 | 6,8 (7,5/15) | +2,9 / +4,9 | +6,1 |
| D': 2× GTi84, 6,4 L c/u | 1,02 / 69 | 99,7 | 102,2 | 106,2 | 109,2 | 112,4 | 113,1 | 7,2 | +3,5 / +5,5 | +6,0 |
| F: 1× JBL Stage 82 (datos del Stage 810), 12,1 L | 0,54 / 63 | 97,3 | 99,0 | 101,8 | 103,8 | 106,5 | 108,2 | 12,0 (6/12) | −0,4 / −2,2 | +0,6 |
| G: 1× Audison APS 8 D, 12,1 L, 2 Ω | 0,73 / 55 | | | | | | | 13,9 (8,8) | ~+3 | |

- Dentro del coche (regla +12 dB/oct por debajo de 90 Hz): A ≈ 113 dB, B ≈ 115, C ≈ 114, D ≈ 116 dB (35-60 Hz).
- **Reflex descartado:** daba +4 a +6,5 dB a tope, pero el aire del tubo iría a 45-60 m/s (ruido de soplido). Sellada es lo correcto.
- Un 10" (APS 10 D) daría casi el mismo grave profundo que 2× GTi84 (297 vs 291 cm³ de aire desplazado), menos pegada, cuesta 229 € y no cabe con margen.

### Parejas de 20 cm (run4), 300 W a 2 Ω, 5,6 L por sub
| Pareja | 35 Hz | 40 | 50 | 60 | 80 | 100 | 150 | Recorrido a tope |
|---|---|---|---|---|---|---|---|---|
| 2× Musway MWS822 | 99,4 | 101,8 | 105,7 | 108,7 | 112,3 | 113,3 | 112,4 | 6,8 mm (68 % del lineal) |
| 2× Crunch GTi84 | 99,0 | 101,5 | 105,7 | 108,8 | 112,4 | 113,3 | 112,8 | 6,8 mm (90 %) |
| 2× Hifonics ZST8D2 | 99,0 | 101,2 | 105,0 | 108,0 | 111,8 | 112,8 | 110,1 | 6,4 mm (64 %) |
| 2× Alpine S2-W8D2 | 98,5 | 100,7 | 104,5 | 107,4 | 111,2 | 112,9 | 112,5 | 6,6 mm (51 %) |

- Todas a ≤1,5 dB entre sí: el techo lo ponen los 300 W y los litros, no el sub.

### Litros por sub (run5)
- Cada litro extra por sub ≈ +0,7 dB de grave profundo: 6,4 L +0,7 dB; 7,4 L +1,4; 8 L +1,6; 10 L +2,4; 12 L +3,2 dB.
- Por encima de ~7 L por sub el GTi84 se sale de su recorrido lineal; el MWS822 aguanta hasta ~12 L.
- Para ganar litros: relleno de fibra y 3 cm de aire delante de los conos en vez de 4.

### Consumo con música (run6 / run7)
- Potencia necesaria para 100 dB a 1 m: a 50 Hz, 1 sub ~12 W vs 2 subs ~20-27 W; a 80 Hz, 1 sub 14-20 W vs 2 subs 2-5 W.
- Con música de graves al borde del recorte: 1 sub 0,7-1,7 A de media en el canal de sub; 2 subs 1,2-2,1 A. Con bombo de 50-90 Hz, la pareja necesita la mitad de potencia para el mismo volumen.

### Delanteros Hertz CX 100 (run8, con la ficha oficial)
- Parámetros: Re 3,1 Ω, Fs 100 Hz, Qts 0,80, Vas 2 L, Bl 3,3, Mms 5,1 g, Ø membrana 86,5 mm, Xmax 2,3 mm.
- Sensibilidad real calculada: ~85 dB con 1 W (89-90 dB con 2,83 V); Hertz anuncia 92 dB.
- Un altavoz a 45 W: ~104 dB a 1 m. Un par: ~107-110. Dos pares: ~110-112 dB (estimación prudente usada: 109-112).
- Recorrido: con paso alto a 120 Hz llega a 3,1 mm (pasa de 2,3); a 150 Hz, 2,1 mm (2,6 en caja de 2 L); a 180 Hz, 1,5 mm (1,9 en 2 L). → paso alto a 180 Hz.
- Caja cerrada: 1 L → fc 173 Hz, Qtc 1,39; 2 L → 141 Hz, 1,14; 3 L → 129 Hz, 1,04; 4 L → 122 Hz, 0,98.

### Comparativa con altavoces JBL
- JBL PartyBox 310: 240 W RMS enchufada, dos woofers de 6,5" y dos tweeters de 2,5"; **104,4 dB a 1 m medido por RTINGS**.
- JBL Xtreme 3: 91 dB medido por RTINGS.
- Tu equipo (estimación, no medida): graves claramente por encima de la PartyBox; voces con dos pares de CX 100 ~109-112 dB a 1 m.

---

## 8. Historia de las decisiones (qué se propuso y por qué cambió)

1. **9 sep – inicio.** Querías sub en el hueco del copiloto y agudos en las piezas de plástico junto al parabrisas (soporte diseñado por ti, como el de la foto). Tu idea inicial (captura de WhatsApp): iPhone → transmisor 1Mii B03 → ampli Pioneer GM-D8601 → sub NVX VCW84v3 en caja impresa, y una JBL Xtreme 2 por Bluetooth. El chaval de la foto (Massimiliano, Instagram) te dijo: robafusibles en uno de los fusibles azules de 15 A «bajo llave», su sistema consume 6-7 A (~60 W).
   - Mi respuesta: con solo tweeters sonaría mal (faltan medios) → coaxiales; el Pioneer monobloque pide demasiado para un robafusibles; la JBL por Bluetooth daría eco; nada de PLA junto al parabrisas.
2. Querías algo igual de potente que tu PartyBox 310 (la has metido en el Ami). Propuse kit con **Musway M5** (4×45-50 W + 180-300 W, DSP), sub Musway MWS822, coaxiales 10 cm (Hertz DCX 100.3) y alimentación directa a batería; ~800-950 €.
3. Tope de 750 €. Encontramos los fusibles del Ami: F18 (15 A, después de contacto) es el bueno; F12 siempre tiene corriente (descartado); F7 50 A es el convertidor.
4. **Decidiste robafusibles en la caja de fusibles** (sin relé). Estudio para ~10 A: M5, coaxiales sensibles, sub 8" de 4 Ω, receptor Bluetooth AAC (el iPhone solo manda AAC; el cable no compensa).
5. Preguntaste si 120 € de sub era poco. Medición de F18 con el Fluke (14 V solo con el coche encendido). Preguntaste por bajar el limpiaparabrisas / no usarlo: decidiste bajar mucho el volumen si usas el limpia.
6. Lista «definitiva» de entonces: robafusibles en F18, **JBL Stage 82** (reflex), **Hertz DCX 100.3**, M5 EVO, Musway BTS. Preguntaste por fusible de 14-15 A en el robafusibles: decidiste poner uno igual o menor que el original y cambiarlo si salta.
7. Robafusibles: el DigiKey FHM20200ZPA era ATO (normal) y necesitabas **MINI** → Littelfuse 0FHM0200ZP / FHM200BP (máx. 10 A). Se explicó por qué en el robafusibles se pone otro fusible y no rompe nada.
8. M5 normal vs EVO: entonces se recomendó el EVO (arnés corto) porque el Ami no tiene radio.
9. Te pareció desproporcionado 530 € de ampli y ~100 € en altavoces (regla 30 % ampli / 40 % altavoces). Tu amigo decía «cuanto más grande el sub, mejor». Revisado.
10. Comparativa con JBL Xtreme 2 y PartyBox 310. **PDF del plan (4 nov).**
11. **Otro chat («Cableado y amplificador Museway»), 4-8 nov:** con el M5 ya comprado; batería 70 A (arranque) / 4 Ah; decidiste **alimentar el ampli directo de la batería** (10 mm², fusible 40 A estanco a <30 cm, REM desde F18 con robafusibles y fusible de 3 A); delanteros en la guantera (5,25" no cabe → Hertz CX 100); allí se llegó a proponer Focal P 25 DB y luego Audison APS 10 D (10"), antes del escaneo.
12. **8 nov: escaneo 3D del hueco detrás de los asientos.** Recomendé 2× Kicker CompRT 8 → error: no se vende en tiendas europeas y se salía del presupuesto.
13. **25 nov (mañana): todo desde cero con mercado europeo, 750 € total.** Lista: 1× Crunch GTi84 + Crunch GTS42 + Musway BTS + cableado (~741 €), con mejora a 2× GTi84.
14. **25 nov (tarde): presupuesto 350 € solo sub + delanteros** → **2× Musway MWS822 + 2 pares de Hertz CX 100 = 329,40 €** (lista vigente).
15. **25 nov:** aclaraste que el ampli va directo a la batería y que el robafusibles es solo para el REM. Confirmado; el fusible de 40 A del cable se mantiene.
16. **3 dic:** tienes el **M5 EVO**; no comprar el arnés ISO del normal; cómo empalmar sin chapuza.
17. **15 dic:** guardar todo en una carpeta (esta).

---

## 9. Componentes estudiados y descartados

### Subwoofers
| Modelo | Precio visto | Motivo |
|---|---|---|
| Kicker CompRT 8 | solo tiendas de EE. UU. | No se vende en Europa; dos se salían de presupuesto |
| Audison APS 10 D (10") | 229 € | No cabe con margen; mismo grave que 2×8" |
| Rockford R2SD-10, Musway MWS1022/1044, Hifonics ZST10 (10") | 119-149 € | No caben con margen |
| Focal P 25 DB / P 25 F (10") | ~199 € | Antes del escaneo; marcado como descatalogado en una base de datos |
| JBL Stage 82 | 70-76 € | Pensado para caja mayor o reflex; menos grave limpio aquí |
| Hifonics MRW84 | 62 € | 105 mm de fondo, demasiado justo |
| Hifonics ZXS8D2 | 84,60 € | 125 mm de fondo, no cabe |
| ESX SXT8D2 / SXE8D2 | | 121-123 mm de fondo, no caben |
| Pioneer TS-A2000LD2 | 93-100 € | Recorrido de cono muy corto (2,3 mm) |
| Audio System Carbon 08 / R08 Flat | 74-79 € | Datos publicados incoherentes / Xmax 4 mm |
| Alpine S2-W8D4 | 119 € (SoloCarAudio), 159 € (masori) | Bueno; dos GTi84 o MWS822 dan más |
| Musway MWS844 | 102,99 € | Bueno; como sub único |
| Audison APS 8 D | 179-189 € | +3 dB sobre uno básico; la pareja da +5-6 dB |
| Eton PW8 / MW8 Flat, ESX QXS8D4, Hifonics ZST8, Rockford P3SD4-8, Focal P20FSE, Helix IK S8 | 103-215 € | Más caros sin ventaja en este hueco |
| Crunch GTi84 | 71,78-99 € | Alternativa barata válida (menos margen) |
| NVX VCW84v3 (de tu esquema inicial) | | Sustituido |

### Delanteros 10 cm
| Modelo | Precio | Motivo |
|---|---|---|
| Hertz DCX 100.3 | 52,90-54,90 € | Solo 30 W RMS |
| Crunch GTS42 | 37,91-42,30 € | Elegido en la lista de 220 €; superado por el CX 100 con 350 € |
| Crunch GTi42 / DSX42 | 28,80 / 33,30 € | DSX42 = plan B si falta fondo (34 mm) |
| Ground Zero GZIF 4.0 / GZTF 4.0X | 49-52 € | GZTF 51 mm de fondo |
| Focal ACX 100 / ICU 100 | 48,81 / 81,75-85,50 € | ICU 100 49 mm de fondo |
| Alpine S2-S40 | 69-88 € | Sin datos de recorrido |
| Audison APX 4 | 89-99 € | Recorrido de cono de solo 1,3 mm |
| Hertz CK 130 (5,25") | ~177 € | No cabe en la guantera |

### Bluetooth
- Musway BTS (39 €): elegido. BTS-HD (79-99 €): añade aptX, que el iPhone no usa. BTA2 (89 €): control por app, no hace falta con PC Windows. 1Mii B03 (93 €): sustituido por el dongle del ampli.

### Amplis estudiados al principio
- Pioneer GM-D8601 (monobloque, demasiado consumo para robafusibles), Musway M4 / M4nano / MINI4S, Ground Zero GZDSP 4-80X, Alpine KTA-450, Dayton DSP-408. Elegido y comprado: **Musway M5 (EVO)**.

---

## 10. Pendientes

1. Medir la guantera: ¿caben 4 coaxiales de Ø103 mm con 43,5 mm de fondo? (si solo 2 → un par; si falta fondo → Crunch DSX42).
2. Plantilla de cartón de Ø214 mm para comprobar en el hueco que caben los dos subs.
3. Confirmar stock del MWS822 y del CX 100 en SoloCarAudio (la web no lo muestra); si no, masori / mtaudio.
4. Prueba de voltaje con bombillas H7 antes de comprar los altavoces; prueba con el equipo montado.
5. Comprobar que en la caja del M5 EVO vienen los adaptadores de sub (4 pines) y REM (2 pines).
6. Diseñar e imprimir la caja (dos agujeros de 182 mm, una cámara, relleno) y los soportes de la guantera.
7. Configurar el DSP con los ajustes iniciales y afinar.
8. (Aparcado) Tomas extra para ventiladores y cargador rápido.
9. (Ofrecido) Plano de la caja con los dos agujeros para imprimir.

---

## 11. Fuentes

- Manual Musway M5: https://musway.de/assets/m5.pdf  ·  copia: https://rgsound.it/prodotti/atch/n_20250418123712_M5.pdf
- Musway M5 EVO y dongles (masori): https://masori.de/en/products/musway-m5evo-5-channel-dsp-amplifier
- Musway MWS822: https://www.solocaraudio.com/subwoofer-de-8/8157-musway-mws822.html · https://masori.de/en/products/mws822-mws844 · https://mtaudio.eu/en/products/musway-mws822-20cm · https://loudspeakerdatabase.com/MUSWAY/MWS822
- Hertz CX 100: https://solocaraudio.com/altavoces-coaxiales-de-4/7563-hertz-cx-100.html · https://shop.tchernovaudio.com/upload/iblock/403/Hertz_CX100_Tech_Sheet_rev18A.pdf · https://loudspeakerdatabase.com/Hertz/CX_100 · https://masori.de/en/products/cento-cx-100
- Crunch GTi84: https://masori.de/en/products/crunch-gti84-8-inch-shallow-subwoofer · https://masori.de/en/products/gti84 · https://magistralsound.es/product/crunch-20-cm-flat-subwoofer-gti-84/ · https://mtaudio.eu/en/products/gti84 · https://loudspeakerdatabase.com/CRUNCH/GTi84
- Crunch GTS42: https://masori.de/en/products/crunch-gts42-4-inch-coaxial-speaker · https://www.solocaraudio.com/altavoces-coaxiales-de-4/7041-crunch-gts-42.html
- Hifonics ZST8D2: https://loudspeakerdatabase.com/HiFonics/ZST8D2 · https://www.solocaraudio.com/subwoofer-de-8/8082-hifonics-zst8d2.html
- ESX SXT8D2: https://loudspeakerdatabase.com/ESX/SXT8D2 · ESX SXE8D2: https://loudspeakerdatabase.com/ESX/SXE8D2
- Subs de 8" en SoloCarAudio: https://www.solocaraudio.com/119-subwoofer-de-8
- Coaxiales de 4" en SoloCarAudio: https://www.solocaraudio.com/88-altavoces-coaxiales-de-4
- Musway BTS: https://www.aznarelectronica.com/p7723412-musway-bts.html · https://www.monsteraudio.de/musway-bts-usb-bluetooth-dongle-fuer-verstaerker-audiostreaming.html · https://masori.de/en/products/musway-bts-amplifier-accessories
- Musway BTS-HD: https://masori.de/en/products/musway-bts-hd-bluetooth-usb-dongle-amplifier-accessories
- Portafusibles ESX DFH-WP-ATC: https://masori.de/en/products/dfh-wp-atc
- Cable 10 mm²: https://masori.de/en/products/four-connect-stage2-10mm2-ofc-ultra-flex-meterware-10mm2-power-cable
- Cable de altavoz 2×2,5 mm²: https://masori.de/en/products/2x2-5mm-ofc-lautsprecherkabel-10m-1
- Envíos masori: https://masori.de/en/pages/faq-and-help
- Fusibles del Citroën Ami: https://fuseboxinfo.com/index.php/cars/21-citroen/4472-citroen-ami-2023-fuses · https://fusible.info/citroen/diagrama-de-fusibles-citroen-ami-2020-2022
- Guía de uso del Citroën Ami: https://service.citroen.com/ACddb/modeles/ami.o2c/eGuide_o2c_ed01-20/pdfs/9999_9999_307_fr-FR.pdf
- Batería Leoch 12 V 4 Ah 70 A: https://dehoevemultipower.nl/en/product/leoch-bike-12v-4ah-startaccu-ebx5l-bs
- Foros: https://www.speakev.com/threads/citroen-ami-ev-2021.174335/ · https://www.topolino-forum.de/forum/thread/250-richtige-boxen-im-fahrzeug-keine-bluetooth-lautsprecher/ · https://www.topolino-forum.de/forum/thread/14-zus%C3%A4tzliche-heizung/ · https://forums.automobile-propre.com/topic/batterie-citroen-ami-24984/
- JBL PartyBox 310 (RTINGS): https://www.rtings.com/speaker/reviews/jbl/partybox-310 · comparativa con Xtreme 3: https://www.rtings.com/speaker/tools/compare/jbl-xtreme-3-jbl-partybox-310/18599/19644
- Focal P 25 DB (ficha): https://12volt-shop.com/media/productattach/s/u/sub_p_25_db-technical_sheet.pdf
- Hertz DCX 100.3: https://loudspeakerdatabase.com/Hertz/DCX_100.3
- Musway M5 en España (inicio): https://www.tamscar-audio.es/amplificadores/18356-musway-m5.html
