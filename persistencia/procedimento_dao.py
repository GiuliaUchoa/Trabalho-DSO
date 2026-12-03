from persistencia.dao import DAO
from entidade.procedimento import Procedimento


class ProcedimentoDAO(DAO):
    def __init__(self, caminho_arquivo: str = "dados/procedimentos.pkl"):
        super().__init__(caminho_arquivo)

    def __normalizar_chave(self, chave: str) -> str:
        return chave.strip().lower()

    def adicionar(self, procedimento: Procedimento) -> None:
        if (
            procedimento is not None
            and isinstance(procedimento, Procedimento)
            and isinstance(procedimento.nome, str)
            and procedimento.nome.strip()
        ):
            super().adicionar(self.__normalizar_chave(procedimento.nome), procedimento)

    def atualizar(self, procedimento: Procedimento) -> None:
        if (
            procedimento is not None
            and isinstance(procedimento, Procedimento)
            and isinstance(procedimento.nome, str)
            and procedimento.nome.strip()
        ):
            super().atualizar(self.__normalizar_chave(procedimento.nome), procedimento)

    def buscar(self, chave: str):
        if isinstance(chave, str) and chave.strip():
            return super().buscar(self.__normalizar_chave(chave))
        return None

    def remover(self, chave: str) -> None:
        if isinstance(chave, str) and chave.strip():
            super().remover(self.__normalizar_chave(chave))
