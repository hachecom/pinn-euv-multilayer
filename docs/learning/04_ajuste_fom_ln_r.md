# 4. Ajuste de curvas y figura de mérito en $\ln R$

> Interno (español). Tu tesis, Ec. 5.6 y la descripción del algoritmo genético de IMD (SPIE, §4.1).

## 4.1 El problema inverso

Tenés curvas medidas $R_i^{\text{meas}}$ en ángulos $\alpha_i$ y un forward model $R^{\text{calc}}(\alpha;\boldsymbol\theta)$ con parámetros $\boldsymbol\theta=(\delta,\beta,d,\sigma,\dots)$. Buscás $\boldsymbol\theta$ que haga coincidir ambos. Es un problema **inverso**: del dato al parámetro.

## 4.2 La figura de mérito de tu tesis

$$\text{FOM}=\frac{\sum_i w_i\,\big|\ln R_i^{\text{calc}}-\ln R_i^{\text{meas}}\big|^2}{\sum_i w_i}\quad\text{(Ec. 5.6)}.$$

### Por qué $\ln R$

$R$ varía en 3–4 décadas (1 → $10^{-4}$). Con residuos lineales, $\sum(R^{\text{calc}}-R^{\text{meas}})^2$ lo dominan los puntos de $R$ grande; las franjas a ángulos altos, que informan espesor y rugosidad, casi no pesan. En log:

$$\ln R^{\text{calc}}-\ln R^{\text{meas}}\approx\frac{R^{\text{calc}}-R^{\text{meas}}}{R^{\text{meas}}}$$

es un error **relativo**: cada década pesa igual. Eso es consistente con un ruido relativo constante $\sigma_R=\varepsilon R$, para el que $\sigma_{\ln R}\approx\varepsilon$.

### Relación con la máxima verosimilitud

Si $\ln R_i^{\text{meas}}=\ln R^{\text{calc}}(\boldsymbol\theta)+\eta_i$ con $\eta_i\sim\mathcal N(0,\sigma_i^2)$, el negativo del log-verosimilitud es

$$\tfrac12\sum_i\left(\frac{\ln R_i^{\text{calc}}-\ln R_i^{\text{meas}}}{\sigma_i}\right)^2+\text{cte}.$$

Es tu FOM con $w_i=1/\sigma_i^2$. **Tu tesis no define $w_i$** ("statistical weighting factor"), así que no sabemos si usaste $w_i=1$ (todos iguales) o algo distinto. Es una de las preguntas abiertas.

### Su punto débil

Si el ruido real es aditivo a $R$ bajo (piso del detector), los puntos de $R\sim10^{-4}$ tienen mucho error relativo y $\ln R$ los **sobrepesa**. Se ve en la Fig. 5.10: el ajuste a 397.3 eV se desvía justo ahí. Solución: pesos $w_i=1/\sigma_{\ln R,i}^2$ con el modelo de ruido del concepto 5.

## 4.3 Por qué algoritmo genético

El paisaje de la FOM respecto del espesor $d$ tiene **muchos mínimos locales**: la fase $2k_zd$ es periódica, y desplazar $d$ en $\lambda/(2k_z)$ reproduce franjas parecidas. Un método de gradiente que arranca lejos se queda en un mínimo equivocado. El genético (población de soluciones, selección, mutación) es menos sensible al punto de partida (así lo dice tu texto de SPIE).

## 4.4 Lo que vamos a hacer distinto

| Enfoque | Cómo busca | Costo | Riesgo |
|---|---|---|---|
| Genético (tesis) | población, sin gradientes | muchas evaluaciones | no da incertidumbre por sí mismo |
| Gradiente con forward diferenciable (Fase 3–4) | $\nabla_\theta\text{FOM}$ por autodiferenciación | pocas evaluaciones | mínimos locales: usar **multi-inicio** |
| Red amortizada (Fase 4) | aprende curva → parámetros con datos sintéticos | entrenar una vez, inferir al instante | puede fallar fuera de la distribución de entrenamiento |

## Preguntas de predicción

1. Si duplicás el número de puntos angulares con el mismo ruido relativo, ¿qué pasa con la FOM mínima (con $w=1$) y con la incertidumbre de $\boldsymbol\theta$?
2. ¿Qué pasa con tu FOM si un punto medido es $R=10^{-5}$ cuando el modelo predice $R=10^{-4}$?

<details><summary>Respuestas</summary>

1. La FOM mínima es un **promedio** de residuos al cuadrado, así que se queda aproximadamente igual (≈ nivel de ruido²). La incertidumbre de $\boldsymbol\theta$ baja ≈ $1/\sqrt2$, porque hay el doble de información independiente.
2. El residuo es $|\ln10^{-4}-\ln10^{-5}|=\ln10\approx2.3$, al cuadrado ≈ 5.3, enorme frente a $\varepsilon^2=(0.005)^2$. Si el piso de ruido hace que el punto sea muy ruidoso, ese punto domina la FOM. Por eso el peso importa.
</details>
