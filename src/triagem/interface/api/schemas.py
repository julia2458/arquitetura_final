from pydantic import BaseModel

from triagem.domain.atendimento import Atendimento


class SinaisVitaisEntrada(BaseModel):
    frequencia_cardiaca: int
    pressao_sistolica: int
    saturacao_oxigenio: int
    nivel_dor: int
    consciente: bool


class TriagemEntrada(BaseModel):
    nome_paciente: str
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
