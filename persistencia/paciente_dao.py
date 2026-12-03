from persistencia.dao import DAO
from entidade.paciente import Paciente


class PacienteDAO(DAO):
    def __init__(self, caminho_arquivo: str = "dados/pacientes.pkl"):
        super().__init__(caminho_arquivo)

    def __normalizar_chave(self, chave: str) -> str:
        return chave.strip()

    def adicionar(self, paciente: Paciente) -> None:
        if (
            paciente is not None
            and isinstance(paciente, Paciente)
            and isinstance(paciente.cpf, str)
            and paciente.cpf.strip()
        ):
            super().adicionar(self.__normalizar_chave(paciente.cpf), paciente)

    def atualizar(self, paciente: Paciente) -> None:
        if (
            paciente is not None
            and isinstance(paciente, Paciente)
            and isinstance(paciente.cpf, str)
            and paciente.cpf.strip()
        ):
            super().atualizar(self.__normalizar_chave(paciente.cpf), paciente)

    def buscar(self, chave: str):
        if isinstance(chave, str) and chave.strip():
            return super().buscar(self.__normalizar_chave(chave))
        return None

    def remover(self, chave: str) -> None:
        if isinstance(chave, str) and chave.strip():
            super().remover(self.__normalizar_chave(chave))
