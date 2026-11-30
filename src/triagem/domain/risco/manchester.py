from triagem.domain.prioridade import Prioridade
from triagem.domain.risco.estrategia import EstrategiaClassificacaoRisco
from triagem.domain.sinais_vitais import SinaisVitais


class ProtocoloManchester(EstrategiaClassificacaoRisco):
    """Versão simplificada do protocolo de Manchester, para fins didáticos —
    não substitui critério clínico real."""

    def classificar(self, sinais: SinaisVitais) -> Prioridade:
        if not sinais.consciente or sinais.saturacao_oxigenio < 90:
            return Prioridade.VERMELHO
        if (
            sinais.frequencia_cardiaca > 120
            or sinais.pressao_sistolica < 90
            or sinais.nivel_dor >= 8
        ):
            return Prioridade.LARANJA
        if sinais.nivel_dor >= 5 or sinais.frequencia_cardiaca > 100:
            return Prioridade.AMARELO
        if sinais.nivel_dor >= 2:
            return Prioridade.VERDE
        return Prioridade.AZUL
