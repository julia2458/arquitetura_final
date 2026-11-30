# 7. Padrão transversal: observabilidade

Padrão escolhido: **observabilidade** (logs estruturados, métricas, health check — seção 18.5 do
livro da disciplina).

## Onde está no código

Commit de referência:
[`2229a2f`](https://github.com/julia2458/arquitetura_final/commit/2229a2f06ff74851bc3b8afdf334f656abf5db9f).

- **Logs estruturados:**
  [`infrastructure/logging_estruturado.py`](https://github.com/julia2458/arquitetura_final/blob/2229a2f06ff74851bc3b8afdf334f656abf5db9f/src/triagem/infrastructure/logging_estruturado.py)
  formata cada linha de log como um objeto JSON (timestamp, nível, logger, mensagem e contexto
  estruturado), em vez de texto solto. Quem consome esse log é
  [`infrastructure/notificadores.py`](https://github.com/julia2458/arquitetura_final/blob/2229a2f06ff74851bc3b8afdf334f656abf5db9f/src/triagem/infrastructure/notificadores.py)
  (`NotificadorLogEstruturado`), que registra `atendimento_id`, `paciente`, `estado` e `prioridade`
  a cada transição.
- **Métricas:**
  [`infrastructure/metricas.py`](https://github.com/julia2458/arquitetura_final/blob/2229a2f06ff74851bc3b8afdf334f656abf5db9f/src/triagem/infrastructure/metricas.py)
  (`ColetorDeMetricas`) conta quantos atendimentos passaram por cada estado, exposto em
  `GET /metricas`
  ([`interface/api/routers/metricas.py`](https://github.com/julia2458/arquitetura_final/blob/2229a2f06ff74851bc3b8afdf334f656abf5db9f/src/triagem/interface/api/routers/metricas.py)).
- **Health check:** `GET /health`
  ([`interface/api/main.py`](https://github.com/julia2458/arquitetura_final/blob/2229a2f06ff74851bc3b8afdf334f656abf5db9f/src/triagem/interface/api/main.py)).

## Por que este sistema precisa dele

Em um pronto-socorro, uma falha silenciosa na triagem é inaceitável — alguém precisa saber, sem
abrir o código, (a) se o sistema está de pé (`/health`), (b) quantos atendimentos estão passando
por cada estado agora (`/metricas`, útil para notar um gargalo — por exemplo, muita gente parada
em `aguardando_atendimento`), e (c) o que aconteceu com um atendimento específico, via log
estruturado pesquisável por `atendimento_id`.

## Como isso reaproveita o Observer (docs/6-gof.md)

`ColetorDeMetricas` e `NotificadorLogEstruturado` são dois observadores diferentes do mesmo
`Atendimento` — a prova prática de que o Observer (GoF) é o que torna a observabilidade barata de
estender aqui: adicionar métricas não exigiu nenhuma mudança em `domain/atendimento.py`, só uma
nova classe registrada no composition root.
