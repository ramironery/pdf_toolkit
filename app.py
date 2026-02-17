from __future__ import annotations

from pathlib import Path

import streamlit as st
from pypdf import PdfReader

from domain.errors import PdfReadError, PdfToolkitError
from services.merger import merge_pdfs
from services.splitter import split_by_page, split_by_ranges
from services.utils.naming import sanitize_filename
from services.utils.paths import validate_pdf_path
from services.utils.ranges import parse_ranges


st.set_page_config(page_title="PDF Toolkit", page_icon="📄")

st.title("PDF Toolkit")

operation = st.sidebar.radio(
    "Selecione a operação",
    ["Dividir por página", "Dividir por intervalo", "Mesclar PDFs"],
)


def _show_result(success: bool, message: str, files: list[str]) -> None:
    if success:
        st.success(message)
        if files:
            st.write("Arquivos gerados:")
            st.write(files)
    else:
        st.error(message)


if operation == "Dividir por página":
    st.subheader("Dividir por página")
    input_path = st.text_input("Caminho do PDF")
    output_dir = st.text_input("Diretório destino")

    if st.button("Executar"):
        try:
            result = split_by_page(Path(input_path), Path(output_dir))
            _show_result(result.success, result.message, result.output_files)
        except PdfToolkitError as exc:
            st.error(str(exc))
        except Exception:
            st.error("Erro inesperado")

elif operation == "Dividir por intervalo":
    st.subheader("Dividir por intervalo")
    input_path = st.text_input("Caminho do PDF")
    raw_ranges = st.text_area("Intervalos (ex: 1-5, 8, 10-12)")
    output_dir = st.text_input("Diretório destino")

    if st.button("Executar"):
        try:
            pdf_path = Path(input_path)
            validate_pdf_path(pdf_path)
            try:
                reader = PdfReader(str(pdf_path))
            except Exception as exc:
                raise PdfReadError(f"Falha ao ler PDF: {pdf_path}") from exc
            total_pages = len(reader.pages)
            ranges = parse_ranges(raw_ranges, total_pages)

            result = split_by_ranges(pdf_path, ranges, Path(output_dir))
            _show_result(result.success, result.message, result.output_files)
        except PdfToolkitError as exc:
            st.error(str(exc))
        except Exception:
            st.error("Erro inesperado")

else:
    st.subheader("Mesclar PDFs")
    raw_paths = st.text_area("Caminhos dos PDFs (um por linha)")
    output_dir = st.text_input("Diretório destino")
    output_name = st.text_input("Nome do arquivo final", value="arquivo_mesclado")

    if st.button("Executar"):
        try:
            input_files = [
                Path(line.strip())
                for line in raw_paths.splitlines()
                if line.strip()
            ]
            safe_name = sanitize_filename(output_name) or "arquivo_mesclado"
            output_path = Path(output_dir) / f"{safe_name}.pdf"

            result = merge_pdfs(input_files, output_path)
            _show_result(result.success, result.message, result.output_files)
        except PdfToolkitError as exc:
            st.error(str(exc))
        except Exception:
            st.error("Erro inesperado")
