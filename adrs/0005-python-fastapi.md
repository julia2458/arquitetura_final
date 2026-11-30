# 0005. Decisão livre: Python + FastAPI como linguagem e framework

- Status: aceito
- PR: #4 (`feat/observabilidade-e-adrs-restantes`)

## Contexto

O tema é livre e a linguagem/stack são livres (enunciado do trabalho). Precisávamos escolher algo
que o grupo conseguisse operar com confiança no prazo disponível, com um linter/formatador já
mapeado pelo enunciado (ruff, para Python).

## Decisão

Python 3.12 + FastAPI para a camada HTTP, Pydantic para validação de entrada/saída, `ruff` como
linter e formatador único (lint + format), `pytest` para testes.

## Alternativas consideradas

- **Node.js/TypeScript + Express** — descartada: exigiria configurar tipagem manualmente onde
  Python com Pydantic já valida e tipa a entrada de forma declarativa; o grupo tem mais prática em
  Python.
- **Java + Spring Boot** — descartada para este escopo: tempo de configuração inicial
  (Maven/Gradle, anotações, contêiner de injeção de dependência do Spring) alto para um trabalho de
  poucas semanas, quando o foco de avaliação é arquitetura/SOLID/GoF no código, não a robustez do
  framework.

## Consequências

**Positivas:**
- Pydantic faz a validação de entrada (`interface/api/schemas.py`) sem código extra de
  verificação manual.
- Um linter só (`ruff`) cobre lint e formatação, reduzindo configuração.
- FastAPI gera documentação OpenAPI automática (`/docs`), útil para qualquer pessoa explorar a API
  sem ler o código primeiro.

**Negativas:**
- Tipagem do Python é opcional/verificada só em tempo de execução pelo Pydantic nas bordas — erros
  de tipo dentro do domínio só aparecem em teste ou execução, não em tempo de compilação (mitigado
  por type hints + cobertura de testes, mas é um trade-off real frente a Java/TypeScript com
  checagem estática).
