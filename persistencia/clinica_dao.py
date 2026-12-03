from persistencia.dao import DAO
from entidade.clinica import Clinica


class ClinicaDAO(DAO):
    def __init__(self, caminho_arquivo: str = "dados/clinicas.pkl"):
        super().__init__(caminho_arquivo)

    def __normalizar_chave(self, chave: str) -> str:
        return chave.strip().lower()

    def adicionar(self, clinica: Clinica) -> None:
        if (
            clinica is not None
            and isinstance(clinica, Clinica)
            and isinstance(clinica.nome, str)
            and clinica.nome.strip()
        ):
            super().adicionar(self.__normalizar_chave(clinica.nome), clinica)

    def atualizar(self, clinica: Clinica) -> None:
        if (
            clinica is not None
            and isinstance(clinica, Clinica)
            and isinstance(clinica.nome, str)
            and clinica.nome.strip()
        ):
            super().atualizar(self.__normalizar_chave(clinica.nome), clinica)

    def buscar(self, chave: str):
        if isinstance(chave, str) and chave.strip():
            return super().buscar(self.__normalizar_chave(chave))
        return None

    def remover(self, chave: str) -> None:
        if isinstance(chave, str) and chave.strip():
            super().remover(self.__normalizar_chave(chave))
