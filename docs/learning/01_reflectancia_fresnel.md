# 1. Reflectancia y ecuaciones de Fresnel

> Interno (español). Conecta con tu tesis, cap. 2.2.1 y Ec. 5.1 y 5.3.

## 1.1 Qué mide la reflectancia

$$R=\frac{I_{\text{reflejada}}}{I_{\text{incidente}}}=|r|^2$$

$r$ es el coeficiente de reflexión de **amplitud** (complejo: lleva fase). Lo que medís es intensidad, así que perdés la fase; esa pérdida es la raíz de varios problemas de identificabilidad (ver concepto 6).

## 1.2 Índice de refracción en EUV y rayos X blandos

$$n=1-\delta+i\beta,\qquad \delta,\beta\sim10^{-1}\text{ a }10^{-6}$$

- $\delta$: dispersión (parte real; $1-\delta<1$).
- $\beta$: absorción.
- Convención de signo: tu tesis usa $+i\beta$; la tabla de Henke/CXRO usa $-i\beta$ (otra convención temporal). Hay que cuidarlo al comparar.

Origen microscópico (átomos independientes, Henke): con $n_a$ átomos por unidad de volumen y factores de dispersión atómica $f_1+if_2$,

$$\delta=\frac{r_e\lambda^2}{2\pi}\,n_a f_1,\qquad \beta=\frac{r_e\lambda^2}{2\pi}\,n_a f_2 .$$

Cerca de un borde de absorción el modelo de átomos independientes falla (tu cap. 5.5.2): el entorno químico cambia $f_1,f_2$.

## 1.3 De Maxwell a Fresnel

En una interfaz plana entre medios no magnéticos, las condiciones de contorno de Maxwell exigen continuidad de las componentes **tangenciales** de $\mathbf E$ y $\mathbf H$. Para polarización s (campo eléctrico perpendicular al plano de incidencia):

$$r_{ij}^{s}=\frac{n_i\cos\theta_i-n_j\cos\theta_j}{n_i\cos\theta_i+n_j\cos\theta_j}\quad\text{(tu Ec. 5.3)},\qquad n_i\sin\theta_i=n_j\sin\theta_j\ \text{(Snell)}.$$

Los ángulos $\theta$ están medidos desde la **normal**. En reflectometría se usa el ángulo **rasante** $\alpha=90^\circ-\theta$. Definiendo la componente normal del vector de onda en el medio $j$,

$$k_{z,j}=\frac{2\pi}{\lambda}\sqrt{n_j^2-\cos^2\alpha}\ \ (\text{vacío arriba: } n_0=1),$$

queda la forma que vamos a programar:

$$r_{ij}=\frac{k_{z,i}-k_{z,j}}{k_{z,i}+k_{z,j}}.$$

## 1.4 Por qué ángulos rasantes y qué es el ángulo crítico

Como $n<1$, el vacío es el medio "más denso". Por debajo de un ángulo crítico hay reflexión externa total:

$$\alpha_c\approx\sqrt{2\delta}\quad(\beta\ll\delta).$$

A incidencia normal $R\approx(\delta^2+\beta^2)/4$, del orden de $10^{-4}$ o menos: casi nada. Por eso todo se mide con $\alpha$ de pocos grados, y por eso importa tanto el cociente $\beta/\delta$ (tu cap. 5.5.1, ref. [66]): si $\beta/\delta<1$ hay un hombro nítido bajo $\alpha_c$ y las constantes se determinan bien; si $\beta/\delta\gtrsim1$ la curva es casi exponencial y se pierde sensibilidad.

## 1.5 Caso límite útil: $\delta=0$ (454.2 eV)

Con $n=1+i\beta$ y $\beta\ll\sin^2\alpha$:

$$r_{0,1}\approx-\frac{i\beta}{2\sin^2\alpha}\ \Rightarrow\ R\approx\frac{\beta^2}{4\sin^4\alpha}.$$

Orden de magnitud con $\beta\approx7\times10^{-4}$ (Tabla 5.2) y $\alpha=10^\circ$: $R\sim10^{-4}$ para la interfaz vacío/TiO2 sola. Tus curvas de la Fig. 5.18 están en $10^{-3}$ a $10^{-2}$ a ese ángulo: la reflectancia **no viene de la interfaz TiO2/vacío**, sino de las interfaces enterradas (capa de C, interlayers, SiO2/Si). Es la razón física de lo que escribiste en 5.5.2.

## Preguntas de predicción

1. Si $\delta$ del TiO2 se duplica (sin tocar $\beta$), ¿el ángulo crítico sube o baja, y en qué factor aproximado?
2. A $E=454.2$ eV, ¿esperás que cambiar el espesor del TiO2 mueva las franjas, aunque $\delta\approx0$? ¿Por qué?

<details><summary>Respuestas</summary>

1. $\alpha_c\propto\sqrt{\delta}$: sube en un factor $\sqrt2\approx1.41$.
2. Sí. Las franjas (Kiessig) vienen de la interferencia entre las reflexiones de la capa de C/interlayer superior y la interfaz enterrada; el TiO2, aunque casi transparente en la parte real, introduce una **fase** $k_z d$ con $k_z\approx k\sin\alpha$ (índice ≈ 1). Por eso Eb1, Eb2 y Eb3 muestran franjas con períodos distintos en la Fig. 5.18.
</details>
