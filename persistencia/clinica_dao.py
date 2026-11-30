from persistencia.dao import DAO
from entidade.clinica import Clinica


class ClinicaDAO(DAO):
    def __init__(self, datasource: str = "dados/clinicas.pkl"):
        super().__init__(datasource)

    def __normalizar_chave(self, key: str) -> str:
        return key.strip().lower()

    def add(self, clinica: Clinica) -> None:
        if (
            clinica is not None
            and isinstance(clinica, Clinica)
            and isinstance(clinica.nome, str)
            and clinica.nome.strip()
        ):
            super().add(self.__normalizar_chave(clinica.nome), clinica)

    def update(self, clinica: Clinica) -> None:
        if (
            clinica is not None
            and isinstance(clinica, Clinica)
            and isinstance(clinica.nome, str)
            and clinica.nome.strip()
        ):
            super().update(self.__normalizar_chave(clinica.nome), clinica)

    def get(self, key: str):
        if isinstance(key, str) and key.strip():
            return super().get(self.__normalizar_chave(key))
        return None

    def remove(self, key: str) -> None:
        if isinstance(key, str) and key.strip():
            super().remove(self.__normalizar_chave(key))
