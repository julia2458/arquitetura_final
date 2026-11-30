from triagem.domain.prioridade import Prioridade
from triagem.domain.risco.manchester import ProtocoloManchester
from triagem.domain.sinais_vitais import SinaisVitais


def _sinais(**sobrescritas: object) -> SinaisVitais:
    base = {
        "frequencia_cardiaca": 80,
        "pressao_sistolica": 120,
        "saturacao_oxigenio": 98,
        "nivel_dor": 0,
        "consciente": True,
    }
    base.update(sobrescritas)
    return SinaisVitais(**base)  # type: ignore[arg-type]


def test_paciente_inconsciente_e_vermelho() -> None:
    estrategia = ProtocoloManchester()

    prioridade = estrategia.classificar(_sinais(consciente=False))

    assert prioridade == Prioridade.VERMELHO


def test_saturacao_baixa_e_vermelho() -> None:
    estrategia = ProtocoloManchester()

    prioridade = estrategia.classificar(_sinais(saturacao_oxigenio=85))

    assert prioridade == Prioridade.VERMELHO


def test_dor_alta_e_laranja() -> None:
    estrategia = ProtocoloManchester()

    prioridade = estrategia.classificar(_sinais(nivel_dor=9))

    assert prioridade == Prioridade.LARANJA


def test_sinais_normais_e_azul() -> None:
    estrategia = ProtocoloManchester()

    prioridade = estrategia.classificar(_sinais())

    assert prioridade == Prioridade.AZUL
