# 2. Atributos de qualidade

Três atributos de qualidade (ISO/IEC 25010:2023) priorizados para este sistema, nesta ordem de
importância para o problema (ver `docs/1-contexto.md`).

## 1. Manutenibilidade (Maintainability)

**Por que ele, e não outro:** o protocolo de classificação de risco e a forma de notificar os
setores são exatamente o tipo de regra que muda com a experiência de uso real — se o sistema for
difícil de modificar, cada ajuste de protocolo vira risco de quebrar algo que já funcionava.

**Decisão de arquitetura que atende:** organização em camadas com Dependency Inversion
([ADR-0002](../adrs/0002-organizacao-interna-em-camadas.md)).

**Medida observável:** trocar a implementação de persistência (ADR-0003) ou adicionar um canal de
notificação (Observer, `docs/6-gof.md`) exige alterar **zero arquivos** em `domain/` ou
`application/` — só `infrastructure/` e o composition root
(`interface/api/dependencias.py`). É o que já aconteceu ao adicionar `ColetorDeMetricas` nesta
mesma PR.

## 2. Desempenho (Performance Efficiency)

**Por que ele, e não outro:** a fila de triagem precisa responder na hora — um enfermeiro não pode
esperar a API para saber a prioridade calculada.

**Decisão de arquitetura que atende:** repositório em memória, sem I/O de rede/disco no caminho
crítico ([ADR-0003](../adrs/0003-persistencia-em-memoria.md)).

**Medida observável:** tempo de resposta alvo de **até 100ms** para `POST /triagens` e
`GET /fila` em ambiente local (sem chamada a banco externo).

## 3. Portabilidade/operabilidade de implantação

**Por que ele, e não outro:** o sistema precisa ser fácil de subir tanto pelo grupo quanto por
quem avalia o trabalho, sem depender de infraestrutura externa.

**Decisão de arquitetura que atende:** monolito em um único container
([ADR-0001](../adrs/0001-estilo-arquitetural-monolito-modular.md) e
[ADR-0004](../adrs/0004-implantacao-container-unico.md)).

**Medida observável:** o sistema completo sobe com 2 comandos (`docker build` + `docker run`), sem
nenhuma dependência externa além do Docker.

## Trade-off assumido

Para ganhar **desempenho** e **portabilidade/simplicidade** (atributos 2 e 3), o grupo abriu mão
de **confiabilidade/durabilidade dos dados**: o repositório em memória (ADR-0003) perde todos os
atendimentos registrados a cada reinício do processo. Para um pronto-socorro real isso seria
inaceitável — aqui é um trade-off documentado e consciente, adequado ao escopo e ao prazo deste
trabalho, com o caminho de migração já desenhado (trocar só a implementação do port, sem tocar
domínio/aplicação).
