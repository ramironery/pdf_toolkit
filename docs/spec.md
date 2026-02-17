# SPEC TÉCNICA

## Sistema Web de Manipulação de PDFs

**Stack: Python + Streamlit + pypdf**

**1. Arquitetura Lógica**

UI (Streamlit - app.py)
        ↓
Application Layer (services)
        ↓
Domain Layer (models + errors)
        ↓
Infrastructure (filesystem + pypdf)

> Sem banco de dados. Stateless.

**2. Domínio**

**2.1 Models (domain/models.py)**

**OperationResult**

    `class OperationResult:
        def __init__(
            self,
            success: bool,
            message: str,
            output_files: list[str] | None = None,
            warnings: list[str] | None = None,
        ):
            self.success = success
            self.message = message
            self.output_files = output_files or []
            self.warnings = warnings or []`

**RangeModel**

    class PageRange:
        def __init__(self, start: int, end: int):
            self.start = start
            self.end = end

> Regra:
start >= 1
end >= start

**2.2 Errors (domain/errors.py)**

    class PdfToolkitError(Exception):
        pass
    
    class InvalidPathError(PdfToolkitError):
        pass
    
    class InvalidRangeError(PdfToolkitError):
        pass
    
    class PdfReadError(PdfToolkitError):
        pass
    
    class PdfWriteError(PdfToolkitError):
        pass

**3. Camada de Utilitários**
**3.1 ranges.py**

    parse_ranges(raw_input: str, total_pages: int) -> list[PageRange]
    
    Entrada:
    
    "1-5, 8, 10-12"
    
    Saída:
    
    [
      PageRange(1,5),
      PageRange(8,8),
      PageRange(10,12)
    ]
    
    Validações:
    
    remover espaços
    
    aceitar números isolados
    
    start <= end
    
    end <= total_pages
    
    levantar InvalidRangeError se inválido

**3.2 paths.py**

    validate_pdf_path(path: Path) -> None
    
    Valida:
    
    - existe
    
    - é arquivo
    
    - extensão .pdf
    
    validate_output_directory(path: Path) -> None
    
    - se não existir → criar
    
    - verificar permissão de escrita
    
    - levantar InvalidPathError se falhar
    
**3.3 naming.py**

    sanitize_filename(name: str) -> str
    
    Remove:
    
    - caracteres inválidos (/:*?"<>|)
    
    - múltiplos espaços
    
    - trim
    
**4. Services Layer**
**4.1 splitter.py**

    split_by_page(
    input_pdf: Path,
    output_dir: Path,
    zero_pad: int = 3
    ) -> OperationResult

**Processo:**

- validar paths

- abrir PdfReader

- iterar páginas

**gerar nome:**

- base_pag_001.pdf

- salvar

- retornar lista de arquivos

**Erros:**

- PdfReadError

- PdfWriteError

------------

    split_by_ranges(
    	input_pdf: Path,
    	ranges: list[PageRange],
    	output_dir: Path,
    	zero_pad: int = 3
    ) -> OperationResult

**Processo:**

- validar paths

- validar ranges

**para cada range:**

- criar PdfWriter

- adicionar páginas

**salvar com nome:**

- base_001-005.pdf

**4.2 merger.py**

    merge_pdfs(
    	input_pdfs: list[Path],
    	output_file: Path
    ) -> OperationResult

**Valida:**

- todos existem

- todos são .pdf

**Processo:**

- criar PdfWriter

**para cada arquivo:**

- abrir PdfReader

- iterar páginas

- adicionar ao writer

- salvar uma vez no final

**Retorna:**

- caminho final gerado

**5. UI SPEC (app.py)**

**Estrutura**

**Sidebar**

    operation = st.sidebar.radio(
        "Selecione a operação",
        ["Dividir por página", "Dividir por intervalo", "Mesclar PDFs"]
    )

**5.1 Fluxo: Dividir por Página**

**Campos:**

- text_input: Caminho PDF

- text_input: Diretório destino

- button: Executar

**Execução:**

- chamar `split_by_page()`

- capturar exceções

- exibir resultado

**5.2 Fluxo: Dividir por Intervalo**

**Campos**:

- Caminho PDF

- Intervalos (text_area)

- Diretório destino

- botão executar

**Fluxo:**

- abrir PDF só para contar páginas

    parse_ranges()
    chamar split_by_ranges()
    
**5.3 Fluxo: Merge**

**Campos:**

- Text_area (um caminho por linha)

- Diretório destino

- Nome arquivo final

- botão executar

**Fluxo:**

- converter linhas em lista Path

- chamar `merge_pdfs()`

**6. Tratamento de Erros**

**Padrão na UI:**

    try:
        result = service(...)
        if result.success:
            st.success(result.message)
            st.write(result.output_files)
    except PdfToolkitError as e:
        st.error(str(e))
    except Exception as e:
        st.error("Erro inesperado")

**7. Regras Técnicas Importantes**

    1. Não usar variáveis globais

    3. Funções puras no core

    5. UI não deve conter lógica de PDF

    6. Sempre usar pathlib

    7. Sempre usar pypdf

    8. Performance

**Limitações iniciais:**

- PDFs até ~100MB

- Operações síncronas

- Sem paralelismo

- Possível evolução:

- ThreadPool

- Barra de progresso real

- Processamento assíncrono

**9. Segurança**

- Não expor na internet

- Rodar com usuário não-root

- Validar extensão

- Sanitizar nome final

**10. Testes Recomendados**

**Testar:**

-  split 1 página

-  split intervalo simples

-  split intervalo múltiplo

-  merge 3 arquivos

-  intervalo inválido

-  path inexistente