from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import uuid4

from triagem.domain.estados import AguardandoTriagem, EstadoAtendimento
from triagem.domain.paciente import Paciente
from triagem.domain.ports import ObservadorDeAtendimento
from triagem.domain.prioridade import Prioridade
from triagem.domain.sinais_vitais import SinaisVitais


@dataclass
class Atendimento:
    paciente: Paciente
    sinais_vitais: SinaisVitais
    prioridade: Prioridade | None = None
    id: str = field(default_factory=lambda: str(uuid4()))
    criado_em: datetime = field(default_factory=lambda: datetime.now(UTC))
    _estado: EstadoAtendimento = field(default_factory=AguardandoTriagem, repr=False)
    _observadores: list[ObservadorDeAtendimento] = field(default_factory=list, repr=False)

    @property
    def estado(self) -> str:
        return self._estado.nome

    def adicionar_observador(self, observador: ObservadorDeAtendimento) -> None:
        self._observadores.append(observador)

    def triar(self, prioridade: Prioridade) -> None:
        self._estado.triar(self, prioridade)

    def avancar(self) -> None:
        self._estado.avancar(self)

    def _transicionar(self, novo_estado: EstadoAtendimento) -> None:
        self._estado = novo_estado
        self._notificar_observadores()

    def _notificar_observadores(self) -> None:
        for observador in self._observadores:
            observador.notificar(self)
