# PROGRESS

## Estado (2026-11-28) — Fase 0 en curso

### Hecho
- Regla de idioma agregada a `CLAUDE.md` (conversación en español; todo lo publicable en inglés).
- Inventario de `data/raw` (3 PDFs) y resumen de la tesis: `docs/phase0_inventory.md`.
- Texto extraído a `data/interim/text/` (derivado, no publicar).

- `git init -b main` dentro de `PINN-project` (repo propio, sin commits ni remoto).
- Estructura: `pyproject.toml`, `src/pinn_euv/`, `tests/`, `configs/default.yaml` (seed 42), `.pre-commit-config.yaml`, CI en `.github/workflows/ci.yml`, `README.md`. `.venv` con Python 3.12.7; ruff y pytest pasan (2 tests).

- Primer push de `main` a `github.com/hachecom/pinn-euv-multilayer`.
- PyMuPDF instalado en `.venv`; páginas clave rasterizadas en `data/interim/pages/`. Verificadas: Tablas 5.1, 5.2 y SPIE Tabla 3; vistas Figs. 5.10, 5.11 y 5.18 (R(θ) en escala log, digitizables).
- `data/PROVENANCE.md` creado (en inglés) con tablas verificadas y figuras candidatas.

- Análisis integral de incertidumbres de la tesis (todas las variables + conclusiones): `docs/uncertainty_analysis.md`. Hallazgos clave: el 0.5 % no se deriva en ningún texto; la Tabla 5.2 usa SD de 3 muestras (no el ±0.5 %); "10 %" de las conclusiones solo lo cumplen 12 de 26 valores; d_i y σ_i fijados sin propagar su incertidumbre; sin FOM reportado; XPS con dos referencias de C 1s (284.5 vs 285.5 eV).

- Investigación externa del error de BEAR: `docs/bear_uncertainty_research.md`. Sin presupuesto de incertidumbre publicado; dos grupos declaran ≈1 % de exactitud en reflectividad absoluta en BEAR; goniómetro 0.01°, alineación ~0.1°; misma normalización (malla de Au + fondo oscuro) que tu Ec. 5.2. Se usó PyMuPDF para extraer texto de 3 PDFs de arXiv (copias en el scratchpad, no en el repo).

### Decisiones
- `PROGRESS.md` y `docs/` internos van en español; `data/PROVENANCE.md`, README, código y todo lo público, en inglés.

### Pendiente (Fase 0)
- Instalar PyTorch CPU (extra `torch`) al empezar la Fase 2; `pre-commit install` y MLflow pendientes; elegir licencia.
- Verificar visualmente Tablas 3.1 y 3.2 (págs. PDF 44–45; ya rasterizadas).
- Fase 1: estado del arte y repos de referencia (`docs/literature.md`).

### Dudas abiertas
1. `CLAUDE.md` dice `data/raw/thesis.pdf`; el archivo real es `Final_Thesis_Antonela_Comisso.pdf`. ¿Renombro o actualizo la ruta?
2. (Resuelta) git init dentro de `PINN-project`. Nota: existe otro repo en `C:\` ajeno al proyecto.
3. (Resuelta) Correspondencia Eb1/Eb2/Eb3 ↔ E6B/E5A/E7B confirmada por espesor, rugosidad y paneles AFM.
5. (Parcial) Según la autora, el 0.5 % es relativo y se obtuvo de la medición (Ec. 5.2 en cada ángulo/energía; un solo scan); modelo de ruido propuesto σ_R² = (εR)² + σ_piso², piso por estimar en Fase 5. Además lo recuerda como error informado por BEAR; el texto no lo atribuye al beamline. Falta confirmar qué cubre y si es relativo. Notas previas: El "0.5 %" de error en reflectancia: la tesis (cap. 5.3, pág. impresa 48 y 54), OE2016 y SPIE2015 solo dicen "estimated to be of the order of 0.5 %", sin derivación ni aclarar si es relativo o absoluto. Deducción: tiene que ser multiplicativo (FOM en ln R). Falta decidir el modelo de ruido para los puntos de bajo R (~1e-4), que visiblemente tienen más dispersión.
4. ¿Hay permiso para usar figuras/tablas de los papers (derechos de editorial) si se publican?
