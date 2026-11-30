# Triagem Pronto-Socorro

Sistema de triagem e priorização de pacientes em pronto-socorro: classifica o risco de cada
paciente por um protocolo de risco (ex.: Manchester), mantém o ciclo de vida do atendimento como
uma máquina de estados e notifica os setores responsáveis quando a prioridade ou o estado do
paciente muda.

Trabalho final da disciplina **Padrões e Arquitetura de Software** — PUC-Campinas, Sistemas de
Informação, 2026-2.

## Integrantes

| Nome | GitHub |
|---|---|
| Isabelly Letícia Horschuts | [@Horschutzisabelly](https://github.com/Horschutzisabelly) |
| Guilherme Silveira Alves | [@gulherme-alvesz](https://github.com/gulherme-alvesz) |
| Júlia Damária Lupi | [@julia2458](https://github.com/julia2458) |
| Marcos Junior | [@devMarcos12](https://github.com/devMarcos12) |
| Maysa Gabrielle Rodrigues de Melo | [@maysa-melo](https://github.com/maysa-melo) |

## Como instalar e rodar

Requer Python 3.12+.

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/macOS

pip install -e ".[dev]"
uvicorn triagem.interface.api.main:app --reload
```

A API sobe em `http://127.0.0.1:8000`. Verifique com:

```bash
curl http://127.0.0.1:8000/health
```

### Ou via Docker (ver ADR-0004)

```bash
docker build -t triagem .
docker run -p 8000:8000 triagem
```

### Lint e testes

```bash
ruff check .
ruff format --check .
pytest
```

## Mapa da documentação

- [`docs/1-contexto.md`](docs/1-contexto.md) — o problema, para quem, e o escopo.
- [`docs/2-qualidade.md`](docs/2-qualidade.md) — atributos de qualidade e trade-offs.
- [`docs/3-arquitetura.md`](docs/3-arquitetura.md) — estilo arquitetural, diagramas C4 e de sequência.
- [`docs/4-solid.md`](docs/4-solid.md) — os cinco princípios SOLID no código.
- [`docs/5-clean-code.md`](docs/5-clean-code.md) — práticas de Clean Code e linter.
- [`docs/6-gof.md`](docs/6-gof.md) — padrões de projeto (GoF) aplicados.
- [`docs/7-transversal.md`](docs/7-transversal.md) — padrão transversal aplicado.
- [`docs/8-conclusao.md`](docs/8-conclusao.md) — conclusão do grupo.
- [`adrs/`](adrs/) — registros de decisão de arquitetura (ADRs).
- [`diagrams/`](diagrams/) — fontes dos diagramas.
