from persistencia.dao import DAO
from entidade.atendimento import Atendimento


class AtendimentoDAO(DAO):
    def __init__(self, caminho_arquivo: str = "dados/atendimentos.pkl"):
        super().__init__(caminho_arquivo)

    def __chave_valida(self, chave) -> bool:
        return isinstance(chave, int) and not isinstance(chave, bool)

    def adicionar(self, atendimento: Atendimento) -> None:
        if (
            atendimento is not None
            and isinstance(atendimento, Atendimento)
            and self.__chave_valida(atendimento.id_atendimento)
        ):
            super().adicionar(atendimento.id_atendimento, atendimento)

    def atualizar(self, atendimento: Atendimento) -> None:
        if (
            atendimento is not None
            and isinstance(atendimento, Atendimento)
            and self.__chave_valida(atendimento.id_atendimento)
        ):
            super().atualizar(atendimento.id_atendimento, atendimento)

    def buscar(self, chave: int):
        if self.__chave_valida(chave):
            return super().buscar(chave)
        return None

    def remover(self, chave: int) -> None:
        if self.__chave_valida(chave):
            super().remover(chave)
