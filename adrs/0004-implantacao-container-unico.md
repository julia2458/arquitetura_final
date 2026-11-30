# 0004. Implantação: container único

- Status: aceito
- PR: #4 (`feat/observabilidade-e-adrs-restantes`)

## Contexto

Precisamos de uma forma simples e reproduzível de rodar o sistema fora da máquina de quem
desenvolve, consistente com o monolito modular decidido no ADR-0001.

## Decisão

Empacotar o sistema como uma única imagem Docker (`Dockerfile`, na raiz do repositório), rodando
`uvicorn` e expondo a porta 8000. `docker build -t triagem . && docker run -p 8000:8000 triagem`
sobe o sistema completo.

## Alternativas consideradas

- **PaaS gerenciado específico** (ex.: configuração amarrada a um provedor) — descartada: criaria
  dependência de uma plataforma externa só para rodar um trabalho acadêmico avaliado localmente a
  partir do repositório, sem ganho real.
- **Kubernetes/orquestração** — descartada: um único container, sem necessidade de escalonamento
  horizontal, replicação ou service mesh — complexidade desproporcional ao ADR-0001 (monolito,
  equipe pequena, prazo curto).

## Consequências

**Positivas:**
- Qualquer integrante (ou o professor) sobe o sistema com dois comandos, sem instalar Python
  localmente.
- Imagem reproduz o mesmo ambiente em qualquer máquina.

**Negativas:**
- Nenhuma estratégia de alta disponibilidade (um container caiu, o sistema caiu) — aceitável dado
  o escopo (ADR-0001) e o trade-off já assumido em ADR-0003 (dados em memória, que de qualquer
  forma não sobreviveriam a uma reinicialização).

> Validação: `docker build -t triagem .` e `docker run -p 8000:8000 triagem` foram executados antes
> da entrega — o build completa em ~27s, o `/health` responde `{"status": "ok"}` e o fluxo completo
> de `POST /triagens` funciona dentro do container.
