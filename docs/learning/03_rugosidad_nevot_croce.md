# 3. Rugosidad de interfaz: Névot–Croce

> Interno (español). Tu tesis, Ec. 5.4 y el uso de "roughness/diffuseness" $\sigma_i$.

## 3.1 El problema

Fresnel supone interfaces perfectamente planas. Una interfaz rugosa o interdifundida dispersa luz fuera de la dirección especular y **reduce la reflectancia especular**. En EUV y rayos X blandos, donde $\lambda$ es del orden de nm, una rugosidad de décimas de nm ya pesa.

## 3.2 La corrección

Se multiplica el coeficiente de cada interfaz por un factor gaussiano:

$$r_{ij}\;\rightarrow\;r_{ij}\,\exp\!\left(-2\,k_{z,i}\,k_{z,j}\,\sigma_j^2\right)\quad\text{(Névot–Croce, tu Ec. 5.4)}.$$

Aquí $\sigma$ es la desviación estándar de la altura de la interfaz (con una distribución de alturas gaussiana). Névot–Croce usa el producto $k_{z,i}k_{z,j}$ y no $k_{z,i}^2$ para tener en cuenta que la onda se refracta al cruzar la interfaz.

Si $k_{z,i}\approx k_{z,j}$ (poco contraste), la intensidad especular cae como

$$R\to R\,\exp\!\left(-4k_z^2\sigma^2\right),\qquad k_z\approx\tfrac{2\pi}{\lambda}\sin\alpha .$$

## 3.3 Orden de magnitud con tus números

$\lambda=2.73$ nm (454.2 eV) y $\sigma=0.5$ nm:

| $\alpha$ | $k_z$ (nm⁻¹) | factor $e^{-4k_z^2\sigma^2}$ |
|---|---|---|
| 10° | 0.40 | 0.85 |
| 20° | 0.79 | 0.54 |

Es decir, la rugosidad apaga más las franjas **a ángulos altos**, justo donde $R$ ya es bajo ($10^{-4}$). Esto es parte de por qué la zona de ángulos altos es la más informativa y también la más ruidosa.

## 3.4 Qué significa $\sigma_i$ en tu tesis

Tu texto aclara que $\sigma_i$ representa **rugosidad + difusividad** indistinguibles (pág. 53). Una interfaz con un perfil de índice suave de ancho $\sim\sigma$ produce un efecto casi igual al de una interfaz rugosa. Dos consecuencias para el proyecto:

- El AFM (que mide la **altura de la superficie** libre, ventana de 2 µm, 256 px) no mide la rugosidad de las interfaces **enterradas**, ni la interdifusión.
- La interdifusión es justo lo que querríamos recuperar con un perfil continuo $n(z)$ (la PINN de la Fase 4).

## 3.5 Límites del modelo

Névot–Croce es una aproximación de **rugosidad pequeña** y dispersión difusa débil. Si $\sigma$ crece, o la interfaz tiene correlaciones laterales, el modelo deja de valer. En el repo lo vamos a tratar como un **modelo** más, con su propio error (error de modelo, concepto 5).

## Preguntas de predicción

1. Con dos muestras idénticas salvo la rugosidad de la interfaz TiO2/SiO2 (0.3 nm vs. 0.6 nm), ¿en qué rango angular esperás ver la mayor diferencia entre sus curvas $R(\alpha)$?
2. ¿Por qué un AFM de la superficie no alcanza para fijar $\sigma$ de la interfaz TiO2/SiO2?

<details><summary>Respuestas</summary>

1. A **ángulos altos** (mayor $k_z$), porque el factor es $e^{-4k_z^2\sigma^2}$ y crece con $k_z^2$. A ángulos bajos las dos curvas casi coinciden.
2. Porque el AFM mide la altura de la superficie libre, no una interfaz enterrada, y porque $\sigma$ del modelo mezcla rugosidad e interdifusión, que el AFM no ve.
</details>
