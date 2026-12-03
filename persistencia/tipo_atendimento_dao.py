from persistencia.dao import DAO
from entidade.tipo_atendimento import TipoAtendimento


class TipoAtendimentoDAO(DAO):
    def __init__(self, caminho_arquivo: str = "dados/tipos_atendimento.pkl"):
        super().__init__(caminho_arquivo)

    def __normalizar_chave(self, chave: str) -> str:
        return chave.strip().lower()

    def adicionar(self, tipo_atendimento: TipoAtendimento) -> None:
        if (
            tipo_atendimento is not None
            and isinstance(tipo_atendimento, TipoAtendimento)
            and isinstance(tipo_atendimento.nome_tipo, str)
            and tipo_atendimento.nome_tipo.strip()
        ):
            super().adicionar(self.__normalizar_chave(tipo_atendimento.nome_tipo), tipo_atendimento)

    def atualizar(self, tipo_atendimento: TipoAtendimento) -> None:
        if (
            tipo_atendimento is not None
            and isinstance(tipo_atendimento, TipoAtendimento)
            and isinstance(tipo_atendimento.nome_tipo, str)
            and tipo_atendimento.nome_tipo.strip()
        ):
            super().atualizar(self.__normalizar_chave(tipo_atendimento.nome_tipo), tipo_atendimento)

    def buscar(self, chave: str):
        if isinstance(chave, str) and chave.strip():
            return super().buscar(self.__normalizar_chave(chave))
        return None

    def remover(self, chave: str) -> None:
        if isinstance(chave, str) and chave.strip():
            super().remover(self.__normalizar_chave(chave))
