# 0003. Dados: repositório em memória atrás de um port

- Status: aceito
- PR: #4 (`feat/observabilidade-e-adrs-restantes`)

## Contexto

O sistema precisa guardar pacientes e atendimentos entre uma chamada HTTP e outra, pelo menos
enquanto o processo está de pé, para a fila de triagem funcionar. Precisamos decidir onde e como
esse dado mora, dado o prazo do trabalho e que o objetivo é demonstrar arquitetura/SOLID/GoF, não
construir um produto de produção.

## Decisão

Persistir em memória, atrás da interface `RepositorioAtendimentos` (`domain/ports.py`), implementada
por `RepositorioAtendimentosEmMemoria` (`infrastructure/repositorio_memoria.py`). A camada
`application` só conhece a interface (ver ADR-0002 e DIP em `docs/4-solid.md`).

## Alternativas consideradas

- **SQLite/Postgres desde já** — descartada para este momento: adicionaria migrations, um ORM ou
  SQL cru, e gestão de conexão — complexidade de infraestrutura que não muda a nota em
  SOLID/Clean Code/GoF e consome tempo do prazo curto do grupo.
- **Banco NoSQL (ex.: MongoDB)** — descartada: os dados são bem estruturados (entidades com campos
  fixos), não há necessidade de schema flexível; um NoSQL aqui seria escolha de ferramenta sem
  problema que a justifique.

## Consequências

**Positivas:**
- Zero infraestrutura extra para rodar ou testar o projeto (`pip install` + `uvicorn` bastam, como
  o README descreve).
- Testes de domínio e aplicação rodam em milissegundos, sem mocks de banco.
- Trocar para um banco real no futuro é uma implementação nova de `RepositorioAtendimentos` — não
  toca em `domain`/`application` (ver docs/4-solid.md, princípio D).

**Negativas:**
- **Os dados são perdidos a cada reinício do processo** — inaceitável para um pronto-socorro real,
  mas um trade-off assumido conscientemente para o escopo deste trabalho (ver `docs/2-qualidade.md`,
  trade-off de confiabilidade/durabilidade em troca de simplicidade e desempenho).
- Não escala horizontalmente (cada réplica do processo teria sua própria memória) — consistente com
  a decisão de monolito único do ADR-0001.
