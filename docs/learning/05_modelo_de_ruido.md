# 5. Modelo de ruido

> Interno (español). Basado en tu Ec. 5.2, el 0.5 % de la tesis y `docs/uncertainty_analysis.md`.

## 5.1 De dónde sale el error de $R$

$$R=\frac{(I_R-B_R)/(I_{SR}-B_{SR})}{(I_D-B_D)/(I_{SD}-B_{SD})}.$$

Hay dos tipos de error con comportamiento muy distinto:

- **Global y relativo:** el haz directo ($I_D$, $I_{SD}$) se mide una sola vez por energía y se usa para toda la curva angular. Un error ahí multiplica toda la curva por el mismo factor. Es un error de **escala**, correlacionado entre ángulos.
- **Punto a punto:** el ruido en $I_R$ y en el fondo $B_R$ cambia en cada ángulo. Cuando $R$ es pequeño, $I_R-B_R$ es una resta de números casi iguales y su error **relativo** crece.

## 5.2 Modelo propuesto

$$\sigma_R^2=(\varepsilon R)^2+\sigma_0^2\ \Longrightarrow\ \sigma_{\ln R}^2=\varepsilon^2+\left(\frac{\sigma_0}{R}\right)^2 .$$

- $\varepsilon$: término relativo. Tu 0.5 % (declarado en la tesis, que además recordás como informado por BEAR). La literatura de BEAR menciona ≈ 1 % de exactitud en reflectividad absoluta (`docs/bear_uncertainty_research.md`).
- $\sigma_0$: piso aditivo (fondo oscuro, ruido del fotodiodo). **No lo conocemos**; se estimará de la dispersión de los puntos digitizados (Fase 5), etiquetado `digitized`.
- Cruce: ambos términos pesan igual cuando $R^\ast=\sigma_0/\varepsilon$. Ejemplo **hipotético** (no es un dato): con $\varepsilon=0.005$ y $\sigma_0=10^{-6}$, $R^\ast=2\times10^{-4}$; por debajo, el piso domina.

## 5.3 Qué parámetros afecta cada término

- Error de **escala global**: afecta lo que depende de la **amplitud** de la curva (β, rugosidad) y casi no mueve las posiciones de las franjas (espesor, ver concepto 2.4). En el ajuste, la escala es casi degenerada con otras amplitudes.
- **Piso aditivo**: invalida los puntos de $R$ muy baja; sin él en el modelo, el ajuste intenta explicar ruido con física.

## 5.4 Tres tipos de error que hay que mantener separados

| Tipo | Ejemplo | Cómo se trata |
|---|---|---|
| Ruido de medición | Fluctuación de $I_R$ | Modelo $\sigma_R(R)$ |
| Error sistemático de la medición | Escala global, offset angular (~0.1° de alineación en BEAR) | Parámetros *nuisance* con prior |
| Error de **modelo** | Capas fijas supuestas (SiO2 2 nm, C 0.6 nm), Névot–Croce, constantes del Si | Se reporta aparte y se prueba qué pasa al variarlos |

Tu tesis cuantificó solo el primero (y parcialmente). El proyecto puede aportar a los otros dos.

## 5.5 Cómo se incorpora al ajuste

Con $w_i=1/\sigma_{\ln R,i}^2$ en la FOM, los puntos ruidosos pesan menos de forma automática. Para la incertidumbre de los parámetros, un buen punto de partida es la matriz de información de Fisher (concepto 6) y, más adelante, métodos bayesianos (MCMC) o ensamblados de redes.

## Preguntas de predicción

1. Con $\varepsilon=0.5\,\%$ y un error de escala de $+0.5\,\%$ que afecta a toda la curva, ¿cuánto se desplaza $\ln R$ y cómo cambia la posición de las franjas?
2. Si ignorás el piso aditivo $\sigma_0$ al ajustar una curva que llega a $R\sim10^{-4}$, ¿qué esperás que pase con el $\beta$ ajustado?

<details><summary>Respuestas</summary>

1. $\ln R$ se desplaza $\approx0.005$ en todos los puntos por igual; la **posición** de las franjas no cambia (la escala no altera dónde están los máximos). Solo cambia el nivel de la curva.
2. El ajuste intenta reproducir puntos ruidosos de bajo $R$ y puede compensar con un $\beta$ o una rugosidad sesgados, con una incertidumbre **subestimada**. No es un resultado: es la hipótesis que vamos a probar con datos sintéticos en la Fase 4.
</details>
