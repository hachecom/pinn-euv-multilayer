# Investigación: error de reflectancia en BEAR (Elettra) fuera de los PDFs de la tesis

> Documento interno (español). Fecha: 2026-11-29. Método: búsqueda web + lectura del texto completo de 3 papers (PDF extraído localmente con PyMuPDF) + página oficial de Elettra. Todo lo citado se leyó en la fuente salvo lo marcado "no verificado".

## 1. Respuesta corta

- **No encontré un presupuesto de incertidumbre publicado para BEAR.** La descripción oficial de la línea no da incertidumbre de reflectancia, reproducibilidad, ni exactitud angular.
- **Sí hay dos grupos independientes que declaran "≈ 1 %" de exactitud en reflectividad absoluta medida en BEAR** (ver §3). Es el doble de tu 0.5 %. Ninguno explica cómo se obtuvo.
- **El procedimiento de normalización que describís en la sección 5.3 (Ec. 5.2) es el mismo que usan otros usuarios de BEAR**, incluida la forma de restar el fondo oscuro y normalizar con la malla de oro. Eso respalda que tu cadena de medición es la estándar de la línea, pero no prueba el valor 0.5 %.
- Se pudo cerrar un hueco que yo había marcado como "no encontrado": **resolución angular del goniómetro 0.01°** y **alineación de muestra ~0.1°** (ver §3).

## 2. Qué dice la sección 5.3 de la tesis (pág. 46–48) frente a lo externo

Tu sección 5.3 sí documenta la base de la medición: ratio I_R/I_D con fondo oscuro B para cada señal y la señal de referencia de la malla de oro (Ec. 5.2), fotodiodo AXUV-100, I_D e I_SD medidos 30 s, geometría θ–2θ, polarización s, filtros para armónicos. Y declara "estimated to be of the order of 0.5 %". Lo que sigue sin figurar es **cómo se llegó a esa cifra**; la sección da el procedimiento, no la derivación del número.

## 3. Fuentes verificadas

| Fuente | Qué dice sobre exactitud/calibración (leído en el texto) |
|---|---|
| [Le Guen et al., *Introduction of Zr in nanometric periodic Mg/Co multilayers*, Appl. Phys. A 102, 69 (2011), arXiv:1111.4546](https://arxiv.org/abs/1111.4546) (§2.3) | Medido en BEAR con luz s. Energía "carefully calibrated" con el pico Pt 4f7/2 y el borde Si L. Resolución angular del goniómetro 1/100°. Intensidades con fotodiodo; incidente normalizado con la corriente de la malla de Au. "Overall accuracy on the absolute reflectivity values … about 1 %". |
| [Maury et al., *Analysis of periodic Mo/Si multilayers: influence of the Mo thickness*, Surf. Sci. 603, 407 (arXiv:1212.1258; DOI 10.1016/j.susc.2008.12.002)](https://arxiv.org/abs/1212.1258) (§2.4) | Medido en BEAR en modo θ–2θ. "Overall accuracy on the absolute reflectivity of ≈ 1 %". Resolución angular 0.01°. Diodo IRD SXUV100, corrientes incidente y reflejada en dos corridas, malla de Au para normalizar. *Nota:* el texto dice "0.133 nm", fuera del rango de BEAR; probablemente un error tipográfico (¿13.3 nm?). Año por confirmar (arXiv 2012, DOI de 2008). |
| [Spiga et al., *Testing multilayer-coated polarizing mirrors for the LAMP soft X-ray telescope*, arXiv:1609.09683](https://arxiv.org/abs/1609.09683) (§4–5) | Ecuación de reflectividad con la misma estructura que tu Ec. 5.2: señal reflejada y directa, cada una con su fondo oscuro y su señal del monitor. Muestra alineada a 0.1° con fotodetectores. Fotodiodo a 160 mm, ventana 8×8 mm (aceptancia 2.8°). Resolución E/ΔE = 1500 (apertura 70 µm, 250 eV). Filtro Ag de 0.6 µm elimina armónicos. No da una incertidumbre de reflectividad en el texto leído. |
| [Descripción oficial de BEAR (Elettra)](https://www.elettra.eu/lightsources/elettra/elettra-beamlines/bear/beamline-description/all.html) | El monitor de la malla de Au se calibra contra un AXUV-100 (sin incertidumbre dada). Flujo medido con diodo AXUV IRD-100 calibrado. Armónicos: carrusel de filtros (In, Sn, Mg, Al, Si, B, parileno, Ag, Ti, Cr, Cu por rangos de energía). Sin cifras de exactitud de reflectividad, estabilidad ni precisión angular. |

### Polarización: contraste con tu tesis
La página oficial lista grados de polarización lineal (columna DLP, **por verificar la etiqueta contra el original**): 0.95 a 100 eV, 0.96 a 285 eV, 0.97 a 650 eV. Tu tesis informa 95 %, 97 % y 97 % a esas energías: coincide en 100 y 650 eV y difiere en 1 punto a 285 eV. Esto refuerza que esas cifras vienen de la caracterización del beamline, pero no cambia nada material.

## 4. Pistas no verificadas (no las uso como evidencia)

- [Nannarone et al., *The BEAR beamline at Elettra*, AIP Conf. Proc. 705 (2004), DOI 10.1063/1.1757831](https://doi.org/10.1063/1.1757831) según resultados de búsqueda; **no leído**. Los registros que vi discrepan en título y páginas; confirmar en AIP.
- Un artículo de Applied Optics (2006) con Giglia sobre elipticidad y contenido de armónicos del haz de Elettra con una multicapa Mo/Si: lo reportó el buscador, **no localizado ni leído**.
- La línea estuvo abierta a usuarios hasta julio de 2025 y se espera su reapertura en 2028 tras Elettra 2.0, según resultados de búsqueda (no verificado en la página oficial). Contactar al personal de BEAR para el presupuesto de incertidumbre quizá requiera canales alternativos (p. ej., A. Giglia, coautor de tus trabajos).

## 5. Qué implica para el proyecto

1. **Valor del piso relativo de R:** tu 0.5 % (declarado en la tesis) frente a ≈ 1 % (declarado por otros usuarios). Ambos sin derivación pública. Propuesta: tomar 0.5 % como caso base y reportar sensibilidad con 1 % y 2 %.
2. **Lo que esa cifra no cubre sigue igual:** el 1 % de la literatura es "overall accuracy" de la reflectividad absoluta en picos de multicapas (R alto). No dice nada del ruido a R ~ 1e-4, que es donde están tus datos de interés (Fig. 5.18). Ese ruido hay que modelarlo aparte (ver `docs/uncertainty_analysis.md` §4).
3. **Exactitud angular:** ahora hay un dato citable (goniómetro 0.01° de resolución; alineación ~0.1°) para incluir el offset angular como parámetro nuisance con prior. Ojo: 0.1° de alineación es grande frente a las franjas de las Figs. 5.10 y 5.18 (separaciones del orden de 1–2°). Hay que mirar cuánto afecta.
4. **Resolución en energía:** E/ΔE = 1500 (LAMP, apertura 70 µm) vs. ≈ 3000 que cita tu tesis; depende de la apertura y de la energía. Verificar qué apertura usaste.

## 6. Pregunta para vos

¿Recordás de quién vino la cifra de BEAR (¿Giglia?, ¿una diapositiva, un manual, un correo?) y si decía relativo o absoluto? Con eso decidimos si citamos "comunicación personal" o dejamos "declarado en la tesis".
