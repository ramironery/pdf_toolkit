from __future__ import annotations

from pathlib import Path

from pypdf import PdfReader, PdfWriter

from domain.errors import InvalidPathError, PdfReadError, PdfWriteError
from domain.models import OperationResult
from services.utils.naming import sanitize_filename
from services.utils.paths import validate_output_directory, validate_pdf_path


def merge_pdfs(
    input_pdfs: list[Path],
    output_file: Path,
) -> OperationResult:
    if not input_pdfs:
        raise InvalidPathError("Informe ao menos um PDF para mesclar")

    for input_pdf in input_pdfs:
        validate_pdf_path(input_pdf)

    output_dir = output_file.parent if output_file.parent != Path("") else Path(".")
    validate_output_directory(output_dir)

    output_name = sanitize_filename(output_file.stem) or "arquivo_mesclado"
    output_path = output_dir / f"{output_name}.pdf"

    writer = PdfWriter()
    try:
        for input_pdf in input_pdfs:
            reader = PdfReader(str(input_pdf))
            for page in reader.pages:
                writer.add_page(page)
    except Exception as exc:
        raise PdfReadError("Falha ao ler PDFs para mesclar") from exc

    try:
        with output_path.open("wb") as handle:
            writer.write(handle)
    except Exception as exc:
        raise PdfWriteError("Falha ao gravar PDF mesclado") from exc

    return OperationResult(
        success=True,
        message="PDFs mesclados com sucesso.",
        output_files=[str(output_path)],
    )
