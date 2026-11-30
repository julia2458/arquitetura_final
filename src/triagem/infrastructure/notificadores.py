import logging

from triagem.domain.atendimento import Atendimento
from triagem.domain.ports import ObservadorDeAtendimento

logger = logging.getLogger("triagem.notificacoes")


class NotificadorLogEstruturado(ObservadorDeAtendimento):
    """Observer concreto: registra, em log estruturado, toda mudança de estado
    do atendimento — é o que a equipe do setor consome (ADR-0004 detalha como)."""

    def notificar(self, atendimento: Atendimento) -> None:
        logger.info(
            "mudanca_estado_atendimento",
            extra={
                "contexto": {
                    "atendimento_id": atendimento.id,
                    "paciente": atendimento.paciente.nome,
                    "estado": atendimento.estado,
                    "prioridade": atendimento.prioridade.name if atendimento.prioridade else None,
                }
            },
        )
