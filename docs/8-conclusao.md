# 8. Conclusão

## O que funcionou

Os três padrões GoF (`docs/6-gof.md`) resolveram problemas reais do domínio, não foram
encaixados à força: o protocolo de risco muda com frequência (Strategy), o atendimento tem
transições que precisam ser recusadas de forma explícita (State), e o log/métricas precisavam
reagir a mudanças de estado sem acoplar `Atendimento` a cada novo observador (Observer). A
separação em camadas `domain/application/infrastructure/interface` (ADR-0002) se provou útil na
prática, não só no papel: foi o que permitiu testar `RegistrarTriagem` e o protocolo Manchester sem
subir servidor HTTP nem banco de dados (`tests/domain/`, `tests/application/`), e o que deixou a
troca de persistência (ADR-0003, em memória) isolada em uma única classe.

O CI com `ruff` (lint + formatação) pegou problemas antes do merge em todos os PRs, e as ADRs
obrigaram a decisão de arquitetura a ficar escrita em vez de só na cabeça de quem programou — o que
se confirmou útil nesta própria conclusão, ao reconstruir por que o diagrama de containers mudou
(ADR-0001 + PR #5).

## O que não funcionou

O ponto mais sério, na primeira fase do trabalho: **todos os commits de código vieram de uma única
pessoa, concentrados em um intervalo de poucas horas em um único dia** (PRs #1 a #8). Os demais
integrantes só aprovaram pull requests, sem abrir PR próprio nem commitar código — o que vai contra
o que o trabalho pede explicitamente (commits distribuídos ao longo do desenvolvimento, com todos
os integrantes abrindo e revisando PRs). Isso só foi corrigido depois, nos PRs #9 a #12, quando
Marcos, Maysa, Guilherme e Isabelly cada um abriu o próprio PR (testes de estado/observer e a
validação de nome vazio do paciente) e revisou o de outro colega — mas só porque percebemos o
problema a tempo de agir, e não porque o plano original já previa essa distribuição.

O fluxo de PRs também teve uma falha estrutural: os PRs #2 a #5 mergearam cada um na branch do PR
anterior (uma pilha), em vez de na `main` — o que deixou a `main` incompleta até percebermos o
problema e abrirmos um PR de consolidação (#6) especificamente para isso. Também descobrimos, no
meio do processo, que a aprovação do PR #5 (como a dos demais) só passou a contar para a regra de
proteção da branch depois de adicionarmos o aprovador como colaborador com permissão de escrita no
repositório — antes disso, o GitHub mostrava "Merging is blocked" mesmo com a revisão já feita.

O `Dockerfile` (ADR-0004) só foi validado com `docker build` perto do prazo final, não durante o
desenvolvimento da funcionalidade.

## O que faríamos diferente

Definir, antes do primeiro commit, se a estratégia seria PRs sempre direto na `main` ou uma cadeia
empilhada como a que usamos — e, escolhendo a segunda, deixar explícito no
`.github/pull_request_template.md` que o PR final da cadeia precisa mirar a `main`. Distribuir o
trabalho de forma que cada integrante efetivamente commitasse em seu próprio PR, ao longo de mais
de um dia, em vez de uma pessoa só concentrar a implementação e os demais apenas aprovarem.
Adicionar os colaboradores ao repositório com permissão de escrita antes de abrir o primeiro PR, não
depois de descobrir que as aprovações não contavam. E tratar `docker build` como parte do checklist
de todo PR que mexe em dependências, não como verificação de última hora.

## Referências

ABREU, Douglas Henrique Siqueira. **Estilos Arquiteturais de Software**: guia de consulta. 2026.

REFACTORING GURU. **Catálogo de code smells e de padrões de projeto**. Disponível em:
https://refactoring.guru/pt-br. Acesso em: 30 nov. 2026.

ASTRAL. **Ruff**: an extremely fast Python linter and code formatter. Disponível em:
https://docs.astral.sh/ruff/. Acesso em: 30 nov. 2026.

FASTAPI. **FastAPI documentation**. Disponível em: https://fastapi.tiangolo.com/. Acesso em: 30
nov. 2026.

PYDANTIC. **Pydantic documentation**. Disponível em: https://docs.pydantic.dev/. Acesso em: 30
nov. 2026.

MERMAID. **Mermaid documentation**. Disponível em: https://mermaid.js.org/. Acesso em: 30 nov.
2026.
