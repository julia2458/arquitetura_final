# 4. SOLID

Todos os links abaixo apontam para o commit
[`c2c6c09`](https://github.com/julia2458/arquitetura_final/commit/c2c6c099ba0edbd01780779b7dcc42c14dba9b42)
(PR #3, `feat/dominio-triagem`).

## S — Single Responsibility Principle

[`src/triagem/domain/risco/manchester.py#L6-L23`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/risco/manchester.py#L6-L23)

```python
class ProtocoloManchester(EstrategiaClassificacaoRisco):
    def classificar(self, sinais: SinaisVitais) -> Prioridade:
        ...
```

`ProtocoloManchester` tem um único motivo para mudar: a regra clínica de classificação. Ele não
sabe nada sobre como o atendimento é persistido, notificado ou exposto via HTTP — cada uma dessas
preocupações está em uma classe própria (`RepositorioAtendimentosEmMemoria`,
`NotificadorLogEstruturado`, os routers). **Efeito:** mudar a régua de classificação (por exemplo,
adotar uma variante do protocolo) nunca arrisca quebrar a API ou a persistência.

## O — Open/Closed Principle

[`src/triagem/domain/risco/estrategia.py#L7-L9`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/risco/estrategia.py#L7-L9)
e
[`src/triagem/application/registrar_triagem.py#L8-L17`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/application/registrar_triagem.py#L8-L17)

```python
class EstrategiaClassificacaoRisco(ABC):
    @abstractmethod
    def classificar(self, sinais: SinaisVitais) -> Prioridade: ...
```

```python
class RegistrarTriagem:
    def __init__(
        self,
        estrategia: EstrategiaClassificacaoRisco,
        ...
```

`RegistrarTriagem` depende da abstração `EstrategiaClassificacaoRisco`, não de
`ProtocoloManchester`. **Efeito:** para adicionar um segundo protocolo de triagem (ex.: um
específico para pediatria), basta criar uma nova subclasse — nenhuma linha de
`RegistrarTriagem` muda. Isso é o padrão Strategy (ver `docs/6-gof.md`) a serviço do OCP.

## L — Liskov Substitution Principle

[`src/triagem/domain/estados.py`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/estados.py)
e
[`src/triagem/domain/atendimento.py#L29-L33`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/atendimento.py#L29-L33)

```python
def triar(self, prioridade: Prioridade) -> None:
    self._estado.triar(self, prioridade)

def avancar(self) -> None:
    self._estado.avancar(self)
```

`Atendimento` chama `triar`/`avancar` em `self._estado` sem saber qual das quatro subclasses de
`EstadoAtendimento` está ali — qualquer uma pode substituir a base sem quebrar o chamador, porque
todas cumprem o mesmo contrato (inclusive as que não implementam uma transição herdam o
comportamento padrão de levantar `TransicaoInvalida`, em vez de falhar silenciosamente ou com um
erro diferente). **Efeito:** evita um `if isinstance(...)` gigante em `Atendimento` para decidir o
que fazer em cada estado.

## I — Interface Segregation Principle

[`src/triagem/domain/ports.py#L8-L21`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/domain/ports.py#L8-L21)

```python
class RepositorioAtendimentos(ABC):
    ...

class ObservadorDeAtendimento(ABC):
    @abstractmethod
    def notificar(self, atendimento: "Atendimento") -> None: ...
```

Em vez de uma interface única "de infraestrutura" com métodos de persistência e de notificação
misturados, há duas interfaces pequenas e focadas. **Efeito:** `NotificadorLogEstruturado`
implementa só `notificar` — não é forçado a implementar `salvar`/`obter`/`listar_fila` que não usa.

## D — Dependency Inversion Principle

[`src/triagem/application/registrar_triagem.py#L8-L17`](https://github.com/julia2458/arquitetura_final/blob/c2c6c099ba0edbd01780779b7dcc42c14dba9b42/src/triagem/application/registrar_triagem.py#L8-L17)

```python
def __init__(
    self,
    estrategia: EstrategiaClassificacaoRisco,
    repositorio: RepositorioAtendimentos,
    observadores: list[ObservadorDeAtendimento],
) -> None:
```

A camada `application` depende só de abstrações definidas em `domain` (ver ADR-0002). As
implementações concretas (`RepositorioAtendimentosEmMemoria`, `NotificadorLogEstruturado`) só são
montadas no composition root (`interface/api/dependencias.py`). **Efeito:** trocar o repositório em
memória por um banco real (ADR-0003) não toca em nenhuma linha de `RegistrarTriagem`,
`AvancarAtendimento` ou `ConsultarFila` — só troca o que é injetado.
