from __future__ import annotations

from pathlib import Path

from domain.errors import InvalidPathError


def validate_pdf_path(path: Path) -> None:
    if not path.exists():
        raise InvalidPathError(f"Arquivo não encontrado: {path}")
    if not path.is_file():
        raise InvalidPathError(f"Caminho não é um arquivo: {path}")
    if path.suffix.lower() != ".pdf":
        raise InvalidPathError("Arquivo deve ter extensão .pdf")


def validate_output_directory(path: Path) -> None:
    if path.exists() and not path.is_dir():
        raise InvalidPathError(f"Destino não é um diretório: {path}")

    if not path.exists():
        try:
            path.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            raise InvalidPathError(f"Não foi possível criar diretório: {path}") from exc

    test_file = path / ".__write_test"
    try:
        test_file.write_text("ok", encoding="utf-8")
        test_file.unlink(missing_ok=True)
    except OSError as exc:
        raise InvalidPathError(f"Sem permissão de escrita em: {path}") from exc
