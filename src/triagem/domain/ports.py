from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from triagem.domain.atendimento import Atendimento


class RepositorioAtendimentos(ABC):
    @abstractmethod
    def salvar(self, atendimento: "Atendimento") -> None: ...

    @abstractmethod
    def obter(self, atendimento_id: str) -> "Atendimento | None": ...

    @abstractmethod
    def listar_fila(self) -> list["Atendimento"]: ...


class ObservadorDeAtendimento(ABC):
    @abstractmethod
    def notificar(self, atendimento: "Atendimento") -> None: ...
