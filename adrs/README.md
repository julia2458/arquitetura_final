# ADRs (Architecture Decision Records)

Cada decisão de arquitetura relevante vira um arquivo `NNNN-titulo-curto.md` nesta pasta, no
formato abaixo (livro da disciplina, capítulo 4). Um ADR aceito não é editado — se a decisão
muda, cria-se um novo ADR com status "substitui o ADR NNNN".

## Modelo

```markdown
# NNNN. Título curto

- Status: proposto | aceito | substituído por ADR-NNNN
- PR: #<número do PR que implementou a decisão>

## Contexto

Qual problema ou força levou a esta decisão.

## Decisão

O que foi decidido.

## Alternativas consideradas

- Alternativa A — motivo do descarte.
- Alternativa B — motivo do descarte.

## Consequências

**Positivas:**
- ...

**Negativas:**
- ...
```

## Cobertura exigida

Os ADRs deste repositório cobrem, no mínimo:
1. a estrutura geral (monolito vs. distribuído);
2. os dados;
3. a organização interna do código;
4. a implantação;
5. uma decisão livre.
