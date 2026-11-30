from fastapi import APIRouter, Depends

from triagem.application.avancar_atendimento import AvancarAtendimento
from triagem.interface.api.dependencias import obter_avancar_atendimento
from triagem.interface.api.schemas import AtendimentoSaida

router = APIRouter(prefix="/atendimentos", tags=["atendimentos"])


@router.post("/{atendimento_id}/avancar", response_model=AtendimentoSaida)
def avancar_atendimento(
    atendimento_id: str,
    caso_de_uso: AvancarAtendimento = Depends(obter_avancar_atendimento),
) -> AtendimentoSaida:
    atendimento = caso_de_uso.executar(atendimento_id)
    return AtendimentoSaida.a_partir_do_dominio(atendimento)
