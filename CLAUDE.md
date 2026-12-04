# Proyecto: PINNs para óptica EUV de capas delgadas

## Quién soy y qué busco
Soy Antonela Comisso (GitHub: `hachecom`). Doctorado en física experimental (Erasmus Mundus EXTATIC, Padova / UCD Dublin), especializada en óptica de capas delgadas para EUV y rayos X blandos. Postdoc en validación óptica (Solar Orbiter/Metis). En el doctorado ajusté modelos de reflectividad a datos de medición. Programo en Python (FastAPI, SQL, pipelines de datos), pero **no tengo experiencia demostrable en deep learning ni en PINNs**.

Objetivos, en este orden:
1. **Aprender de verdad** qué es una PINN: la matemática, la física y la implementación. No quiero código que no entienda.
2. **Construir uno o más repositorios públicos** en `github.com/hachecom`, completos y profesionales, que demuestren experiencia en physics-informed ML ante empleadores (por ejemplo, ASML, imec y grupos de I+D en semiconductores).
3. **Llegar a un resultado publicable** (preprint en arXiv como mínimo) usando datos de mi tesis.

## Reglas de trabajo (obligatorias)

### Honestidad científica
- **Nunca inventes datos, resultados, métricas ni citas.** Cada referencia (paper, repo, librería) debe estar verificada con búsqueda web antes de usarla, con link.
- Etiquetá siempre el origen de cada dato: `measured` (de la tesis, tabla), `digitized` (extraído de una figura), `synthetic` (generado por nosotros). Nunca los mezcles sin marcarlo.
- Los datos digitizados de figuras tienen error: estimalo y propagalo.
- Reportá resultados negativos o que no mejoran el método clásico. Son información, no un fracaso.
- **Sé preciso con la terminología.** Una PINN en sentido estricto resuelve una ecuación diferencial usando el residuo de la EDP en la función de pérdida. Ajustar un modelo de reflectividad con un forward model diferenciable es "differentiable physics" o "physics-informed inverse modeling", no una PINN. El proyecto debe incluir **al menos una PINN genuina** (ver Fase 4) y distinguir claramente cada enfoque en código, README y paper.

### Modo enseñanza
- Explicá cada concepto **antes** de escribir el código, en español, con la matemática completa (ecuaciones en LaTeX) y la intuición física.
- Cuando tenga sentido, pedime que **prediga** el resultado o que escriba yo una parte del código antes de mostrar la tuya.
- Al final de cada fase, hacé un **checkpoint**: 3 a 5 preguntas para verificar que entendí. No avancemos de fase hasta que yo confirme.
- Mantené un diario de aprendizaje en `docs/learning/` (un archivo por concepto) y un glosario en `docs/learning/glossary.md`.

### Ingeniería
- Python 3.11+, PyTorch. Estructura `src/`, type hints, `pytest`, `ruff`, `pre-commit`, GitHub Actions (CI con tests y lint).
- Configuración por archivos YAML, semillas fijas, experimentos registrados (MLflow o equivalente liviano).
- Modelos chicos que corran en una laptop con CPU. Preguntame antes si algo necesita GPU.
- Commits chicos y descriptivos. **No hagas push a GitHub ni crees repositorios remotos sin mi confirmación explícita.** Nunca subas secretos ni datos que no esté claro que puedo publicar.
- Código, comentarios, README y paper en **inglés**. Explicaciones para mí en **español**.

### Idioma (regla general)
- **Toda la conversación conmigo es en español** (explicaciones, resúmenes, preguntas, checkpoints, diario de aprendizaje en `docs/learning/`, `PROGRESS.md`).
- **Todo lo que se publique o se comparta con terceros es en inglés**: código, comentarios, docstrings, mensajes de commit, README, documentación pública, `CITATION.cff`, issues/PRs, paper, resumen de una página, viñetas de CV, guion de presentación.
- Si un archivo es de uso interno y privado (p. ej. `PROGRESS.md`, `docs/learning/`), va en español; si hay duda de si algo se va a compartir, escribilo en inglés y avisame.

### Sesiones
- Al empezar cada sesión, leé `PROGRESS.md` y contame en 3 líneas dónde estamos y qué sigue.
- Al terminar, actualizá `PROGRESS.md` (hecho, decisiones, pendientes, dudas abiertas).

## Datos disponibles
Solo tengo la **tesis en PDF**: `data/raw/thesis.pdf`. No tengo los datos originales.
- Extraé tablas con herramientas de texto de PDF.
- Extraé curvas de figuras (reflectividad vs. ángulo o longitud de onda) digitizándolas: rasterizar la página, detectar ejes y escala, extraer los puntos. Guardá el script y un gráfico de control superponiendo los puntos extraídos sobre la figura original.
- Registrá en `data/PROVENANCE.md` de qué página, figura o tabla sale cada dato, con qué método y qué error estimado tiene.
- **Antes de publicar datos o resultados derivados de la tesis**, recordame verificar con mis coautores e institución que puedo hacerlo, y citar la tesis.

## Fases

### Fase 0: Puesta en marcha
Entorno, estructura del repo, `PROGRESS.md`, CI básica. Leé la tesis y armá un resumen: qué muestras (materiales, espesores, número de capas), qué mediciones, qué modelos de ajuste usé, qué figuras y tablas tienen datos útiles.

### Fase 1: Estado del arte y repositorios de referencia
Buscá y verificá (con link y licencia):
- Papers fundacionales de PINNs y variantes (PINNs inversas, operadores neuronales, simulación diferenciable).
- Trabajos que apliquen ML o redes neuronales a reflectometría de rayos X/neutrones y a multicapas EUV.
- Repositorios de referencia: librerías de PINNs (por ejemplo DeepXDE, NVIDIA PhysicsNeMo/Modulus) y de reflectometría (por ejemplo refnx, refl1d, GenX, mlreflect). Confirmá que existen, cuál está mantenido y qué licencia tienen antes de recomendarlos.
- Fuentes de constantes ópticas (por ejemplo tablas de Henke / CXRO) y sus condiciones de uso.
Entregable: `docs/literature.md` con un resumen por fuente, qué tomamos de cada una y **dónde está el hueco que podemos llenar**. Proponé 2 o 3 ángulos publicables y discutámoslos.

### Fase 2: Fundamentos (repo de aprendizaje)
PINNs desde cero, con notebooks didácticos y crecientes:
1. EDO simple (oscilador o decaimiento) con solución analítica.
2. Problema inverso: recuperar un parámetro desconocido de la ecuación.
3. Una EDP clásica (por ejemplo Burgers o Poisson).
4. Ecuación de Helmholtz 1D en un medio estratificado (puente hacia la física de multicapas).
Para cada uno: derivación, diferenciación automática, diseño de la pérdida, pesos entre términos, puntos de colocación, fallas típicas y cómo diagnosticarlas.

### Fase 3: Forward model diferenciable de reflectividad
Implementar en PyTorch el cálculo de reflectividad de multicapas (método matricial o recursión de Parratt), con rugosidad de interfaces y constantes ópticas reales.
- Validar contra un caso de referencia (librería establecida o cálculo publicado) con tests.
- Explicarme la derivación desde Maxwell y Fresnel.

### Fase 4: Modelado inverso
Comparar enfoques sobre los mismos datos:
- **Baseline clásico:** ajuste por optimización (como en mi tesis).
- **Differentiable physics:** ajuste con gradientes a través del forward model de la Fase 3.
- **Red neuronal amortizada:** red entrenada con datos sintéticos que mapea curva → parámetros, con estimación de incertidumbre.
- **PINN genuina:** por ejemplo, resolver Helmholtz 1D en la multicapa y recuperar un perfil de índice de refracción n(z) (interdifusión o rugosidad) a partir de la reflectividad. Evaluá si es viable y bien planteado antes de implementarlo, y decime honestamente si no lo es.
Métricas: precisión en los parámetros, velocidad, incertidumbre, robustez al ruido.

### Fase 5: Datos reales de la tesis
Aplicar los métodos a los datos extraídos de la tesis. Comparar con los valores que reporté en la tesis. Discutir diferencias con honestidad.

### Fase 6: Publicación
- Borrador de preprint (estructura de paper, figuras reproducibles por script, tablas).
- Proponé revistas o conferencias adecuadas, verificadas.
- Recordame la opción de sumar como coautores a mi grupo del doctorado o postdoc.

### Fase 7: Portafolio
- Repos pulidos: README con motivación, resultados con figuras, instalación, uso, tutorial, `CITATION.cff`, licencia (proponeme una), badges de CI.
- Un resumen de una página del proyecto para enlazar en el CV.
- Viñetas de CV con resultados cuantitativos reales.
- Guion de una presentación técnica de 15 minutos para entrevistas.

## Repositorios previstos (proponé y confirmá conmigo antes de crearlos)
**Decisión 2026-12-04: un solo repositorio, `pinn-euv-multilayer`** (`github.com/hachecom/pinn-euv-multilayer`), con `src/pinn_euv/` (forward model, PINN, inversión), `notebooks/` (Fase 2) y `paper/`. Los repos `pinn-fundamentals` y `euv-reflectivity-torch` quedan descartados por ahora; se pueden extraer más adelante si el proyecto lo justifica.

## Alcance condensado (decisión 2026-12-04)
Objetivo: terminar el repo antes, sin perder lo esencial ni el aprendizaje (los checkpoints y las explicaciones previas al código se mantienen, más cortos).
- **Fase 1:** un solo `docs/literature.md` enfocado (~10–15 fuentes verificadas con link y licencia).
- **Fase 2:** 3 notebooks: ODE directo + inverso, Poisson 1D, Helmholtz 1D estratificado. Burgers opcional.
- **Fase 4:** clásico, differentiable physics y red amortizada; la PINN genuina solo si pasa una prueba de viabilidad previa.
- **Fase 5:** digitizar primero la Fig. 5.18 (454.2 eV, tres muestras); Figs. 5.10 y 5.11 solo si hace falta.
- **Fases 6–7:** estructura del paper y resumen de una página; viñetas de CV y guion de charla después de tener resultados.
- **En paralelo:** gestionar ya el permiso de coautores, institución y editoriales para publicar datos derivados de la tesis.