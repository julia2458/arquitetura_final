from triagem.domain.atendimento import Atendimento
from triagem.domain.ports import RepositorioAtendimentos


class RepositorioAtendimentosEmMemoria(RepositorioAtendimentos):
    def __init__(self) -> None:
        self._atendimentos: dict[str, Atendimento] = {}

    def salvar(self, atendimento: Atendimento) -> None:
        self._atendimentos[atendimento.id] = atendimento

    def obter(self, atendimento_id: str) -> Atendimento | None:
        return self._atendimentos.get(atendimento_id)

    def listar_fila(self) -> list[Atendimento]:
        pendentes = [
            atendimento
            for atendimento in self._atendimentos.values()
            if atendimento.estado != "encerrado"
        ]
        return sorted(
            pendentes,
            key=lambda atendimento: (
                atendimento.prioridade.value if atendimento.prioridade else 99,
                atendimento.criado_em,
            ),
        )
