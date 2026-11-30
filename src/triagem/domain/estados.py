from abc import ABC
from typing import TYPE_CHECKING

from triagem.domain.excecoes import TransicaoInvalida
from triagem.domain.prioridade import Prioridade

if TYPE_CHECKING:
    from triagem.domain.atendimento import Atendimento


class EstadoAtendimento(ABC):
    nome: str

    def triar(self, atendimento: "Atendimento", prioridade: Prioridade) -> None:
        raise TransicaoInvalida(f"Não é possível triar um atendimento em '{self.nome}'")

    def avancar(self, atendimento: "Atendimento") -> None:
        raise TransicaoInvalida(f"Não é possível avançar um atendimento em '{self.nome}'")


class AguardandoTriagem(EstadoAtendimento):
    nome = "aguardando_triagem"

    def triar(self, atendimento: "Atendimento", prioridade: Prioridade) -> None:
        atendimento.prioridade = prioridade
        atendimento._transicionar(AguardandoAtendimento())


class AguardandoAtendimento(EstadoAtendimento):
    nome = "aguardando_atendimento"

    def avancar(self, atendimento: "Atendimento") -> None:
        atendimento._transicionar(EmAtendimento())


class EmAtendimento(EstadoAtendimento):
    nome = "em_atendimento"

    def avancar(self, atendimento: "Atendimento") -> None:
        atendimento._transicionar(Encerrado())


class Encerrado(EstadoAtendimento):
    nome = "encerrado"
