from triagem.application.consultar_fila import ConsultarFila
from triagem.application.registrar_triagem import RegistrarTriagem
from triagem.domain.paciente import Paciente
from triagem.domain.risco.manchester import ProtocoloManchester
from triagem.domain.sinais_vitais import SinaisVitais
from triagem.infrastructure.repositorio_memoria import RepositorioAtendimentosEmMemoria


def test_fila_vem_ordenada_por_prioridade() -> None:
    repositorio = RepositorioAtendimentosEmMemoria()
    registrar = RegistrarTriagem(ProtocoloManchester(), repositorio, observadores=[])
    consultar = ConsultarFila(repositorio)

    sinais_leve = SinaisVitais(
        frequencia_cardiaca=70,
        pressao_sistolica=120,
        saturacao_oxigenio=98,
        nivel_dor=0,
        consciente=True,
    )
    sinais_grave = SinaisVitais(
        frequencia_cardiaca=70,
        pressao_sistolica=120,
        saturacao_oxigenio=80,
        nivel_dor=0,
        consciente=True,
    )

    registrar.executar(Paciente(id="1", nome="Leve"), sinais_leve)
    registrar.executar(Paciente(id="2", nome="Grave"), sinais_grave)

    fila = consultar.executar()

    assert [atendimento.paciente.nome for atendimento in fila] == ["Grave", "Leve"]
