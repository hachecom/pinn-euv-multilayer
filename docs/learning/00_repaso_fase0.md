# Repaso de la Fase 0

> Diario de aprendizaje (interno, español). Un archivo por concepto; este es el índice.

## Qué hicimos y por qué

| Paso | Qué | Por qué importa para la PINN |
|---|---|---|
| 1 | Inventariamos la tesis y los dos papers | Saber qué datos reales existen: pocos (~10 curvas R(θ) en figuras), así que el entrenamiento será con datos `synthetic` y la tesis servirá para validar |
| 2 | Verificamos tablas y figuras en imagen | La extracción de texto desordena tablas; un dato mal asignado arruina un resultado |
| 3 | Catálogo `data/PROVENANCE.md` | Cada dato lleva etiqueta: `measured` / `digitized` / `synthetic` |
| 4 | Analizamos cómo trataste las incertidumbres | Un modelo inverso es tan honesto como su modelo de ruido |
| 5 | Investigamos el error de BEAR | Tu 0.5 % es relativo y es un piso; falta el piso aditivo |
| 6 | Armamos el repo y alcance condensado | Un solo repo, `pinn-euv-multilayer` |

## Mapa de conceptos (leelos en este orden)

1. [Reflectancia y ecuaciones de Fresnel](01_reflectancia_fresnel.md): de Maxwell a $r_{ij}$ y por qué el EUV exige ángulos rasantes.
2. [Multicapa y recursión de Parratt](02_multicapa_parratt.md): tu Ec. 5.5; la base del *forward model* de la Fase 3.
3. [Rugosidad de Névot–Croce](03_rugosidad_nevot_croce.md): tu Ec. 5.4.
4. [Ajuste y figura de mérito en ln R](04_ajuste_fom_ln_r.md): tu Ec. 5.6 y por qué el algoritmo genético.
5. [Modelo de ruido](05_modelo_de_ruido.md): $\sigma_R^2=(\varepsilon R)^2+\sigma_0^2$.
6. [Identificabilidad](06_identificabilidad.md): por qué a 454.2 eV el ajuste necesitó interlayers.
7. [Glosario](glossary.md).

## Vocabulario del proyecto (importante para el paper)

Tres cosas distintas que no hay que llamar "PINN":

- **Ajuste clásico** (tu tesis): optimización de parámetros (genético, gradiente) sobre un *forward model* analítico.
- **Física diferenciable** (*differentiable physics*): el mismo *forward model* escrito en PyTorch, para ajustar con gradientes por autodiferenciación. Fase 3 y 4.
- **PINN genuina**: una red neuronal que representa una **función** (por ejemplo $E(z)$) y se entrena minimizando el **residuo de una ecuación diferencial** (por ejemplo Helmholtz). Fase 2 y, si es viable, Fase 4.

## Cómo estudiar esto

Cada concepto termina con **preguntas de predicción**. Intentá responder antes de abrir la respuesta (están en bloques desplegables). Si algo no cierra, anotalo en `PROGRESS.md` como duda y lo vemos.
