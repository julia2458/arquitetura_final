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
— `AvancarAtendimento.executar` tem uma única responsabilidade (buscar, avançar, salvar) em 7
linhas de corpo, 1 parâmetro além de `self`. Nenhum método de caso de uso neste projeto passa de
~10 linhas ou 3 parâmetros.

## Ausência de duplicação relevante

A conversão `Atendimento` (domínio) → `AtendimentoSaida` (resposta HTTP) existe em **um** lugar
só —
[`interface/api/schemas.py#L26-L36`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/interface/api/schemas.py#L26-L36),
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

## Refatoração: removendo Primitive Obsession

Commit do fix:
[`2c09484`](https://github.com/julia2458/arquitetura_final/commit/2c0948495d3e95e5af1cf8cc2b0a4d21e5efb976).

Antes, [`SinaisVitaisEntrada`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/interface/api/schemas.py#L7-L11)
tratava `frequencia_cardiaca`, `saturacao_oxigenio` e `nivel_dor` como `int` puro, sem nenhuma
restrição — o tipo primitivo não carregava a faixa clínica que dá sentido ao dado (ex.:
`nivel_dor: 500` ou `saturacao_oxigenio: -10` passavam para `ProtocoloManchester` e geravam uma
classificação de risco sobre um valor sem sentido). É o *Primitive Obsession* do catálogo do
[Refactoring Guru](https://refactoring.guru/pt-br/smells/primitive-obsession): usar um tipo
primitivo onde o conceito de domínio exige uma restrição própria.

Depois, [`SinaisVitaisEntrada`](https://github.com/julia2458/arquitetura_final/blob/2c0948495d3e95e5af1cf8cc2b0a4d21e5efb976/src/triagem/interface/api/schemas.py#L7-L11)
usa `Field(ge=..., le=...)` do Pydantic em cada campo, movendo a validação da faixa clínica para a
fronteira de entrada: valor fora da faixa agora recusa a requisição com HTTP 422 em vez de seguir
para o domínio (coberto por
`tests/interface/test_api_triagem.py::test_sinais_vitais_fora_da_faixa_retorna_422`).

## Tratamento de erro explícito

[`domain/excecoes.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/excecoes.py)
define exceções de domínio nomeadas (`TransicaoInvalida`, `AtendimentoNaoEncontrado`), capturadas
por handlers explícitos em
[`interface/api/main.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/interface/api/main.py)
e traduzidas para HTTP 404/409 — nenhum `except Exception` genérico escondendo o motivo real do
erro (coberto por `tests/interface/test_api_triagem.py::test_avancar_atendimento_inexistente_retorna_404`).

O erro HTTP 409 também é coberto pelo teste
`tests/interface/test_api_triagem.py::test_atendimento_encerrado_nao_pode_avancar`,
que verifica a tentativa de avançar um atendimento já encerrado.

## Linter

Ferramenta: [`ruff`](https://docs.astral.sh/ruff/), regras ligadas em `pyproject.toml`
(`[tool.ruff.lint] select`): `E`, `F`, `I`, `UP`, `B`, `SIM`.

```bash
ruff check .          # lint
ruff format --check . # formatação
pytest                # suíte de testes
```

O `main` passa sem erro — o workflow `.github/workflows/lint.yml` roda essas três checagens em
todo PR, e a branch `main` está protegida para exigir o check `ruff` verde antes do merge.

Os testes cobrem: health check; classificação de risco do protocolo Manchester;
ciclo de vida do atendimento; notificação dos observadores; coleta de métricas;
registro de triagem; ordenação da fila por prioridade; e o fluxo HTTP da API.

Os testes da API também verificam o ciclo de vida completo do atendimento,
o retorno HTTP 409 em transições inválidas, a permanência de pacientes em
atendimento na fila, a remoção de atendimentos encerrados e a integridade
da fila após uma tentativa de transição inválida.
