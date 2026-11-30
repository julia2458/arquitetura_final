from abc import ABC, abstractmethod

from triagem.domain.prioridade import Prioridade
from triagem.domain.sinais_vitais import SinaisVitais


class EstrategiaClassificacaoRisco(ABC):
    @abstractmethod
    def classificar(self, sinais: SinaisVitais) -> Prioridade: ...
