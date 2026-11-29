# PROGRESS

## Estado (2026-11-28) — Fase 0 en curso

### Hecho
- Regla de idioma agregada a `CLAUDE.md` (conversación en español; todo lo publicable en inglés).
- Inventario de `data/raw` (3 PDFs) y resumen de la tesis: `docs/phase0_inventory.md`.
- Texto extraído a `data/interim/text/` (derivado, no publicar).

- `git init -b main` dentro de `PINN-project` (repo propio, sin commits ni remoto).
- Estructura: `pyproject.toml`, `src/pinn_euv/`, `tests/`, `configs/default.yaml` (seed 42), `.pre-commit-config.yaml`, CI en `.github/workflows/ci.yml`, `README.md`. `.venv` con Python 3.12.7; ruff y pytest pasan (2 tests).

### Decisiones
- `PROGRESS.md` y `docs/` internos van en español; `data/PROVENANCE.md`, README, código y todo lo público, en inglés.

### Pendiente (Fase 0)
- Instalar PyTorch CPU (extra `torch`) al empezar la Fase 2; `pre-commit install` y MLflow pendientes; elegir licencia.
- Verificar visualmente las tablas desordenadas (Tabla 5.1, 3.1, 3.2, SPIE Tabla 3).
- Rasterizar las páginas con figuras R(θ) (págs. PDF 68, 70, 71, 78) para la digitalización (Fase 5/datos). Falta herramienta (PyMuPDF).
- Crear `data/PROVENANCE.md` (en inglés).

### Dudas abiertas
1. `CLAUDE.md` dice `data/raw/thesis.pdf`; el archivo real es `Final_Thesis_Antonela_Comisso.pdf`. ¿Renombro o actualizo la ruta?
2. (Resuelta) git init dentro de `PINN-project`. Nota: existe otro repo en `C:\` ajeno al proyecto.
3. Confirmar correspondencia Eb1/Eb2/Eb3 ↔ E6B/E5A/E7B.
4. ¿Hay permiso para usar figuras/tablas de los papers (derechos de editorial) si se publican?
