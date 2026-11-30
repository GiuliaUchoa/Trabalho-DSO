from persistencia.dao import DAO
from entidade.paciente import Paciente


class PacienteDAO(DAO):
    def __init__(self, datasource: str = "dados/pacientes.pkl"):
        super().__init__(datasource)

    def __normalizar_chave(self, key: str) -> str:
        return key.strip()

    def add(self, paciente: Paciente) -> None:
        if (
            paciente is not None
            and isinstance(paciente, Paciente)
            and isinstance(paciente.cpf, str)
            and paciente.cpf.strip()
        ):
            super().add(self.__normalizar_chave(paciente.cpf), paciente)

    def update(self, paciente: Paciente) -> None:
        if (
            paciente is not None
            and isinstance(paciente, Paciente)
            and isinstance(paciente.cpf, str)
            and paciente.cpf.strip()
        ):
            super().update(self.__normalizar_chave(paciente.cpf), paciente)

    def get(self, key: str):
        if isinstance(key, str) and key.strip():
            return super().get(self.__normalizar_chave(key))
        return None

    def remove(self, key: str) -> None:
        if isinstance(key, str) and key.strip():
            super().remove(self.__normalizar_chave(key))
