from abc import ABC, abstractmethod
import os
import pickle


class DAO(ABC):
    @abstractmethod
    def __init__(self, caminho_arquivo: str = ""):
        self.__caminho_arquivo = caminho_arquivo
        self.__dados = {}

        diretorio = os.path.dirname(self.__caminho_arquivo)
        if diretorio:
            os.makedirs(diretorio, exist_ok=True)

        try:
            self.__carregar()
        except (FileNotFoundError, EOFError, pickle.UnpicklingError):
            self.__salvar()

    def __salvar(self) -> None:
        with open(self.__caminho_arquivo, "wb") as arquivo:
            pickle.dump(self.__dados, arquivo)

    def __carregar(self) -> None:
        with open(self.__caminho_arquivo, "rb") as arquivo:
            self.__dados = pickle.load(arquivo)

    def adicionar(self, chave, objeto) -> None:
        self.__dados[chave] = objeto
        self.__salvar()

    def atualizar(self, chave, objeto) -> None:
        try:
            _ = self.__dados[chave]
            self.__dados[chave] = objeto
            self.__salvar()
        except KeyError:
            pass

    def buscar(self, chave):
        try:
            return self.__dados[chave]
        except KeyError:
            pass

    def remover(self, chave) -> None:
        try:
            self.__dados.pop(chave)
            self.__salvar()
        except KeyError:
            pass

    def listar_todos(self):
        return self.__dados.values()
