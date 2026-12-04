# Glosario

> Interno (español). Término (inglés) — definición breve — dónde aparece. Se amplía en cada fase.

| Término | Definición | Concepto |
|---|---|---|
| Ángulo rasante (grazing angle) $\alpha$ | Ángulo medido desde la **superficie**, no desde la normal | 1 |
| Ángulo crítico $\alpha_c\approx\sqrt{2\delta}$ | Debajo hay reflexión externa total | 1 |
| Constantes ópticas $\delta,\beta$ | $n=1-\delta+i\beta$; dispersión y absorción | 1 |
| Coeficiente de Fresnel $r_{ij}$ | Amplitud de reflexión en una interfaz plana | 1 |
| Reflectancia $R$ | $|r|^2$; intensidad reflejada/incidente | 1 |
| $k_z$ | Componente normal del vector de onda en el medio | 1, 2 |
| Franjas de Kiessig | Oscilaciones de $R(\alpha)$ por interferencia entre interfaces; período $\approx\lambda/(2d)$ | 2 |
| Recursión de Parratt | Cálculo de $r$ de una multicapa de abajo hacia arriba | 2 |
| Forward model | Modelo directo: parámetros → curva $R(\alpha)$ | 2 |
| Névot–Croce | Factor $e^{-2k_{z,i}k_{z,j}\sigma^2}$ por rugosidad | 3 |
| Rugosidad/difusividad $\sigma$ | Ancho efectivo de una interfaz; indistinguibles en reflectancia | 3 |
| FOM (figura de mérito) | Función que se minimiza en el ajuste; en tu tesis, error cuadrático en $\ln R$ | 4 |
| Problema inverso | Del dato al parámetro | 4 |
| Algoritmo genético | Optimización por población, selección y mutación | 4 |
| Mínimo local | Solución que parece óptima solo en su entorno | 4 |
| Verosimilitud (likelihood) | Probabilidad del dato dado un parámetro | 4 |
| Ruido relativo / aditivo | $\sigma\propto R$ / $\sigma$ constante | 5 |
| Error de modelo | Error por suponer un modelo aproximado (no por medir mal) | 5 |
| Parámetro nuisance | Parámetro que no interesa pero afecta el resultado; se marginaliza | 5, 6 |
| Identificabilidad | Que los datos fijen los parámetros | 6 |
| Matriz de Fisher $F$ | $J^\top\Sigma^{-1}J$; cuantifica información sobre los parámetros | 6 |
| Cramér–Rao | Cota inferior de la covarianza de un estimador | 6 |
| Perfil de verosimilitud | Ajuste con un parámetro fijado, repetido a lo largo de un rango | 6 |
| Diferenciación automática | Gradientes exactos por regla de la cadena en el código | (Fase 2) |
| PINN | Red que representa una función y se entrena con el **residuo de una EDP** | (Fase 2) |
| Física diferenciable | Forward model en PyTorch para ajustar con gradientes; **no** es una PINN | (Fase 3) |
| `measured` / `digitized` / `synthetic` | Origen del dato: tabla / figura digitalizada / generado por código | PROVENANCE |
