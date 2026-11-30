# 0002. Organização interna: camadas (domain / application / infrastructure / interface)

- Status: aceito
- PR: #2 (`docs/arquitetura-c4`)

## Contexto

Dentro do monolito (ADR-0001), o código precisa de uma organização que separe a regra de negócio
(classificação de risco, ciclo de vida do atendimento) dos detalhes técnicos (FastAPI, repositório
em memória), para que SOLID (em especial DIP) e os padrões GoF (Strategy, State, Observer) tenham
onde morar sem acoplar regra de negócio a framework.

## Decisão

Organizar `src/triagem/` em quatro pacotes:
- `domain/` — entidades, regras de negócio, interfaces (ports) que a aplicação depende.
- `application/` — casos de uso que orquestram o domínio.
- `infrastructure/` — implementações concretas dos ports (repositório em memória, notificadores).
- `interface/api/` — adaptação de entrada (rotas FastAPI) que traduz HTTP para chamadas de caso de
  uso.

A dependência aponta sempre para dentro: `interface` depende de `application`, que depende de
`domain`; `infrastructure` implementa interfaces definidas em `domain`/`application`, mas
`domain`/`application` nunca importam `infrastructure` nem `interface` diretamente (Dependency
Inversion Principle).

## Alternativas consideradas

- **MVC simples** (um módulo de "models" com entidades e acesso a dados misturados, um módulo de
  rotas) — descartada: mistura regra de negócio com acesso a dados, dificultando trocar a forma de
  persistência (ADR-0003) sem tocar na regra de classificação de risco.
- **Clean Architecture completa** (camadas adicionais de entities/use-cases/interface-adapters/
  frameworks, com objetos de mapeamento dedicados entre cada camada) — descartada por ser
  complexidade desproporcional ao escopo deste trabalho: o ganho de isolamento extra não compensa
  a quantidade de classes de mapeamento que o grupo teria que manter em poucas semanas.

## Consequências

**Positivas:**
- Cada camada tem um motivo único para mudar (SRP a nível de pacote).
- Trocar o repositório em memória por um banco real, ou um notificador por e-mail/fila real, não
  exige mudar `domain`/`application` — só implementar o port.
- Facilita escrever testes do domínio sem subir a API.

**Negativas:**
- Mais arquivos/indireção do que colocar tudo em um único módulo — para um sistema deste tamanho,
  isso tem custo de navegação, mitigado pela pasta espelhar exatamente o diagrama de componentes
  (`diagrams/c4-componentes.mmd`).
