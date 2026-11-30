from dataclasses import dataclass


@dataclass(frozen=True)
class SinaisVitais:
    frequencia_cardiaca: int
    pressao_sistolica: int
    saturacao_oxigenio: int
    nivel_dor: int
    consciente: bool
