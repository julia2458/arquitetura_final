from uuid import uuid4

from fastapi import APIRouter, Depends

from triagem.application.registrar_triagem import RegistrarTriagem
from triagem.domain.paciente import Paciente
from triagem.domain.sinais_vitais import SinaisVitais
from triagem.interface.api.dependencias import obter_registrar_triagem
from triagem.interface.api.schemas import AtendimentoSaida, TriagemEntrada

router = APIRouter(prefix="/triagens", tags=["triagens"])


@router.post("", status_code=201, response_model=AtendimentoSaida)
def registrar_triagem(
    entrada: TriagemEntrada,
    caso_de_uso: RegistrarTriagem = Depends(obter_registrar_triagem),
) -> AtendimentoSaida:
    paciente = Paciente(id=str(uuid4()), nome=entrada.nome_paciente)
    sinais_vitais = SinaisVitais(**entrada.sinais_vitais.model_dump())

    atendimento = caso_de_uso.executar(paciente, sinais_vitais)

    return AtendimentoSaida.a_partir_do_dominio(atendimento)
