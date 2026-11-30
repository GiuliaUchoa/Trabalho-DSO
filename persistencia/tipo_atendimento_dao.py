from persistencia.dao import DAO
from entidade.tipo_atendimento import TipoAtendimento


class TipoAtendimentoDAO(DAO):
    def __init__(self, datasource: str = "dados/tipos_atendimento.pkl"):
        super().__init__(datasource)

    def __normalizar_chave(self, key: str) -> str:
        return key.strip().lower()

    def add(self, tipo_atendimento: TipoAtendimento) -> None:
        if (
            tipo_atendimento is not None
            and isinstance(tipo_atendimento, TipoAtendimento)
            and isinstance(tipo_atendimento.nome_tipo, str)
            and tipo_atendimento.nome_tipo.strip()
        ):
            super().add(self.__normalizar_chave(tipo_atendimento.nome_tipo), tipo_atendimento)

    def update(self, tipo_atendimento: TipoAtendimento) -> None:
        if (
            tipo_atendimento is not None
            and isinstance(tipo_atendimento, TipoAtendimento)
            and isinstance(tipo_atendimento.nome_tipo, str)
            and tipo_atendimento.nome_tipo.strip()
        ):
            super().update(self.__normalizar_chave(tipo_atendimento.nome_tipo), tipo_atendimento)

    def get(self, key: str):
        if isinstance(key, str) and key.strip():
            return super().get(self.__normalizar_chave(key))
        return None

    def remove(self, key: str) -> None:
        if isinstance(key, str) and key.strip():
            super().remove(self.__normalizar_chave(key))
