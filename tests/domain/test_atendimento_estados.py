import pytest

from triagem.domain.atendimento import Atendimento
from triagem.domain.excecoes import TransicaoInvalida
from triagem.domain.paciente import Paciente
from triagem.domain.ports import ObservadorDeAtendimento
from triagem.domain.prioridade import Prioridade
from triagem.domain.sinais_vitais import SinaisVitais


class ObservadorEspiao(ObservadorDeAtendimento):
    def __init__(self) -> None:
        self.notificacoes: list[str] = []

    def notificar(self, atendimento: Atendimento) -> None:
        self.notificacoes.append(atendimento.estado)


def _novo_atendimento() -> Atendimento:
    paciente = Paciente(id="1", nome="Fulano")
    sinais = SinaisVitais(
        frequencia_cardiaca=80,
        pressao_sistolica=120,
        saturacao_oxigenio=98,
        nivel_dor=0,
        consciente=True,
    )
    return Atendimento(paciente=paciente, sinais_vitais=sinais)


def test_ciclo_de_vida_completo() -> None:
    atendimento = _novo_atendimento()
    assert atendimento.estado == "aguardando_triagem"

    atendimento.triar(Prioridade.AMARELO)
    assert atendimento.estado == "aguardando_atendimento"
    assert atendimento.prioridade == Prioridade.AMARELO

    atendimento.avancar()
    assert atendimento.estado == "em_atendimento"

    atendimento.avancar()
    assert atendimento.estado == "encerrado"


def test_nao_pode_avancar_antes_de_triar() -> None:
    atendimento = _novo_atendimento()
    espiao = ObservadorEspiao()
    atendimento.adicionar_observador(espiao)

    with pytest.raises(TransicaoInvalida):
        atendimento.avancar()

    assert atendimento.estado == "aguardando_triagem"
    assert espiao.notificacoes == []


def test_nao_pode_avancar_apos_encerrado() -> None:
    atendimento = _novo_atendimento()
    atendimento.triar(Prioridade.VERDE)
    atendimento.avancar()
    atendimento.avancar()

    with pytest.raises(TransicaoInvalida):
        atendimento.avancar()


def test_observador_e_notificado_a_cada_transicao() -> None:
    atendimento = _novo_atendimento()
    espiao = ObservadorEspiao()
    atendimento.adicionar_observador(espiao)

    atendimento.triar(Prioridade.VERDE)
    atendimento.avancar()

    assert espiao.notificacoes == ["aguardando_atendimento", "em_atendimento"]
