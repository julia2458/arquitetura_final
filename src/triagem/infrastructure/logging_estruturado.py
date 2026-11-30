import json
import logging
from datetime import UTC, datetime


class FormatadorJSON(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "timestamp": datetime.now(UTC).isoformat(),
            "nivel": record.levelname,
            "logger": record.name,
            "mensagem": record.getMessage(),
        }
        payload.update(getattr(record, "contexto", {}))
        return json.dumps(payload, ensure_ascii=False)


def configurar_logging(nivel: int = logging.INFO) -> None:
    handler = logging.StreamHandler()
    handler.setFormatter(FormatadorJSON())
    raiz = logging.getLogger()
    raiz.handlers = [handler]
    raiz.setLevel(nivel)
