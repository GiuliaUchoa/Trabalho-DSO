from persistencia.dao import DAO
from entidade.atendimento import Atendimento


class AtendimentoDAO(DAO):
    def __init__(self, datasource: str = "dados/atendimentos.pkl"):
        super().__init__(datasource)

    def __chave_valida(self, key) -> bool:
        return isinstance(key, int) and not isinstance(key, bool)

    def add(self, atendimento: Atendimento) -> None:
        if (
            atendimento is not None
            and isinstance(atendimento, Atendimento)
            and self.__chave_valida(atendimento.id_atendimento)
        ):
            super().add(atendimento.id_atendimento, atendimento)

    def update(self, atendimento: Atendimento) -> None:
        if (
            atendimento is not None
            and isinstance(atendimento, Atendimento)
            and self.__chave_valida(atendimento.id_atendimento)
        ):
            super().update(atendimento.id_atendimento, atendimento)

    def get(self, key: int):
        if self.__chave_valida(key):
            return super().get(key)
        return None

    def remove(self, key: int) -> None:
        if self.__chave_valida(key):
            super().remove(key)
