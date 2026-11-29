# Fase 0 — Inventario de `data/raw` y resumen de la tesis

> Documento interno (español). Origen de los datos: todo lo de abajo es `measured` (tabla de la tesis/papers) o está marcado como `digitizable` (hay que extraerlo de figuras → sería `digitized`). Nada aquí es `synthetic`.
> Numeración de páginas: "pág. PDF" = página del archivo (impresa + 16 en la tesis).

## 1. Archivos

| Archivo | Qué es | Págs. PDF |
|---|---|---|
| `Final_Thesis_Antonela_Comisso.pdf` (21.8 MB) | Tesis PhD, UNIPD/UCD, mayo 2017 (cotutela, EXTATIC) | 151 |
| `1.OE.55.9.095102.pdf` | Comisso et al., *Opt. Eng.* 55(9), 095102 (2016): constantes ópticas de TiO2, 25.5–612 eV | 9 |
| `CharacterizationofTiO2...SPIE...pdf` | Comisso et al., *Proc. SPIE* 9510, 95100Z (2015): versión preliminar, 25.5–454.2 eV | 9 |

Texto extraído con `pdftotext -layout` a `data/interim/text/` (derivado; no se publica). Las letras griegas (δ, β, σ, λ, θ) se pierden en la extracción: hay que verificar contra el PDF.

## 2. Muestras

**Serie TiO2/Si (Cap. 3.4.2, 5)** — e-beam, Si(100), T_sustrato 150 °C, 0.3–0.5 Å/s, TiO2 amorfo (XRD sin picos), Ti:O = 1:2 (XPS).

| ID tesis | ID SPIE | Espesor SE (nm) | Espesor perfilómetro (nm) | RMS AFM (nm) | Ra (nm) |
|---|---|---|---|---|---|
| Eb1 | E6B | 22.7 ± 0.1 | 21.7 ± 2.2 | 0.37 ± 0.01 | 0.29 ± 0.01 |
| Eb2 | E5A | 48.5 ± 0.1 | 48.0 ± 3.7 | 0.59 ± 0.05 | 0.43 ± 0.02 |
| Eb3 | E7B | 102.9 ± 0.1 | 102.0 ± 0.8 | 0.69 ± 0.02 | 0.54 ± 0.02 |

✔ Tabla 5.1 (pág. PDF 59) verificada contra la imagen: la tabla de arriba es correcta. La correspondencia Eb1/Eb2/Eb3 ↔ E6B/E5A/E7B quedó confirmada en las imágenes por espesor (22.7/48.5/102.9 nm), rugosidad y orden de los paneles AFM (SPIE Tabla 2, pág. 3, y Fig. 1).

**Bicapas (Cap. 3.4.3, 6.9.5)** — Ti/Cr/Si y TiO2/Sc/Si, e-beam, T_dep ≈ 40–50 °C. Espesores "aproximados, incertidumbre ~1 nm, no caracterizados rigurosamente".

| ID | Capa superior | Capa inferior |
|---|---|---|
| M1 | Ti 5 nm | Cr 5 nm |
| M2 | Ti 5 nm | Cr 2 nm |
| M3 | Ti 3 nm | Cr 5 nm |
| M4 | Ti 3 nm | Cr 2 nm |
| M5 | TiO2 5 nm | Sc 5 nm |
| M6 | TiO2 38 nm | Sc 55 nm |

⚠ La Tabla 3.1/3.2 también sale desordenada; los valores de M1–M6 están confirmados por el texto de 6.9.5 (M1, M2, M3, M4, M5, M6).

## 3. Mediciones

1. **Reflectancia vs. ángulo, sincrotrón (ELETTRA, línea BEAR)** — pol. s, geometría θ–2θ, fotodiodo AXUV-100, ángulo rasante 2°–85° (SPIE dice 5°–85°), paso mín. 0.125°; 13 energías entre 25.5 y 612 eV (Tabla 5.2); error de reflectancia estimado 0.5 %; **un solo scan** por energía (~30 min c/u). Las 3 muestras de TiO2.
2. **Reflectancia vs. longitud de onda, reflectómetro de mesa LPP (UCD)** — λ ≈ 1–20 nm, ángulo fijo 2° (M1 también 2°→1.35°), baja resolución espectral, ruidoso ("prototype-like"). Bicapas M1–M6. Comparación solo **cualitativa** con IMD.
3. Caracterización complementaria: elipsometría espectral (espesor), perfilómetro, AFM (rugosidad), XPS (composición, capa de contaminación de C), XRD (amorfo).

## 4. Modelos de ajuste usados en la tesis

- Forward model: Fresnel + recursión de Parratt (ec. 5.5) + factor de rugosidad **Névot–Croce** (ec. 5.4); software **IMD v5.0** (Windt).
- Optimización: **algoritmo genético** + mínimos cuadrados (en SPIE: alternando gradiente-Marquardt y genético). FOM = media ponderada de |ln R_calc − ln R_meas|² (ec. 5.6) — nótese: error en log.
- Modelo óptico final: **C / TiO2 / SiO2 / Si** (3 capas): SiO2 ≈ 2 nm, contaminación C ≈ 0.6 nm, rugosidad del sustrato 0.25 nm; d_i y σ_i fijados tras un primer ajuste → libres solo δ, β de TiO2 (y C) por energía.
- Modelos probados en la tesis: 1 capa → 2 capas → 3 capas (Figs. 5.7, 5.8). SPIE usó solo 1 capa (vacío/TiO2/Si) → **las constantes de SPIE y de la tesis no son comparables directamente**.
- A 454.2 eV (borde Ti L3): modelo con **interlayers** C/int1/TiO2/int2/SiO2/Si, int1 = 0.4 nm, int2 = 1 nm (Fig. 5.17–5.18), constantes de las interlayers libres.
- Incertidumbre: se desplaza la curva ±0.5 % y se re-ajusta; la excursión es la barra de error. Incertidumbre final declarada: ~10 %.
- Constantes tabuladas de comparación: Henke/CXRO (densidad 3.7 g/cm³).
- Bicapas: simulaciones IMD con 1 nm C + capas oxidadas, convolucionadas con la resolución del instrumento; sin ajuste.

## 5. Figuras y tablas con datos útiles

### Tablas (extraíbles con texto → `measured`)
| Dato | Dónde | Utilidad |
|---|---|---|
| δ, β (y CXRO) de TiO2 a 13 energías, **promedio de 3 muestras** | Tesis Tabla 5.2 (pág. PDF 75); OE Tabla 2 | Referencia para validar resultados; **no** son datos de entrada |
| n, k **por muestra** a 8 energías (modelo de 1 capa) | SPIE Tabla 3 (pág. 8) | Salida de ajuste, modelo simplificado; salió muy desordenada en la extracción |
| Espesor, rugosidad por muestra | Tesis Tabla 5.1; SPIE Tabla 2; OE Tabla 1 | Parámetros fijos del modelo (con su error) |
| Parámetros de depósito | Tesis 3.4; SPIE Tabla 1 | Contexto |

⚠ Verificado en la imagen (SPIE pág. 8): las filas de E5A y E7B tienen **n y k idénticos** (solo difieren algunas incertidumbres). Es del paper, no de la extracción; probable copia. No usarlas como datos independientes.

### Figuras con **curvas R(θ)** — lo único parecido a datos crudos (`digitizable`)
| Figura | Pág. PDF | Contenido | Prioridad |
|---|---|---|---|
| 5.10 | 70 | Eb2: R(θ) a 248, 310, 397.3 eV + mejor ajuste | Alta |
| 5.11 | 71 | Eb3: R(θ) a 34, 41.75, 55.1, 82.5 eV + ajuste | Alta |
| 5.7, 5.8 | 68 | Eb2 a 310 y 612 eV con ajustes de 1, 2 y 3 capas | Alta (compara modelos) |
| 5.18 | 78 | 454.2 eV, Eb1–Eb3, con/sin interlayers | Alta (caso de interdifusión) |
| SPIE Fig. 6 | SPIE pág. 7 | E5A a 397.3 y 41.75 eV | Media (redundante) |
| 5.16 | 74 | Curvas calculadas (de ref. [66]), no medidas | No usar como dato |

Observación importante: **no hay curvas R(θ) para todas las muestras en todas las energías**; solo ~10 curvas en la tesis. Escala de reflectancia probablemente logarítmica (la FOM es en ln R), lo cual afecta el error de digitalización.

### Figuras con espectros R(λ) del reflectómetro (cap. 6)
Figs. 6.27–6.37 (págs. PDF 117–126): M1–M6 a 2°; Fig. 6.28/6.29 (M1 vs. ángulo); 6.31 y 6.36 (rasters espaciales). Ruidosos, baja resolución, sin análisis cuantitativo en la tesis → **poco útiles como datos de ajuste**, sí como discusión de limitaciones.

### Otras figuras
5.12–5.15 (págs. 72–73): δ y β vs. energía vs. CXRO (salidas, no entradas). 5.1–5.3 (AFM, XPS): contexto.

## 6. Valoración honesta para el proyecto

- **Datos medidos reales:** muy pocos. ~10 curvas R(θ) digitizables de 3 muestras de TiO2 + tablas de salida. Esto alcanza para una **validación/demostración**, no para una base de datos de entrenamiento.
- **Entrenamiento:** necesariamente sobre datos `synthetic`; los datos de la tesis servirán para el test final (Fase 5), con incertidumbre de digitalización propagada.
- **Hueco interesante:** el problema de interlayers/interdifusión a 454.2 eV (modelo con espesores 0.4/1 nm *fijados a mano*, constantes libres). Un perfil n(z) continuo es un buen candidato para la PINN genuina de la Fase 4 — pero requiere evaluar identificabilidad (una sola energía cerca del borde con 3 muestras).
- **Limitación:** un único scan por energía, error 0.5 % asumido (no medido por repetición).
- **Copyright/permiso:** los papers (OE de SPIE/Optica, SPIE) tienen derechos de editorial; la tesis requiere permiso de coautores/institución antes de publicar datos derivados. Recordatorio activo.
