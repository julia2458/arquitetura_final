from triagem.domain.atendimento import Atendimento
from triagem.domain.excecoes import AtendimentoNaoEncontrado
from triagem.domain.ports import RepositorioAtendimentos


class AvancarAtendimento:
    def __init__(self, repositorio: RepositorioAtendimentos) -> None:
        self._repositorio = repositorio

    def executar(self, atendimento_id: str) -> Atendimento:
        atendimento = self._repositorio.obter(atendimento_id)
        if atendimento is None:
            raise AtendimentoNaoEncontrado(atendimento_id)

        atendimento.avancar()
        self._repositorio.salvar(atendimento)
        return atendimento
