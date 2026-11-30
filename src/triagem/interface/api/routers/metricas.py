from fastapi import APIRouter, Depends

from triagem.interface.api.dependencias import obter_metricas

router = APIRouter(prefix="/metricas", tags=["observabilidade"])


@router.get("")
def consultar_metricas(metricas: dict[str, int] = Depends(obter_metricas)) -> dict[str, int]:
    return metricas
