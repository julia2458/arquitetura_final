class TransicaoInvalida(Exception):
    pass


class AtendimentoNaoEncontrado(Exception):
    def __init__(self, atendimento_id: str) -> None:
        super().__init__(f"Atendimento não encontrado: {atendimento_id}")
        self.atendimento_id = atendimento_id
