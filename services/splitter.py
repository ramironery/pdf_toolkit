from __future__ import annotations

from pathlib import Path

from pypdf import PdfReader, PdfWriter

from domain.errors import PdfReadError, PdfWriteError
from domain.models import OperationResult, PageRange
from services.utils.naming import sanitize_filename
from services.utils.paths import validate_output_directory, validate_pdf_path


def _safe_pdf_stem(path: Path) -> str:
    stem = sanitize_filename(path.stem)
    return stem or "arquivo"


def split_by_page(
    input_pdf: Path,
    output_dir: Path,
    zero_pad: int = 3,
) -> OperationResult:
    validate_pdf_path(input_pdf)
    validate_output_directory(output_dir)

    try:
        reader = PdfReader(str(input_pdf))
    except Exception as exc:
        raise PdfReadError(f"Falha ao ler PDF: {input_pdf}") from exc

    output_files: list[str] = []
    base_name = _safe_pdf_stem(input_pdf)

    try:
        for idx, page in enumerate(reader.pages, start=1):
            writer = PdfWriter()
            writer.add_page(page)
            filename = f"{base_name}_pag_{idx:0{zero_pad}}.pdf"
            output_path = output_dir / filename
            with output_path.open("wb") as handle:
                writer.write(handle)
            output_files.append(str(output_path))
    except Exception as exc:
        raise PdfWriteError("Falha ao escrever PDF(s) gerados") from exc

    return OperationResult(
        success=True,
        message=f"PDF dividido em {len(output_files)} arquivo(s).",
        output_files=output_files,
    )


def split_by_ranges(
    input_pdf: Path,
    ranges: list[PageRange],
    output_dir: Path,
    zero_pad: int = 3,
) -> OperationResult:
    validate_pdf_path(input_pdf)
    validate_output_directory(output_dir)

    try:
        reader = PdfReader(str(input_pdf))
    except Exception as exc:
        raise PdfReadError(f"Falha ao ler PDF: {input_pdf}") from exc

    output_files: list[str] = []
    base_name = _safe_pdf_stem(input_pdf)

    try:
        for page_range in ranges:
            writer = PdfWriter()
            for page_number in range(page_range.start, page_range.end + 1):
                writer.add_page(reader.pages[page_number - 1])
            filename = (
                f"{base_name}_{page_range.start:0{zero_pad}}"
                f"-{page_range.end:0{zero_pad}}.pdf"
            )
            output_path = output_dir / filename
            with output_path.open("wb") as handle:
                writer.write(handle)
            output_files.append(str(output_path))
    except Exception as exc:
        raise PdfWriteError("Falha ao escrever PDF(s) gerados") from exc

    return OperationResult(
        success=True,
        message=f"PDF dividido em {len(output_files)} intervalo(s).",
        output_files=output_files,
    )
