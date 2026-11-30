from fastapi import FastAPI

app = FastAPI(
    title="Triagem Pronto-Socorro",
    version="0.1.0",
    description="API de triagem e priorização de pacientes em pronto-socorro.",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
