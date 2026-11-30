from dataclasses import dataclass


@dataclass(frozen=True)
class Paciente:
    id: str
    nome: str
