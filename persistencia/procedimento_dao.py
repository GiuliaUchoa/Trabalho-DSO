from persistencia.dao import DAO
from entidade.procedimento import Procedimento


class ProcedimentoDAO(DAO):
    def __init__(self, datasource: str = "dados/procedimentos.pkl"):
        super().__init__(datasource)

    def __normalizar_chave(self, key: str) -> str:
        return key.strip().lower()

    def add(self, procedimento: Procedimento) -> None:
        if (
            procedimento is not None
            and isinstance(procedimento, Procedimento)
            and isinstance(procedimento.nome, str)
            and procedimento.nome.strip()
        ):
            super().add(self.__normalizar_chave(procedimento.nome), procedimento)

    def update(self, procedimento: Procedimento) -> None:
        if (
            procedimento is not None
            and isinstance(procedimento, Procedimento)
            and isinstance(procedimento.nome, str)
            and procedimento.nome.strip()
        ):
            super().update(self.__normalizar_chave(procedimento.nome), procedimento)

    def get(self, key: str):
        if isinstance(key, str) and key.strip():
            return super().get(self.__normalizar_chave(key))
        return None

    def remove(self, key: str) -> None:
        if isinstance(key, str) and key.strip():
            super().remove(self.__normalizar_chave(key))
