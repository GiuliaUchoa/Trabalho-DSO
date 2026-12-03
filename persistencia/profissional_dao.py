from persistencia.dao import DAO
from entidade.profissional_saude import ProfissionalSaude


class ProfissionalDAO(DAO):
    def __init__(self, caminho_arquivo: str = "dados/profissionais.pkl"):
        super().__init__(caminho_arquivo)

    def __normalizar_chave(self, chave: str) -> str:
        return chave.strip().lower()

    def adicionar(self, profissional: ProfissionalSaude) -> None:
        if (
            profissional is not None
            and isinstance(profissional, ProfissionalSaude)
            and isinstance(profissional.registro_profissional, str)
            and profissional.registro_profissional.strip()
        ):
            super().adicionar(self.__normalizar_chave(profissional.registro_profissional), profissional)

    def atualizar(self, profissional: ProfissionalSaude) -> None:
        if (
            profissional is not None
            and isinstance(profissional, ProfissionalSaude)
            and isinstance(profissional.registro_profissional, str)
            and profissional.registro_profissional.strip()
        ):
            super().atualizar(self.__normalizar_chave(profissional.registro_profissional), profissional)

    def buscar(self, chave: str):
        if isinstance(chave, str) and chave.strip():
            return super().buscar(self.__normalizar_chave(chave))
        return None

    def remover(self, chave: str) -> None:
        if isinstance(chave, str) and chave.strip():
            super().remover(self.__normalizar_chave(chave))
