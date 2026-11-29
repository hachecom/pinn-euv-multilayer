# Análisis integral del tratamiento de incertidumbres en la tesis

> Documento interno (español). Fuente: búsqueda sistemática de "uncertaint / error / accuracy / precision / standard deviation / resolution / calibration / noise / systematic / estimated / approximate" en todo el texto de la tesis, más lectura completa de los pasajes (caps. 3, 4, 5, 6, 7, apéndices) y comparación con OE2016 y SPIE2015. Páginas = numeración impresa de la tesis (PDF = impresa + 16).
> Lo que **no aparece** en el texto se marca "no encontrado": busqué `footprint, misalign, alignment, offset, divergence, linearity, saturat, angular accuracy` sin resultados. Las letras griegas se pierden en la extracción de texto, así que las citas se contrastaron con las imágenes de las páginas clave (Tablas 5.1, 5.2, Figs. 5.10–5.13, 5.18).

## 1. Resumen ejecutivo

1. **El único número de incertidumbre de la reflectancia (0.5 %) se declara, no se deriva.** La pág. 54 explica **cómo se propaga** a δ y β (curva ±0.5 %, reajuste, excursión), pero en ninguna parte (tesis, OE2016, SPIE2015) se explica **de dónde sale el 0.5 %**, si es relativo o absoluto, ni si cubre todo el rango dinámico (1 → 1e-4). **Procedencia según la autora (recuerdo, 2026-11-29):** el error se obtuvo de la propia medición, aplicando la Ec. 5.2 en cada ángulo y cada energía (propagación de las señales; un solo scan, sin repeticiones), y es un error relativo; la autora también lo recuerda como el error informado por el personal de BEAR/ELETTRA. Como la propagación daría un error por punto que crece al bajar R (resta de fondo), el 0.5 % debe leerse como valor representativo/mínimo, no como cota en todo el rango. Los errores por punto no se conservaron; el texto lo llama solo "experimental error" y no lo atribuye al beamline. Pendiente: confirmar con la documentación de BEAR o con A. Giglia qué cubre exactamente (¿reproducibilidad del flujo/normalización?, ¿relativo?).
2. **La incertidumbre de δ y β se describe con tres recetas en páginas contiguas, sin decir cómo se combinan**: (a) excursión ±0.5 % de la curva (pág. 54, "for each value"), (b) desviación estándar entre solo **3 muestras** (pág. 55, Tabla 5.2), (c) a 454.2 eV, SD entre dos procedimientos de ajuste (pág. 61). Es posible que (a) dé la barra de cada muestra y (b) combine las tres, pero el texto no lo dice, y la nota al pie de la Tabla 5.2 solo habla de "estimated error".
3. **La conclusión afirma "incertidumbre del 10 %"; la Tabla 5.2 no lo respalda uniformemente**: de las 26 incertidumbres relativas calculables, 12 son ≤ 10 %; el rango va de 2.5 % a 43 % (y δ a 454.2 eV es "0.0000(1)", relativa indefinida).
4. **Las incertidumbres de los parámetros del modelo (espesores, rugosidades, capas fijas) no se propagan.** Se fijan en promedios y se tratan como exactos.
5. **El error de modelo se reconoce cualitativamente** ("introduced systematic errors") **pero no se cuantifica**; tampoco hay figura de mérito ni bondad de ajuste reportadas.
6. **El reflectómetro LPP (cap. 6) no tiene incertidumbre de reflectancia**; se usa explícitamente de forma cualitativa.

## 2. Inventario por variable

Leyenda de "derivación": ✔ explicada, ◐ parcial, ✘ no explicada.

### 2.1 Reflectancia medida en BEAR (cap. 5.3, pág. 47–48)

| Aspecto | Qué dice el texto | Derivación |
|---|---|---|
| Error de R | "estimated to be of the order of 0.5 %" (pág. 48) | ✘ sin origen, sin aclarar relativo/absoluto |
| Fórmula de R | Ec. 5.2: R = (I_R−B_R)/(I_SR−B_SR) ÷ (I_D−B_D)/(I_SD−B_SD) | ✔ resta de fondo y normalización con malla de oro; **no se propaga a σ_R** |
| Repetibilidad | "only a single scan … half an hour per energy" | ✔ reconoce que no hay repeticiones |
| Ruido a R bajo | "up to where the reflectance signal-to-noise ratio was significant" (pág. 47) | ◐ criterio cualitativo de corte angular (12–30° para E > 82.5 eV) |
| Polarización | Medida a 100, 285, 650 eV: 95 %, 97 %, 97 % (pág. 47); SPIE: efecto de cambios <10 % "small trivial correction" | ◐ afirmación sin números en SPIE |
| Armónicos de orden superior | Filtros (In, Al, Si, Ag, Sn) | ✘ contaminación residual no cuantificada |
| Ángulo (cero, paso, error) | Paso mín. 0.125°, máx. 2° | **no encontrado** (error angular, offset de cero) |
| Energía | E/ΔE ≈ 3000 del beamline | ◐ resolución sí; calibración/incertidumbre en energía: no encontrado |
| Huella del haz (30×100 µm) a ángulos rasantes | no encontrado | ✘ |
| Linealidad del fotodiodo AXUV-100 | no encontrado | ✘ |

Observación: el 0.5 % se aplica como un desplazamiento **global** (+0.5 %/−0.5 % a "cada punto", pág. 54). Debe ser multiplicativo (la FOM usa ln R; sumar 0.005 a R ~ 1e-4 lo haría negativo). Eso lo convierte en un error de **escala global**, que no describe el ruido punto a punto visible a R ~ 1e-4 (Figs. 5.10, 5.18).

### 2.2 Espesores (cap. 4.2, 5.2.1; Tabla 5.1)

| Variable | Valor y error | Cómo se obtuvo | Derivación |
|---|---|---|---|
| QCM | sin error | solo guía en tiempo real; requiere calibración, tooling factor (pág. 32–33) | ✔ se descarta como medida final |
| Perfilómetro | 21.7 ± 2.2, 48.0 ± 3.7, 102.0 ± 0.8 nm | "mean value of all the measurements [along the step] with its standard deviation" (pág. 33) | ✔ SD de varias medidas; mezcla variación espacial del escalón, rugosidad y ruido del instrumento; N no indicado |
| Elipsometría (VASE) | 22.7, 48.5, 102.9 ± 0.1 nm | Modelo Cauchy + Tauc-Lorentz, 3 ángulos, 250–1700 nm (SPIE pág. 3). Pág. 35 cita sensibilidad "≈ 0.1" (unidad perdida en la extracción; revisar si es Å o nm) | ✘ el ±0.1 nm no se explica (¿intervalo de confianza del ajuste?, ¿sensibilidad nominal?) |
| Acuerdo entre técnicas | "agree within 1 nm" | ✔ chequeo cruzado entre métodos independientes (es el mejor control de incertidumbre sistemática del documento) | ✔ |

Notar que la elipsometría (±0.1) y el perfilómetro (±0.8 a ±3.7) difieren entre 0.5 y 1.0 nm (22.7 vs 21.7; 48.5 vs 48.0; 102.9 vs 102.0) y son compatibles dentro de la barra del perfilómetro; el ±0.1 de SE por sí solo no explica esa diferencia, así que probablemente no es toda la incertidumbre del espesor.

### 2.3 Rugosidad superficial (AFM, cap. 4.3, 5.2.1)

- Valores: RMS 0.37 ± 0.01, 0.59 ± 0.05, 0.69 ± 0.02 nm; Ra 0.29/0.43/0.54 ± 0.01–0.02 nm.
- Cómo se obtuvo la barra: **no se explica** (¿SD entre varias áreas?, ¿error del software XEI?). Una sola área de 2×2 µm, 256×256 px (~7.8 nm/px), punta de ~1 nm.
- No se discute: ventana espacial del AFM vs. la de la rugosidad "efectiva" a EUV/SXR (σ de Névot–Croce); convolución por punta; que "roughness/diffuseness" en el modelo (σ_i) es rugosidad + interdifusión indistinguibles (pág. 53), por lo que el AFM solo acota la superficie.
- Rugosidad del sustrato: "specified approximately 0.25 nm" (pág. 54): valor nominal del fabricante, sin error.

### 2.4 Parámetros del modelo óptico (cap. 5.5.1)

| Parámetro | Valor | Cómo se fijó | Incertidumbre reportada |
|---|---|---|---|
| d_TiO2 | ≈ espesores de la Tabla 5.1 | ajuste, "in agreement with ellipsometry and profilometer" | ninguna |
| d_SiO2 | ≈ 2 nm | "estimated" de la reflectancia | ninguna |
| d_C (contaminación) | ≈ 0.6 nm | idem; existencia confirmada por XPS | ninguna |
| σ_i de cada interfaz | no listados | rango mínimo que permite convergencia, luego promedio | ninguna |
| Interlayers int1/int2 | 0.4 y 1 nm | "evaluating thickness values that allowed convergence of the fittings for the three samples" (pág. 60) | ninguna |
| Constantes del Si y de SiO2 | tabuladas (CXRO/IMD) | — | ninguna |
| Densidad TiO2 para comparar con CXRO | 3.7 g/cm³ | supuesta | ninguna |

Procedimiento en dos etapas: (1) ajuste libre de d_i, σ_i y constantes, (2) d_i y σ_i **fijados en el promedio** y solo se ajustan δ, β. Consecuencia: la incertidumbre de d_i y σ_i **no se propaga** a δ, β. Además hay una tensión de redacción: la intro (pág. 42) dice que espesor y rugosidad medidos se incorporan "como parámetros de ajuste conocidos", pero 5.5.1 los trata como parámetros ajustados en la primera etapa.

### 2.5 Constantes ópticas δ, β (Tabla 5.2, Figs. 5.12–5.15)

Tres mecanismos, sin reconciliar:

1. **±0.5 % de la curva** (pág. 54): se ajustan la curva "alta" y "baja" y la excursión es la barra. Se aplica a cada ajuste individual. Cita [53] (Palik, Handbook).
2. **SD entre 3 muestras** (pág. 55): "mean value … with the estimated uncertainty given by their standard deviation". Es la barra de la Tabla 5.2 y de las Figs. 5.12–5.15. Con N = 3 la propia SD tiene ~50 % de incertidumbre relativa, y los valores están redondeados a **un dígito significativo** en el paréntesis (cuantización: "(1)" puede significar de 0.5 a 1.5 unidades).
3. **A 454.2 eV** (pág. 61): ajuste con todo el rango angular y ajuste partido (5–11.25° y 11.25–20°); "an average was reported along with the standard deviation".

Consistencia entre muestras: "difference is 2 % … maximum 6 %" (pág. 55), pero a 454.2 eV β(Eb3) es ~45 % más bajo (OE2016 dice 50 %: discrepancia entre las dos publicaciones).

**Cálculo propio sobre la Tabla 5.2** (error relativo = incertidumbre del paréntesis / valor):

| E (eV) | δ rel. | β rel. |
|---|---|---|
| 25.5 | 13 % | 6 % |
| 34 | 14 % | 7 % |
| 41.75 | 33 % | 13 % |
| 55.1 | 7 % | 11 % |
| 82.5 | 4 % | 5 % |
| 248 | 5 % | 18 % |
| 310 | 3 % | 14 % |
| 379.3 | 10 % | 25 % |
| 454.2 | no definida (0.0000(1)) | 43 % |
| 464.64 | 7 % | 11 % |
| 512.25 | 7 % | 11 % |
| 557.7 | 7 % | 9 % |
| 612 | 13 % | 11 % |

Solo 12 de 26 valores calculables son ≤ 10 %. La afirmación "uncertainty of 10 %" (Conclusiones, pág. 111; también pág. 63 "estimated uncertainty of 10 %" al comparar modelos con y sin interlayers) es entonces un orden de magnitud global, no una cota por energía. Dónde se origina el 10 % tampoco se explica.

Otro punto: el texto da δ(TiO2, 454.2 eV) = 1.175×10⁻³⁸ (pág. 61), un valor sin sentido físico (el ajuste se pegó al límite inferior del parámetro) mientras la Tabla 5.2 lo reporta como 0.0000(1). Es una señal de **no identificabilidad**, no de una medida.

### 2.6 Interlayers (5.5.2)

- int1: (δ, β) = (7.6×10⁻³, 9.6×10⁻⁷); "great uncertainty … (E-05)" para β: la incertidumbre (~1e-5) es **mayor que el valor** (~1e-6), o sea β_int1 es compatible con 0. No se da error de δ_int1.
- int2: (δ, β) = (1.2×10⁻³, 1.8×10⁻³), sin errores.
- Espesores 0.4 y 1 nm fijados a mano, sin error. Espesor y constantes de una capa de ~1 nm están fuertemente correlacionados, no se discute.
- Interpretación química (mezcla Ti–O–Si, TiSi_xO_y) apoyada en la literatura, no en una incertidumbre cuantitativa.

### 2.7 Algoritmo de ajuste y bondad de ajuste

- Genético + mínimos cuadrados (IMD). FOM = media ponderada de |ln R_calc − ln R_meas|² (Ec. 5.6) con "statistical weighting factor w(i)" **sin definir** (no se dice si w = 1/σ², ni σ de qué).
- **No se reportan valores de FOM**, ni χ² reducido, ni residuos, ni número de generaciones, tamaño de población, repeticiones, ni matriz de covarianza.
- La elección entre modelos de 1, 2 y 3 capas (Figs. 5.7–5.8) y entre con/sin interlayers (Fig. 5.18) es **visual** (inset de 8–14°).

### 2.8 XPS (cap. 5.2.2)

- Energías de enlace referenciadas al C 1s = 284.5 eV (pág. 44), pero luego el componente principal de C 1s aparece en 285.5 eV (pág. 46). Hay que revisarlo: una diferencia de 1 eV en la calibración de la escala afecta las posiciones de Ti 2p (459.4/465.1 eV) usadas para asignar TiO2.
- Ti 2p3/2–2p1/2: separación 5.7 eV; "no suboxides"; Ti:O = 1:2: sin incertidumbre (la estequiometría por XPS depende de factores de sensibilidad; en la práctica suele tener errores de varios %: dato general, no de la tesis).
- Profundidad de análisis ~6 nm: describe solo la superficie, aunque se extrapola a "composición de la película".

### 2.9 Reflectómetro LPP (cap. 6)

| Variable | Valor | Origen | Derivación |
|---|---|---|---|
| Calibración en longitud de onda | ± 0.015 nm | residuos del ajuste lineal píxel–λ con líneas de RBSN (NIST) (Fig. 6.12) | ◐ no se aclara si es máximo o SD, N de líneas: 6 puntos (Apéndice B) |
| Resolución espectral | FWHM teórica 0.056/0.053/0.052 vs. experimental 0.047/0.042/0.041 nm (Tabla 6.1) | ec. 6.15 vs. líneas del RBSN | ◐ la experimental es 16–21 % menor que la teórica; no se discute |
| Tamaño de fuente | ≈ 45 µm | M² = 3.5 (estudio interno de UCD), ec. 6.11 | ✘ sin error |
| Rendija | 20 ± 2 µm | nominal | ◐ |
| Resolución espacial | ~1 mm (paralelo), ~20 µm (perpendicular) | FWHM de la franja más fina distinguible; escala del CCD "set only approximately" por geometría | ◐ cualitativa |
| Espesor de debris (Ti) | 15 nm y 4 nm (AFM) | AFM sobre Si | ✘ sin error; "nearly impossible" para el caso con imanes |
| Espesores de bicapas | "uncertainty ~ 1 nm" (pág. 100) | nominales de depósito | ◐ reconocida, no medida |
| Reflectancia R(λ) | sin incertidumbre | ratio S_REF/S_ST | ✘ ruido "estructurado" del CCD reconocido (pág. 82–83), no cuantificado |
| Ángulo de incidencia | 2° nominal | posición del portamuestras | ✘ sin error |
| Comparación con simulación IMD | cualitativa; curvas IMD "aligned with our measurements at the Ti absorption edge" | — | ◐ alinear en el borde elimina el error de escala/posición, no es una validación independiente |
| Uniformidad espacial | "very consistent" (4–5 posiciones) | rasters de 1 mm | ◐ sin estadística |
| Reproducibilidad entre sincrotrón y reflectómetro | M1 medida con un año de diferencia | comparación visual | ◐ |

Bien hecho: el diseño de **referencia simultánea** (ST + REF en el mismo disparo) cancela fluctuaciones de fuente/ópticas (6.9.3). Es un control de incertidumbre por diseño, aunque ST y REF se leen en regiones distintas del CCD con ruido estructurado.

### 2.10 Depósito (cap. 3)

Presión base/trabajo "approximately", velocidad 0.3–0.5 Å/s, corriente, temperatura: sin incertidumbres, pero tampoco entran en el análisis óptico (solo en la reproducibilidad). El tiempo de respuesta del obturador se menciona como fuente de error de espesor (pág. 26) sin cuantificar.

## 3. Lectura crítica de las Conclusiones (pág. 111)

| Afirmación | Respaldo en el texto |
|---|---|
| "successful fittings at all energies" | Visual; no hay FOM ni residuos reportados |
| "optical constants with an uncertainty of 10 %" | Parcial: 12/26 valores ≤ 10 %; origen del 10 % no explicado |
| "introduced systematic errors" por el modelo aproximado | Reconocido, **no cuantificado** |
| "first experimental values of δ and β of amorphous TiO2 over this energy range" | Fuera de alcance de este análisis (revisión de literatura, Fase 1) |
| "reasonably accurate reflectance measurement" (reflectómetro) | No hay exactitud medida; el cap. 6.9.5 dice que la comparación es solo cualitativa y 6.7 que el sistema es "crude and prototype-like" |
| "well-characterised set of photon energies" | Las incertidumbres entre energías no son homogéneas (2.5–43 %) |

## 4. Qué significa para este proyecto

1. **Entrada para los modelos inversos:** hay que decidir un modelo de ruido explícito y justificado, p. ej. σ_rel(R)² = a² + (b/R)², con a ≈ 0.5 % (declarado) y b por estimar de la dispersión de las curvas digitizadas; etiquetado `digitized`, separado del 0.5 % (`measured`, declarado por la autora).
2. **Parámetros "fijos" del modelo** (SiO2 2 nm, C 0.6 nm, σ, d_int): en la Fase 4 conviene tratarlos como **nuisance parameters con prior** en vez de constantes. Es una diferencia metodológica clara frente a la tesis y un ángulo publicable.
3. **Incertidumbre de δ, β:** reportar región conjunta (δ, β, espesores, σ) y no barras marginales; evaluar identificabilidad a 454.2 eV (δ_TiO2 no identificable).
4. **Comparación honesta con la tesis (Fase 5):** comparar contra la Tabla 5.2 con la incertidumbre de la tesis tal como está (SD de 3 muestras), y decir explícitamente que esa barra no es un intervalo de confianza del ajuste.
5. **Propagar el error de digitalización** (Fase 5) y no confundirlo con el 0.5 %.

## 5. Preguntas abiertas para la autora (verificar en notas/archivos si existen)

1. ¿De dónde sale el 0.5 % de R? ¿Variabilidad del haz directo (30 s), valor del beamline, otra fuente?
2. ¿Qué definió `w(i)` en la FOM de IMD? (¿1, 1/R, 1/σ²?)
3. ¿El ±0.1 de la elipsometría es el intervalo de confianza del ajuste VASE, o la sensibilidad nominal?
4. ¿El 10 % del abstract/conclusiones es un resumen visual de la Fig. 5.12–5.15, o salió de un cálculo?
5. En XPS, ¿la referencia fue C 1s = 284.5 eV o 285.5 eV? (aparecen ambos valores)
6. ¿Cómo se obtuvieron las barras de la rugosidad AFM?
