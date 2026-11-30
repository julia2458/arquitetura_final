from triagem.domain.atendimento import Atendimento
from triagem.domain.paciente import Paciente
from triagem.domain.ports import ObservadorDeAtendimento, RepositorioAtendimentos
from triagem.domain.risco.estrategia import EstrategiaClassificacaoRisco
from triagem.domain.sinais_vitais import SinaisVitais


class RegistrarTriagem:
    def __init__(
        self,
        estrategia: EstrategiaClassificacaoRisco,
        repositorio: RepositorioAtendimentos,
        observadores: list[ObservadorDeAtendimento],
    ) -> None:
        self._estrategia = estrategia
        self._repositorio = repositorio
        self._observadores = observadores

    def executar(self, paciente: Paciente, sinais_vitais: SinaisVitais) -> Atendimento:
        atendimento = Atendimento(paciente=paciente, sinais_vitais=sinais_vitais)
        for observador in self._observadores:
            atendimento.adicionar_observador(observador)

        prioridade = self._estrategia.classificar(sinais_vitais)
        atendimento.triar(prioridade)

        self._repositorio.salvar(atendimento)
        return atendimento
