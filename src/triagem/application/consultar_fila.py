from triagem.domain.atendimento import Atendimento
from triagem.domain.ports import RepositorioAtendimentos


class ConsultarFila:
    def __init__(self, repositorio: RepositorioAtendimentos) -> None:
        self._repositorio = repositorio

    def executar(self) -> list[Atendimento]:
        return self._repositorio.listar_fila()
