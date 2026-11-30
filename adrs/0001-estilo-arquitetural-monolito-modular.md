# 0001. Estilo arquitetural: monolito modular

- Status: aceito
- PR: #2 (`docs/arquitetura-c4`)

## Contexto

O sistema de triagem de pronto-socorro tem um único fluxo de negócio central (classificar risco,
avançar o atendimento, notificar o setor), um grupo pequeno de desenvolvedores (5 pessoas) e um
prazo curto (poucas semanas). Precisamos escolher entre construir um monolito (em camadas ou
modular) ou um sistema distribuído (microsserviços, eventos, serverless).

## Decisão

Construir um **monolito modular**: um único processo/deploy (API FastAPI), mas com módulos
internos isolados por responsabilidade (`domain`, `application`, `infrastructure`,
`interface/api`), comunicando-se por interfaces (ports), não por chamadas diretas a detalhes de
implementação. Ver ADR-0002 para a organização interna.

## Alternativas consideradas

- **Microsserviços** (um serviço para triagem, outro para notificação, outro para pacientes) —
  descartada. "Quando evitar": equipe pequena, domínio ainda não estabilizado, sem necessidade de
  escalar partes do sistema de forma independente. O custo real (infraestrutura de rede, deploy
  distribuído, consistência entre serviços, observabilidade distribuída) não se paga para o
  volume e o prazo deste trabalho — seria complexidade acidental, não a serviço do problema.
- **Arquitetura orientada a eventos/serverless** (funções disparadas por fila de eventos de
  triagem) — descartada pelo mesmo motivo: o ganho de elasticidade e desacoplamento não se aplica
  a um sistema com um fluxo síncrono simples (enfermeiro registra, sistema responde na hora), e
  adicionaria um broker de mensageria sem necessidade real.

## Consequências

**Positivas:**
- Deploy e depuração simples (um processo só).
- Menor custo de infraestrutura e de curva de aprendizado para o grupo.
- Os módulos internos (ver ADR-0002) já isolam as responsabilidades, então uma eventual extração
  futura para serviços separados (se o sistema crescer) fica mais barata.

**Negativas:**
- Não escala partes do sistema de forma independente (ex.: não dá pra escalar só o serviço de
  notificação sob pico de carga).
- Um bug em um módulo pode, em tese, derrubar o processo inteiro (mitigado por testes e pela
  separação em camadas).
