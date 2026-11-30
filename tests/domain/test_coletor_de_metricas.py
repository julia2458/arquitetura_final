from triagem.domain.atendimento import Atendimento
from triagem.domain.paciente import Paciente
from triagem.domain.prioridade import Prioridade
from triagem.domain.sinais_vitais import SinaisVitais
from triagem.infrastructure.metricas import ColetorDeMetricas


def test_coletor_conta_transicoes_por_estado() -> None:
    coletor = ColetorDeMetricas()
    paciente = Paciente(id="1", nome="Fulano")
    sinais = SinaisVitais(
        frequencia_cardiaca=80,
        pressao_sistolica=120,
        saturacao_oxigenio=98,
        nivel_dor=0,
        consciente=True,
    )
    atendimento = Atendimento(paciente=paciente, sinais_vitais=sinais)
    atendimento.adicionar_observador(coletor)

    atendimento.triar(Prioridade.VERDE)
    atendimento.avancar()

    assert coletor.snapshot == {"aguardando_atendimento": 1, "em_atendimento": 1}
