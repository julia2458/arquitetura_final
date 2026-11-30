from collections import Counter

from triagem.domain.atendimento import Atendimento
from triagem.domain.ports import ObservadorDeAtendimento


class ColetorDeMetricas(ObservadorDeAtendimento):
    """Observer concreto: conta transições de estado para expor em /metrics."""

    def __init__(self) -> None:
        self._contagem_por_estado: Counter[str] = Counter()

    def notificar(self, atendimento: Atendimento) -> None:
        self._contagem_por_estado[atendimento.estado] += 1

    @property
    def snapshot(self) -> dict[str, int]:
        return dict(self._contagem_por_estado)
