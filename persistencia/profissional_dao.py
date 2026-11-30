from persistencia.dao import DAO
from entidade.profissional_saude import ProfissionalSaude


class ProfissionalDAO(DAO):
    def __init__(self, datasource: str = "dados/profissionais.pkl"):
        super().__init__(datasource)

    def __normalizar_chave(self, key: str) -> str:
        return key.strip().lower()

    def add(self, profissional: ProfissionalSaude) -> None:
        if (
            profissional is not None
            and isinstance(profissional, ProfissionalSaude)
            and isinstance(profissional.registro_profissional, str)
            and profissional.registro_profissional.strip()
        ):
            super().add(self.__normalizar_chave(profissional.registro_profissional), profissional)

    def update(self, profissional: ProfissionalSaude) -> None:
        if (
            profissional is not None
            and isinstance(profissional, ProfissionalSaude)
            and isinstance(profissional.registro_profissional, str)
            and profissional.registro_profissional.strip()
        ):
            super().update(self.__normalizar_chave(profissional.registro_profissional), profissional)

    def get(self, key: str):
        if isinstance(key, str) and key.strip():
            return super().get(self.__normalizar_chave(key))
        return None

    def remove(self, key: str) -> None:
        if isinstance(key, str) and key.strip():
            super().remove(self.__normalizar_chave(key))
