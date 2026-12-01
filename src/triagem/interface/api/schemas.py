from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints

from triagem.domain.atendimento import Atendimento


class SinaisVitaisEntrada(BaseModel):
    frequencia_cardiaca: int = Field(gt=0, le=300, description="batimentos por minuto")
    pressao_sistolica: int = Field(gt=0, le=300, description="mmHg")
    saturacao_oxigenio: int = Field(ge=0, le=100, description="percentual de SpO2")
    nivel_dor: int = Field(ge=0, le=10, description="escala de dor de 0 a 10")
    consciente: bool


class TriagemEntrada(BaseModel):
    nome_paciente: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    sinais_vitais: SinaisVitaisEntrada


class AtendimentoSaida(BaseModel):
    id: str
    paciente: str
    estado: str
    prioridade: str | None
    descricao_prioridade: str | None

    @classmethod
    def a_partir_do_dominio(cls, atendimento: Atendimento) -> "AtendimentoSaida":
        return cls(
            id=atendimento.id,
            paciente=atendimento.paciente.nome,
            estado=atendimento.estado,
            prioridade=atendimento.prioridade.name if atendimento.prioridade else None,
            descricao_prioridade=(
                atendimento.prioridade.descricao if atendimento.prioridade else None
            ),
        )
