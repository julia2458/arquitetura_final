from enum import Enum


class Prioridade(Enum):
    """Ordem de valor crescente = urgência decrescente (0 é a mais urgente)."""

    VERMELHO = 0
    LARANJA = 1
    AMARELO = 2
    VERDE = 3
    AZUL = 4

    @property
    def descricao(self) -> str:
        return _DESCRICOES[self]


_DESCRICOES: dict[Prioridade, str] = {
    Prioridade.VERMELHO: "emergência — atendimento imediato",
    Prioridade.LARANJA: "muito urgente — até 10 minutos",
    Prioridade.AMARELO: "urgente — até 60 minutos",
    Prioridade.VERDE: "pouco urgente — até 120 minutos",
    Prioridade.AZUL: "não urgente — até 240 minutos",
}
