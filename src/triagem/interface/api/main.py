from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from triagem.domain.excecoes import AtendimentoNaoEncontrado, TransicaoInvalida
from triagem.infrastructure.logging_estruturado import configurar_logging
from triagem.interface.api.routers import atendimentos, fila, metricas, triagens

configurar_logging()

app = FastAPI(
    title="Triagem Pronto-Socorro",
    version="0.1.0",
    description="API de triagem e priorização de pacientes em pronto-socorro.",
)

app.include_router(triagens.router)
app.include_router(fila.router)
app.include_router(atendimentos.router)
app.include_router(metricas.router)


@app.exception_handler(AtendimentoNaoEncontrado)
def tratar_atendimento_nao_encontrado(_: Request, exc: AtendimentoNaoEncontrado) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(TransicaoInvalida)
def tratar_transicao_invalida(_: Request, exc: TransicaoInvalida) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": str(exc)})


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
