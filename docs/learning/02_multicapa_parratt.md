# 2. Multicapa y recursión de Parratt

> Interno (español). Tu tesis, cap. 2.2.2–2.2.3 y Ec. 5.5. Es el **forward model** que vamos a escribir en PyTorch en la Fase 3.

## 2.1 Una capa: reflexiones múltiples

En una capa de espesor $d$ hay infinitas reflexiones internas que interfieren. Sumando la serie geométrica de amplitudes:

$$r=\frac{r_{01}+r_{12}\,e^{2i\varphi}}{1+r_{01}r_{12}\,e^{2i\varphi}},\qquad \varphi=k_{z,1}\,d .$$

$e^{2i\varphi}$ es la fase de ida y vuelta dentro de la capa. Esa fase es la que produce las **franjas de Kiessig**.

## 2.2 Muchas capas: recursión (Parratt)

Numerá los medios: $0$ = vacío, $1,\dots,N$ = capas, $N+1$ = sustrato semi-infinito. La interfaz $j$ separa el medio $j$ del $j+1$ y tiene $\rho_j=r_{j,j+1}$ (de la ecuación de Fresnel, con rugosidad: concepto 3). Sea $X_j$ la reflexión de amplitud de la interfaz $j$ **incluyendo todo lo que hay debajo**:

$$X_N=\rho_N,\qquad X_j=\frac{\rho_j+X_{j+1}\,e^{2i\varphi_{j+1}}}{1+\rho_j\,X_{j+1}\,e^{2i\varphi_{j+1}}}\ (j=N-1,\dots,0),$$

$$R(\alpha)=|X_0|^2 .$$

Se empieza abajo (sustrato) y se sube capa por capa. Es tu Ec. 5.5 aplicada recursivamente (aparece como "tabla de iteración" en tu Fig. 2.3).

## 2.3 Qué hace física y matemáticamente buena a esta recursión

- **Es un bucle sobre capas con aritmética compleja**: PyTorch lo diferencia automáticamente. Eso es lo que convierte tu forward model en *física diferenciable* (Fase 3).
- **Estable numéricamente** (a diferencia de la matriz de transferencia sin cuidado, que con capas absorbentes gruesas puede desbordar).
- **Costo lineal en el número de capas**: con $N=5$ (C, int1, TiO2, int2, SiO2) es trivial, aun en CPU.

## 2.4 Franjas de Kiessig y espesor: un chequeo rápido

El máximo siguiente aparece cuando la fase cambia en $2\pi$. Con índice ≈ 1 (válido a 454.2 eV),

$$\Delta\alpha\approx\frac{\lambda}{2d\cos\alpha}\quad(\text{en radianes}).$$

Ejemplo con $\lambda=1239.84/454.2\ \text{eV}=2.73$ nm y $\alpha\approx10^\circ$:

| Muestra | $d$ (nm) | $\Delta\alpha$ aprox. |
|---|---|---|
| Eb1 | 22.7 | ≈ 3.5° |
| Eb2 | 48.5 | ≈ 1.6° |
| Eb3 | 102.9 | ≈ 0.8° |

Coincide cualitativamente con la Fig. 5.18 (Eb1 tiene pocas franjas anchas; Eb3, muchísimas finas). **La posición de las franjas fija el espesor y no depende de un error de escala en $R$**; esto vuelve a aparecer en el concepto 5.

## 2.5 Tests que vamos a escribir en la Fase 3

1. Una sola interfaz $\Rightarrow$ coincide con Fresnel.
2. Capa muy gruesa y absorbente $\Rightarrow$ coincide con la interfaz de arriba sola.
3. $0\le R\le1$ para materiales sin ganancia.
4. Período de franjas $\approx\lambda/(2d)$.
5. Comparación contra una librería establecida (la elegimos en la Fase 1; **no la asumo hasta verificarla**).

## Preguntas de predicción

1. Si la capa de C pasa de 0.6 a 1.2 nm a 454.2 eV, ¿qué esperás que cambie más: la posición de las franjas o su amplitud? ¿Por qué?
2. ¿Por qué empezar la recursión desde el sustrato y no desde el vacío?

<details><summary>Respuestas</summary>

1. Mi expectativa (a **verificar con el forward model en la Fase 3**, no es un resultado): el espesor total del apilado cambia poco en términos relativos (0.6 nm sobre 48.5 nm ≈ 1 % en Eb2, pero ≈ 2.6 % en Eb1), así que el período de las franjas se corre poco en Eb2 y algo más en Eb1. En cambio el **contraste** de las franjas sí cambia, porque la reflexión de la interfaz superior (C/TiO2 y vacío/C) interfiere con las demás. No es despreciable la fase de la capa de C: $2k_zd\approx0.5$ rad a 10° con 0.6 nm, y se duplica con 1.2 nm.
2. Porque el sustrato es semi-infinito: su reflexión $\rho_N$ no depende de nada que esté debajo, así que es el único punto de partida cerrado. Cada capa agrega su fase y su interfaz sobre un resultado ya conocido.
</details>
