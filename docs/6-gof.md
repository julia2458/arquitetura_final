# 6. Padrões GoF

Três padrões comportamentais, todos resolvendo um problema concreto do domínio de triagem. Commit
de referência:
[`c2c6c09`](https://github.com/julia2458/arquitetura_final/commit/c2c6c099ba0edbd01780779b7dcc42c14dba9b42).

## Strategy — classificação de risco

**Categoria:** comportamento.

**Problema concreto:** a forma de calcular a prioridade de um paciente (protocolo de risco) é uma
regra que muda com o tempo e pode variar por hospital/especialidade. Sem Strategy, `RegistrarTriagem`
teria um `if/elif` por protocolo, violando OCP toda vez que um novo protocolo surgisse.

**Código:**
[`domain/risco/estrategia.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/risco/estrategia.py)
(interface) e
[`domain/risco/manchester.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/risco/manchester.py)
(estratégia concreta).

```mermaid
classDiagram
    class EstrategiaClassificacaoRisco {
        <<abstract>>
        +classificar(sinais: SinaisVitais) Prioridade
    }
    class ProtocoloManchester {
        +classificar(sinais: SinaisVitais) Prioridade
    }
    class RegistrarTriagem {
        -estrategia: EstrategiaClassificacaoRisco
        +executar(paciente, sinais_vitais) Atendimento
    }

    EstrategiaClassificacaoRisco <|.. ProtocoloManchester
    RegistrarTriagem --> EstrategiaClassificacaoRisco : usa
```

**Benefício:** novo protocolo = nova classe, zero mudança em `RegistrarTriagem`.
**Custo:** uma camada de indireção a mais para quem só tem um protocolo — para este sistema, o
custo se paga porque o protocolo de risco é exatamente o tipo de regra que costuma mudar.

## State — ciclo de vida do atendimento

**Categoria:** comportamento.

**Problema concreto:** o atendimento passa por estados (aguardando triagem → aguardando
atendimento → em atendimento → encerrado) e nem toda transição é válida em todo estado (não se
pode "avançar" um atendimento que ainda não foi triado). Sem State, isso vira um emaranhado de
`if estado == "X" and ação == "Y"` espalhado pelos casos de uso.

**Código:**
[`domain/estados.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/estados.py)
e
[`domain/atendimento.py#L29-L37`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/atendimento.py#L29-L37).

```mermaid
classDiagram
    class Atendimento {
        -_estado: EstadoAtendimento
        +triar(prioridade)
        +avancar()
    }
    class EstadoAtendimento {
        <<abstract>>
        +triar(atendimento, prioridade)
        +avancar(atendimento)
    }
    class AguardandoTriagem
    class AguardandoAtendimento
    class EmAtendimento
    class Encerrado

    Atendimento --> EstadoAtendimento : delega para
    EstadoAtendimento <|-- AguardandoTriagem
    EstadoAtendimento <|-- AguardandoAtendimento
    EstadoAtendimento <|-- EmAtendimento
    EstadoAtendimento <|-- Encerrado

    AguardandoTriagem --> AguardandoAtendimento : triar()
    AguardandoAtendimento --> EmAtendimento : avancar()
    EmAtendimento --> Encerrado : avancar()
```

**Benefício:** cada estado só sabe reagir às ações que fazem sentido nele; uma transição inválida
vira uma exceção de domínio (`TransicaoInvalida`) em vez de um bug silencioso.
**Custo:** quatro classes pequenas em vez de uma string `"estado"` com `if`s — mais arquivos, mas
cada um trivial de entender isoladamente.

## Observer — notificação do setor

**Categoria:** comportamento.

**Problema concreto:** quando o atendimento muda de estado, um ou mais interessados (hoje: log
estruturado; no futuro: um serviço de notificação real) precisam ser avisados, sem que
`Atendimento` precise conhecer quem são esses interessados.

**Código:**
[`domain/ports.py#L19-L21`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/ports.py#L19-L21)
(interface do observador),
[`domain/atendimento.py#L26-L27`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/atendimento.py#L26-L27)
e
[`#L39-L41`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/atendimento.py#L39-L41)
(o `Atendimento` como *subject*), e
[`infrastructure/notificadores.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/infrastructure/notificadores.py)
(observador concreto).

```mermaid
classDiagram
    class Atendimento {
        -_observadores: list~ObservadorDeAtendimento~
        +adicionar_observador(observador)
        -_notificar_observadores()
    }
    class ObservadorDeAtendimento {
        <<abstract>>
        +notificar(atendimento)
    }
    class NotificadorLogEstruturado {
        +notificar(atendimento)
    }

    Atendimento --> ObservadorDeAtendimento : notifica *
    ObservadorDeAtendimento <|.. NotificadorLogEstruturado
```

**Benefício:** adicionar um segundo canal de notificação (ex.: e-mail) é só uma nova classe
registrada no composition root — `Atendimento` nunca muda.
**Custo:** o fluxo real de "o que acontece quando o estado muda" fica menos óbvio de seguir lendo
só `Atendimento` — é preciso saber que existem observadores. Mitigado por este documento e pelo
diagrama de sequência em `docs/3-arquitetura.md`.
