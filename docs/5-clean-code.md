# 5. Clean Code

Commit de referência:
[`c2c6c09`](https://github.com/julia2458/arquitetura_final/commit/c2c6c099ba0edbd01780779b7dcc42c14dba9b42).

## Nomes claros

[`domain/estados.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/estados.py)
usa nomes em português do domínio (`AguardandoTriagem`, `AguardandoAtendimento`, `EmAtendimento`,
`Encerrado`) em vez de nomes técnicos genéricos (`State1`, `StatusA`). Qualquer pessoa da equipe
clínica entende o nome de cada estado sem olhar o código.

## Funções pequenas, uma responsabilidade, poucos parâmetros

[`application/avancar_atendimento.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/application/avancar_atendimento.py)
— `AvancarAtendimento.executar` tem uma única responsabilidade (buscar, avançar, salvar) em 5
linhas, 1 parâmetro além de `self`. Nenhum método de caso de uso neste projeto passa de ~10 linhas
ou 3 parâmetros.

## Ausência de duplicação relevante

A conversão `Atendimento` (domínio) → `AtendimentoSaida` (resposta HTTP) existe em **um** lugar
só —
[`interface/api/schemas.py#L20-L29`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/interface/api/schemas.py#L20-L29),
no método de fábrica `AtendimentoSaida.a_partir_do_dominio` — os três routers (`triagens.py`,
`fila.py`, `atendimentos.py`) chamam esse método em vez de repetir a montagem do dicionário de
resposta.

## Baixo acoplamento e alta coesão

Já demonstrado em `docs/4-solid.md` (DIP) e `docs/6-gof.md` (Strategy/Observer): `domain` e
`application` não importam `fastapi` nem `infrastructure` — só `interface/api/dependencias.py`
conhece as duas pontas. Isso é o que permite os testes de domínio
(`tests/domain/`) e de aplicação (`tests/application/`) rodarem sem subir um servidor HTTP.

## Comentários só para explicar o porquê

[`domain/risco/manchester.py#L7-L8`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/risco/manchester.py#L7-L8):
o único comentário/docstring do módulo explica que a classificação é simplificada para fins
didáticos — uma informação que o código sozinho não mostra (o leitor poderia achar que é uma
implementação clínica completa). O resto do código não tem comentários explicando *o quê* ele faz,
porque os nomes já dizem.

## Tratamento de erro explícito

[`domain/excecoes.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/excecoes.py)
define exceções de domínio nomeadas (`TransicaoInvalida`, `AtendimentoNaoEncontrado`), capturadas
por handlers explícitos em
[`interface/api/main.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/interface/api/main.py)
e traduzidas para HTTP 404/409 — nenhum `except Exception` genérico escondendo o motivo real do
erro (coberto por `tests/interface/test_api_triagem.py::test_avancar_atendimento_inexistente_retorna_404`).

## Linter

Ferramenta: [`ruff`](https://docs.astral.sh/ruff/), regras ligadas em `pyproject.toml`
(`[tool.ruff.lint] select`): `E`, `F`, `I`, `UP`, `B`, `SIM`.

```bash
ruff check .          # lint
ruff format --check . # formatação
pytest                # suíte de testes (13 testes nesta PR)
```

O `main` passa sem erro — o workflow `.github/workflows/lint.yml` roda essas três checagens em
todo PR, e a branch `main` está protegida para exigir o check `ruff` verde antes do merge.
