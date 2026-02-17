# PRD — PDF Toolkit

## 1. Visão do Produto

**Nome**

PDF Toolkit

**Objetivo**

Disponibilizar uma aplicação web leve para manipulação de arquivos PDF (dividir e mesclar), acessível via navegador, executável localmente ou na rede interna, sem necessidade de autenticação.

**Público-Alvo**

- Profissionais de TI
- Usuários administrativos
- Usuários domésticos
- Pequenos escritórios

### 2. Problema

**Usuários precisam:**

- Dividir PDFs grandes
- Extrair páginas específicas
- Mesclar múltiplos PDFs
- Fazer isso sem instalar softwares pesados

### 3. Proposta de Valor

- Interface simples via navegador
- Leve e rápida
- Funciona local ou em rede
- Não requer login
- Baseada em Python (fácil manutenção)

### 4. Stack Tecnológica

- Backend/UI: Streamlit
- Manipulação PDF: pypdf
- Gerenciamento de Arquivos: pathlib
- Ambiente: Python 3.10+

### 5. Funcionalidades

**5.1 Dividir por Página**

- Input: Caminho do PDF
- Output: Pasta destino
- Resultado: 1 PDF por página
- Nome padrão: arquivo_pag_001.pdf

**5.2 Dividir por Intervalo**

Input:
- Caminho do PDF
- Intervalo(s) (ex: 1-5, 8-12)
- Pasta destino

Resultado:
- Um PDF por intervalo
- Nome padrão: arquivo_1-5.pdf

Validação:
- Intervalo válido
- Não exceder total de páginas
- Não permitir intervalos negativos

**5.3 Mesclar PDFs (Merge)**

Input:
- Lista de caminhos de PDFs
- Pasta destino
- Nome do arquivo final

Resultado:
- PDF único consolidado

Validação:
- Verificar existência dos arquivos
- Garantir ordem definida pelo usuário

### 6. Interface (UX)

**Estrutura**

Sidebar:
- Seletor de operação:
- Dividir por Página
- Dividir por Intervalo
- Mesclar PDFs

Área principal:
- Campos dinâmicos conforme operação selecionada

Fluxo Dividir por Página
Campo texto: Caminho do PDF
Campo texto: Caminho destino
Botão: Executar
Mensagem de sucesso ou erro

**Fluxo Dividir por Intervalo**

- Caminho PDF
- Campo texto: Intervalos
- Caminho destino
- Botão executar
- Feedback

**Fluxo Merge**

- Campo múltiplos caminhos (textarea)
- Caminho destino
- Nome arquivo final
- Botão executar
- Feedback

### 7. Requisitos Funcionais

1. RF01: Sistema deve dividir PDF por página
2. RF02: Sistema deve dividir PDF por intervalo
3. RF03: Sistema deve mesclar múltiplos PDFs
4. RF04: Sistema deve validar existência dos arquivos
5. RF05: Sistema deve validar intervalos
6. RF06: Sistema deve informar erros claramente

### 8. Requisitos Não Funcionais

1. RNF01: Deve rodar com streamlit run app.py
2. RNF02: Tempo de resposta aceitável (<5s para PDFs até 50MB)
3. RNF03: Código organizado em módulos
4. RNF04: Não exigir autenticação
5. RNF05: Compatível com execução em LAN

### 9. Estrutura de Projeto Proposta

    pdf_toolkit/
      .venv/
      app.py
      services/
          splitter.py
          merger.py
          utils.py
      requirements.txt
      README.md
    

### 10. Dependências

- streamlit
- pypdf


### 11. Riscos

- PDFs protegidos por senha
- Permissão de escrita no diretório destino
- Arquivos muito grandes (uso de memória)
- Mitigação:
- Tratamento de exceções
- Feedback claro ao usuário

### 12. Critérios de Aceite

Usuário consegue dividir PDF de 100 páginas
Usuário consegue extrair intervalo 10-20
Usuário consegue mesclar 3 PDFs
Usuário consegue dividir PDF de 100 páginas
Usuário consegue extrair intervalo 10-20
Usuário consegue mesclar 3 PDFs
Interface funciona em desktop e celular

