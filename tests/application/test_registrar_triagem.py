import pytest

from triagem.application.registrar_triagem import RegistrarTriagem
from triagem.domain.atendimento import Atendimento
from triagem.domain.paciente import Paciente
from triagem.domain.ports import ObservadorDeAtendimento
from triagem.domain.prioridade import Prioridade
from triagem.domain.risco.estrategia import EstrategiaClassificacaoRisco
from triagem.domain.risco.manchester import ProtocoloManchester
from triagem.domain.sinais_vitais import SinaisVitais
from triagem.infrastructure.repositorio_memoria import RepositorioAtendimentosEmMemoria


class ObservadorDeTeste(ObservadorDeAtendimento):
    def __init__(self) -> None:
        self.atendimentos_notificados: list[Atendimento] = []

    def notificar(self, atendimento: Atendimento) -> None:
        self.atendimentos_notificados.append(atendimento)


class ObservadorDeOrdem(ObservadorDeAtendimento):
    def __init__(self, nome: str, ordem: list[str]) -> None:
        self.nome = nome
        self.ordem = ordem

    def notificar(self, atendimento: Atendimento) -> None:
        self.ordem.append(self.nome)


def test_registrar_triagem_classifica_e_salva() -> None:
    repositorio = RepositorioAtendimentosEmMemoria()
    caso_de_uso = RegistrarTriagem(ProtocoloManchester(), repositorio, observadores=[])

    paciente = Paciente(id="1", nome="Fulano")
    sinais = SinaisVitais(
        frequencia_cardiaca=130,
        pressao_sistolica=120,
        saturacao_oxigenio=98,
        nivel_dor=0,
        consciente=True,
    )

    atendimento = caso_de_uso.executar(paciente, sinais)

    assert atendimento.estado == "aguardando_atendimento"
    assert repositorio.obter(atendimento.id) is atendimento


def test_registrar_triagem_notifica_observador_apos_classificar() -> None:
    observador = ObservadorDeTeste()
    repositorio = RepositorioAtendimentosEmMemoria()
    caso_de_uso = RegistrarTriagem(
        ProtocoloManchester(), repositorio, [observador]
    )
    paciente = Paciente(id="1", nome="Fulano")
    sinais = SinaisVitais(
        frequencia_cardiaca=130,
        pressao_sistolica=120,
        saturacao_oxigenio=98,
        nivel_dor=0,
        consciente=True,
    )

    atendimento = caso_de_uso.executar(paciente, sinais)

    assert len(observador.atendimentos_notificados) == 1
    atendimento_notificado = observador.atendimentos_notificados[0]
    assert atendimento_notificado is atendimento
    assert atendimento_notificado.prioridade is Prioridade.LARANJA
    assert atendimento_notificado.estado == "aguardando_atendimento"
    assert atendimento_notificado.paciente.nome == paciente.nome
    assert atendimento_notificado.sinais_vitais == sinais
    assert repositorio.obter(atendimento.id) is atendimento_notificado


def test_registrar_triagem_notifica_todos_os_observadores() -> None:
    primeiro_observador = ObservadorDeTeste()
    segundo_observador = ObservadorDeTeste()
    caso_de_uso = RegistrarTriagem(
        ProtocoloManchester(),
        RepositorioAtendimentosEmMemoria(),
        [primeiro_observador, segundo_observador],
    )
    paciente = Paciente(id="1", nome="Fulano")
    sinais = SinaisVitais(
        frequencia_cardiaca=80,
        pressao_sistolica=120,
        saturacao_oxigenio=98,
        nivel_dor=2,
        consciente=True,
    )

    atendimento = caso_de_uso.executar(paciente, sinais)

    assert primeiro_observador.atendimentos_notificados == [atendimento]
    assert segundo_observador.atendimentos_notificados == [atendimento]


def test_registrar_triagem_notifica_na_ordem_de_inscricao() -> None:
    ordem: list[str] = []
    primeiro_observador = ObservadorDeOrdem("primeiro", ordem)
    segundo_observador = ObservadorDeOrdem("segundo", ordem)
    caso_de_uso = RegistrarTriagem(
        ProtocoloManchester(),
        RepositorioAtendimentosEmMemoria(),
        [primeiro_observador, segundo_observador],
    )
    paciente = Paciente(id="1", nome="Fulano")
    sinais = SinaisVitais(
        frequencia_cardiaca=80,
        pressao_sistolica=120,
        saturacao_oxigenio=98,
        nivel_dor=2,
        consciente=True,
    )

    caso_de_uso.executar(paciente, sinais)

    assert ordem == ["primeiro", "segundo"]


@pytest.mark.parametrize(
    ("frequencia_cardiaca", "nivel_dor", "consciente", "saturacao", "prioridade_esperada"),
    [
        (80, 0, False, 98, Prioridade.VERMELHO),
        (130, 0, True, 98, Prioridade.LARANJA),
        (110, 0, True, 98, Prioridade.AMARELO),
        (80, 2, True, 98, Prioridade.VERDE),
        (80, 0, True, 98, Prioridade.AZUL),
    ],
)
def test_observador_recebe_prioridade_classificada(
    frequencia_cardiaca: int,
    nivel_dor: int,
    consciente: bool,
    saturacao: int,
    prioridade_esperada: Prioridade,
) -> None:
    observador = ObservadorDeTeste()
    caso_de_uso = RegistrarTriagem(
        ProtocoloManchester(), RepositorioAtendimentosEmMemoria(), [observador]
    )
    paciente = Paciente(id="1", nome="Fulano")
    sinais = SinaisVitais(
        frequencia_cardiaca=frequencia_cardiaca,
        pressao_sistolica=120,
        saturacao_oxigenio=saturacao,
        nivel_dor=nivel_dor,
        consciente=consciente,
    )

    caso_de_uso.executar(paciente, sinais)

    assert len(observador.atendimentos_notificados) == 1
    assert observador.atendimentos_notificados[0].prioridade is prioridade_esperada


def test_falha_na_classificacao_nao_notifica_observadores() -> None:
    class EstrategiaQueFalha(EstrategiaClassificacaoRisco):
        def classificar(self, sinais: SinaisVitais) -> Prioridade:
            raise ValueError("falha na classificação")

    observador = ObservadorDeTeste()
    repositorio = RepositorioAtendimentosEmMemoria()
    caso_de_uso = RegistrarTriagem(EstrategiaQueFalha(), repositorio, [observador])
    paciente = Paciente(id="1", nome="Fulano")
    sinais = SinaisVitais(
        frequencia_cardiaca=80,
        pressao_sistolica=120,
        saturacao_oxigenio=98,
        nivel_dor=2,
        consciente=True,
    )

    with pytest.raises(ValueError, match="falha na classificação"):
        caso_de_uso.executar(paciente, sinais)

    assert observador.atendimentos_notificados == []
    assert repositorio.listar_fila() == []
