from fastapi import APIRouter, Depends

from triagem.application.consultar_fila import ConsultarFila
from triagem.interface.api.dependencias import obter_consultar_fila
from triagem.interface.api.schemas import AtendimentoSaida

router = APIRouter(prefix="/fila", tags=["fila"])


@router.get("", response_model=list[AtendimentoSaida])
def consultar_fila(
    caso_de_uso: ConsultarFila = Depends(obter_consultar_fila),
) -> list[AtendimentoSaida]:
    atendimentos = caso_de_uso.executar()
    return [AtendimentoSaida.a_partir_do_dominio(atendimento) for atendimento in atendimentos]
