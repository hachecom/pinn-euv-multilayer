# 6. Identificabilidad

> Interno (español). Explica por qué a 454.2 eV tu ajuste necesitó interlayers y por qué $\delta_{\text{TiO}_2}$ salió ≈ 0.

## 6.1 La pregunta

¿Los datos **determinan** de forma única los parámetros? Hay dos fallas:

- **No identificable estructuralmente:** dos conjuntos distintos de parámetros dan **exactamente** la misma curva.
- **No identificable en la práctica:** dan curvas indistinguibles dentro del ruido.

## 6.2 Cómo se mide: Jacobiano y matriz de Fisher

Sea $J_{ik}=\partial\ln R_i/\partial\theta_k$ la sensibilidad del punto $i$ al parámetro $k$ y $\Sigma$ la covarianza del ruido. La **matriz de información de Fisher** es

$$F=J^{\top}\Sigma^{-1}J,\qquad \text{Cov}(\hat{\boldsymbol\theta})\gtrsim F^{-1}\ \text{(cota de Cramér–Rao)} .$$

- Un autovalor de $F$ **cercano a cero** indica una dirección en el espacio de parámetros que los datos no restringen (valle plano).
- El **número de condición** $\lambda_{\max}/\lambda_{\min}$ resume cuán mal condicionado está el problema.
- Correlaciones fuertes en $F^{-1}$ (por ejemplo entre espesor y constantes de una capa fina) indican que **las barras marginales** (±) no describen la incertidumbre: hay que reportar la **región conjunta**.

## 6.3 Casos concretos de tu tesis

### a) Capa fina de ~1 nm: espesor y constantes
Si $k_zd\ll1$, la capa actúa casi como un salto de fase proporcional a $\Delta n\cdot d$. Solo el **producto** queda determinado y no cada factor por separado. (Con 1 nm y $k_z\approx0.4$ nm⁻¹ a 10°, $k_zd\approx0.4$: la aproximación es gruesa, mejora a ángulos bajos; la correlación fuerte queda igual aunque no sea exacta.) Por eso fijaste 0.4 y 1 nm a mano y dejaste libres las constantes de int1 e int2: elegiste una dirección para romper la degeneración. Esa elección, y su incertidumbre, no se propagó.

### b) $\delta_{\text{TiO}_2}\approx0$ a 454.2 eV
Con $n\approx1+i\beta$, el TiO2 casi no tiene contraste de fase con el vacío (concepto 1.5). El valor $1.175\times10^{-38}$ que aparece en el texto indica que el ajuste llegó a un límite del parámetro: **cualquier valor pequeño de $\delta$ da la misma curva**. No es una medida de $\delta$, es una señal de no identificabilidad.

### c) Escala global vs. amplitud
Un error multiplicativo común es casi degenerado con parámetros que cambian la amplitud (β, σ). Los espesores, que fijan las **posiciones** de las franjas, quedan mejor determinados (concepto 5.3).

### d) Pérdida de fase
$R=|r|^2$ no contiene la fase de $r$. Muchas estructuras distintas pueden dar curvas parecidas (el clásico "problema de fase" de la reflectometría). Medir en **varias energías** o con **varios espesores de muestra** reduce la ambigüedad: es lo que hiciste con Eb1–Eb3.

## 6.4 Qué vamos a hacer en el repo

1. Calcular $F$ y sus autovalores para cada configuración (Fase 4) y reportarlos.
2. Hacer **perfiles de verosimilitud** (fijar un parámetro, reoptimizar los demás) para ver valles planos.
3. Tratar capas "fijas" (SiO2, C) como parámetros *nuisance* con prior y propagarlas.
4. Con datos sintéticos, comprobar **si el método recupera los parámetros verdaderos** antes de tocar datos reales.

## Preguntas de predicción

1. En la Fig. 5.18, ¿esperás que las tres muestras (Eb1, Eb2, Eb3) restrinjan igual de bien el espesor de int2? ¿Por qué?
2. Si el espesor de int1 y sus constantes están correlacionados al 99 %, ¿qué significa reportar "δ_int1 = 7.6×10⁻³ ± X" de forma marginal?

<details><summary>Respuestas</summary>

1. No necesariamente. int2 es una interfaz **enterrada** a profundidad ≈ espesor del TiO2; el contraste que genera depende de la interferencia con las demás reflexiones, que cambia con el espesor (período de franjas distinto). El mejor candidato es el espesor intermedio, pero **es una hipótesis**: se verifica calculando $F$ con el forward model en la Fase 4.
2. Que ese ± subestima la incertidumbre real: el valor de $\delta_{\text{int1}}$ puede compensarse con el espesor y seguir ajustando bien. La información correcta es la **elipse de confianza conjunta**, no el ± de un solo parámetro.
</details>
