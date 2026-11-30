# 3. Arquitetura

## Plano macro

O sistema é um **monolito modular** — um único processo FastAPI, com módulos internos isolados por
responsabilidade. Ver [ADR-0001](../adrs/0001-estilo-arquitetural-monolito-modular.md) para a
justificativa completa (quando adotar monolito modular, quando evitar microsserviços/eventos para
este escopo, e o custo real de cada alternativa).

Dois estilos considerados e descartados: microsserviços e arquitetura orientada a eventos/
serverless — ambos detalhados no ADR-0001, com o motivo do descarte.

## Plano interno

O código é organizado em quatro camadas (ver
[ADR-0002](../adrs/0002-organizacao-interna-em-camadas.md)):

```
src/triagem/
├── domain/           # entidades, regras de negócio, ports (interfaces)
├── application/       # casos de uso que orquestram o domínio
├── infrastructure/     # implementações concretas dos ports
└── interface/api/      # rotas FastAPI (adaptação HTTP)
```

Dois estilos considerados e descartados para a organização interna — MVC simples e Clean
Architecture completa — com o motivo do descarte de cada um, também no ADR-0002.

## Diagramas C4

### Nível 1 — Contexto

```mermaid
flowchart TB
    enfermeiro["Enfermeiro de triagem<br/>(ator)"]
    equipeSetor["Equipe do setor<br/>(emergência/consultório/observação)<br/>(ator)"]

    sistema["Sistema de Triagem<br/>de Pronto-Socorro"]

    enfermeiro -- "chamada HTTP: registra triagem,<br/>consulta fila priorizada" --> sistema
    sistema -- "fluxo: notificação de<br/>encaminhamento/mudança de prioridade" --> equipeSetor

    style sistema fill:#1f6feb,color:#fff
```

### Nível 2 — Containers

```mermaid
flowchart TB
    enfermeiro["Enfermeiro de triagem<br/>(ator)"]
    equipeSetor["Equipe do setor<br/>(ator)"]

    subgraph sistema["Sistema de Triagem de Pronto-Socorro (monolito modular)"]
        api["API HTTP<br/>(FastAPI / Python)"]
        armazenamento["Armazenamento de pacientes<br/>e atendimentos<br/>(repositório em memória)"]
    end

    enfermeiro -- "chamada HTTP (REST/JSON)" --> api
    api -- "chamada (in-process)" --> armazenamento
    api -- "fluxo: notificação de<br/>encaminhamento" --> equipeSetor

    style api fill:#1f6feb,color:#fff
    style armazenamento fill:#2ea043,color:#fff
```

### Nível 3 — Componentes

```mermaid
flowchart TB
    enfermeiro["Enfermeiro<br/>(ator)"]

    subgraph interface["interface/api"]
        router["Router de triagem<br/>(endpoints FastAPI)"]
    end

    subgraph application["application"]
        usecase["Casos de uso<br/>(registrar triagem,<br/>avançar atendimento)"]
    end

    subgraph domain["domain"]
        entidades["Entidades<br/>(Paciente, Atendimento)"]
        estrategia["Estratégias de<br/>classificação de risco"]
        estado["Máquina de estados<br/>do atendimento"]
    end

    subgraph infrastructure["infrastructure"]
        repo["Repositório em memória<br/>(implementa o Port de persistência)"]
        notificador["Notificadores<br/>(implementam o Port de notificação)"]
    end

    enfermeiro -- "chamada HTTP" --> router
    router -- "chamada" --> usecase
    usecase -- "chamada" --> entidades
    usecase -- "chamada" --> estrategia
    usecase -- "chamada" --> estado
    usecase -- "chamada (via Port/abstração)" --> repo
    usecase -- "evento (via Port/abstração)" --> notificador

    style domain fill:#2ea043,color:#fff
    style application fill:#1f6feb,color:#fff
    style infrastructure fill:#8957e5,color:#fff
```

Fontes reaproveitáveis destes três diagramas: `diagrams/c4-contexto.mmd`,
`diagrams/c4-containers.mmd`, `diagrams/c4-componentes.mmd`.

## Diagrama de sequência — fluxo central (registrar triagem)

```mermaid
sequenceDiagram
    actor Enfermeiro
    participant Router as Router (interface/api)
    participant UseCase as RegistrarTriagem (application)
    participant Estrategia as EstrategiaDeRisco (domain)
    participant Atendimento as Atendimento (domain, state)
    participant Repo as Repositório (infrastructure)
    participant Notificador as Notificador (infrastructure)
    participant Setor as Equipe do setor

    Enfermeiro->>Router: POST /triagens (sintomas, sinais vitais)
    Router->>UseCase: executar(dados da triagem)
    UseCase->>Estrategia: classificar(sinais vitais)
    Estrategia-->>UseCase: nível de prioridade
    UseCase->>Atendimento: iniciar_triagem(prioridade)
    Atendimento-->>UseCase: estado = TRIADO
    UseCase->>Repo: salvar(atendimento)
    UseCase->>Notificador: notificar(atendimento triado)
    Notificador-->>Setor: encaminhamento (prioridade, setor destino)
    UseCase-->>Router: atendimento criado
    Router-->>Enfermeiro: 201 Created
```

Fonte: `diagrams/sequencia-triagem.mmd`.

> Este fluxo ainda não está implementado em código — os casos de uso, estratégias de risco e
> máquina de estados chegam no próximo PR (`feat/dominio-triagem`), que vai linkar cada caixa deste
> diagrama ao trecho de código correspondente.
