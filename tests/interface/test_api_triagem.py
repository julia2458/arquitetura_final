import pytest
from fastapi.testclient import TestClient

from triagem.interface.api.main import app

client = TestClient(app)


def _payload_sinais_vitais(**sobrescritas: object) -> dict:
    base = {
        "frequencia_cardiaca": 80,
        "pressao_sistolica": 120,
        "saturacao_oxigenio": 98,
        "nivel_dor": 0,
        "consciente": True,
    }
    base.update(sobrescritas)
    return base


def test_fluxo_completo_de_triagem() -> None:
    resposta = client.post(
        "/triagens",
        json={"nome_paciente": "Fulano", "sinais_vitais": _payload_sinais_vitais()},
    )
    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["estado"] == "aguardando_atendimento"
    atendimento_id = corpo["id"]

    resposta_fila = client.get("/fila")
    assert resposta_fila.status_code == 200
    assert any(item["id"] == atendimento_id for item in resposta_fila.json())

    resposta_avanco = client.post(f"/atendimentos/{atendimento_id}/avancar")
    assert resposta_avanco.status_code == 200
    assert resposta_avanco.json()["estado"] == "em_atendimento"


def test_avancar_atendimento_inexistente_retorna_404() -> None:
    resposta = client.post("/atendimentos/id-que-nao-existe/avancar")

    assert resposta.status_code == 404


def test_sinais_vitais_fora_da_faixa_retorna_422() -> None:
    resposta = client.post(
        "/triagens",
        json={
            "nome_paciente": "Fulano",
            "sinais_vitais": _payload_sinais_vitais(nivel_dor=500, saturacao_oxigenio=-10),
        },
    )

    assert resposta.status_code == 422


@pytest.mark.parametrize("nome_paciente", ["", " \t "])
def test_triagem_sem_nome_do_paciente_retorna_422(nome_paciente: str) -> None:
    resposta = client.post(
        "/triagens",
        json={"nome_paciente": nome_paciente, "sinais_vitais": _payload_sinais_vitais()},
    )

    assert resposta.status_code == 422
    assert resposta.json()["detail"][0]["loc"] == ["body", "nome_paciente"]


def test_atendimento_avanca_ate_encerramento() -> None:
    resposta = client.post(
        "/triagens",
        json={"nome_paciente": "Maria", "sinais_vitais": _payload_sinais_vitais()},
    )
    assert resposta.status_code == 201
    atendimento_id = resposta.json()["id"]

    resposta = client.post(f"/atendimentos/{atendimento_id}/avancar")
    assert resposta.status_code == 200
    assert resposta.json()["estado"] == "em_atendimento"

    resposta = client.post(f"/atendimentos/{atendimento_id}/avancar")
    assert resposta.status_code == 200
    assert resposta.json()["estado"] == "encerrado"


def test_atendimento_encerrado_nao_pode_avancar() -> None:
    resposta = client.post(
        "/triagens",
        json={"nome_paciente": "Ana", "sinais_vitais": _payload_sinais_vitais()},
    )
    assert resposta.status_code == 201
    atendimento_id = resposta.json()["id"]
    url = f"/atendimentos/{atendimento_id}/avancar"

    assert client.post(url).status_code == 200
    assert client.post(url).status_code == 200

    resposta = client.post(url)
    assert resposta.status_code == 409


def test_atendimento_encerrado_nao_aparece_na_fila() -> None:
    resposta = client.post(
        "/triagens",
        json={"nome_paciente": "Pedro", "sinais_vitais": _payload_sinais_vitais()},
    )
    assert resposta.status_code == 201
    atendimento_id = resposta.json()["id"]

    resposta_fila = client.get("/fila")
    assert resposta_fila.status_code == 200
    assert any(item["id"] == atendimento_id for item in resposta_fila.json())

    url = f"/atendimentos/{atendimento_id}/avancar"
    assert client.post(url).status_code == 200
    assert client.post(url).status_code == 200

    resposta_fila = client.get("/fila")
    assert resposta_fila.status_code == 200
    assert all(item["id"] != atendimento_id for item in resposta_fila.json())


def test_paciente_em_atendimento_permanece_na_fila() -> None:
    resposta = client.post(
        "/triagens",
        json={"nome_paciente": "Joao", "sinais_vitais": _payload_sinais_vitais()},
    )
    assert resposta.status_code == 201
    atendimento_id = resposta.json()["id"]

    resposta_fila = client.get("/fila")
    assert resposta_fila.status_code == 200
    assert any(item["id"] == atendimento_id for item in resposta_fila.json())

    resposta = client.post(f"/atendimentos/{atendimento_id}/avancar")
    assert resposta.status_code == 200
    assert resposta.json()["estado"] == "em_atendimento"

    resposta_fila = client.get("/fila")
    assert resposta_fila.status_code == 200
    assert any(item["id"] == atendimento_id for item in resposta_fila.json())


def test_transicao_invalida_nao_reinsere_atendimento_na_fila() -> None:
    resposta = client.post(
        "/triagens",
        json={"nome_paciente": "Lucas", "sinais_vitais": _payload_sinais_vitais()},
    )
    assert resposta.status_code == 201
    atendimento_id = resposta.json()["id"]
    url = f"/atendimentos/{atendimento_id}/avancar"

    assert client.post(url).status_code == 200
    assert client.post(url).status_code == 200
    assert client.post(url).status_code == 409

    resposta_fila = client.get("/fila")
    assert resposta_fila.status_code == 200
    assert all(item["id"] != atendimento_id for item in resposta_fila.json())
