# Repository Guidelines

## Project Structure & Module Organization
- `app.py`: Streamlit UI entry point (currently minimal; UI spec lives in `docs/spec.md`).
- `services/`: PDF operations (split/merge helpers) and shared utilities.
- `docs/`: Product requirements (`prd.md`) and technical spec (`spec.md`).
- `paginas/`: Generated output PDFs (kept out of version control when possible).
- `requirements.txt`, `pyproject.toml`, `uv.lock`: dependency and environment metadata.

## Build, Test, and Development Commands
- `python -m venv venv`: create a local virtual environment.
- `source venv/bin/activate`: activate the environment (Windows: `venv\\Scripts\\activate`).
- `pip install -r requirements.txt`: install runtime dependencies.
- `streamlit run app.py`: run the local web UI.

## Coding Style & Naming Conventions
- Python 3.12+ (see `pyproject.toml`).
- Prefer `pathlib.Path` for filesystem work and `pypdf` for PDF operations (per `docs/spec.md`).
- Keep UI logic in `app.py` and PDF logic in `services/`.
- Use clear, Portuguese-friendly naming for user-facing text; internal names can be English or PT-BR but stay consistent within a module.

## Testing Guidelines
- No automated tests are present yet. If adding tests, place them under `tests/` and use `test_*.py` naming.
- Suggested runner once tests exist: `pytest`.
- Keep tests focused on service functions (split/merge/range parsing) and avoid Streamlit UI coupling.

## Commit & Pull Request Guidelines
- Current history uses short, lower-case, PT-BR summaries (e.g., “projeto inicial”). Keep messages concise and action-oriented.
- PRs should include: a brief summary, linked issue (if any), and screenshots/gifs for UI changes.
- For changes touching PDF logic, add sample inputs/outputs in the PR description or `docs/` notes.

## Architecture & Configuration Notes
- Target architecture: Streamlit UI → `services/` → domain/utilities (see `docs/spec.md`).
- Avoid globals; keep core functions pure and deterministic where possible.
- Use local paths for development and avoid hard-coded absolute paths in shared code.
