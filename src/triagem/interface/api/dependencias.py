from triagem.application.avancar_atendimento import AvancarAtendimento
from triagem.application.consultar_fila import ConsultarFila
from triagem.application.registrar_triagem import RegistrarTriagem
from triagem.domain.ports import ObservadorDeAtendimento
from triagem.domain.risco.estrategia import EstrategiaClassificacaoRisco
from triagem.domain.risco.manchester import ProtocoloManchester
from triagem.infrastructure.notificadores import NotificadorLogEstruturado
from triagem.infrastructure.repositorio_memoria import RepositorioAtendimentosEmMemoria

_repositorio = RepositorioAtendimentosEmMemoria()
_estrategia: EstrategiaClassificacaoRisco = ProtocoloManchester()
_observadores: list[ObservadorDeAtendimento] = [NotificadorLogEstruturado()]


def obter_registrar_triagem() -> RegistrarTriagem:
    return RegistrarTriagem(_estrategia, _repositorio, _observadores)


def obter_avancar_atendimento() -> AvancarAtendimento:
    return AvancarAtendimento(_repositorio)


def obter_consultar_fila() -> ConsultarFila:
    return ConsultarFila(_repositorio)
