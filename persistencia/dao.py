from abc import ABC, abstractmethod
import os
import pickle


class DAO(ABC):
    @abstractmethod
    def __init__(self, datasource: str = ""):
        self.__datasource = datasource
        self.__cache = {}

        diretorio = os.path.dirname(self.__datasource)
        if diretorio:
            os.makedirs(diretorio, exist_ok=True)

        try:
            self.__load()
        except (FileNotFoundError, EOFError):
            self.__dump()

    def __dump(self) -> None:
        with open(self.__datasource, "wb") as arquivo:
            pickle.dump(self.__cache, arquivo)

    def __load(self) -> None:
        with open(self.__datasource, "rb") as arquivo:
            self.__cache = pickle.load(arquivo)

    def add(self, key, obj) -> None:
        self.__cache[key] = obj
        self.__dump()

    def update(self, key, obj) -> None:
        try:
            _ = self.__cache[key]
            self.__cache[key] = obj
            self.__dump()
        except KeyError:
            pass

    def get(self, key):
        try:
            return self.__cache[key]
        except KeyError:
            pass

    def remove(self, key) -> None:
        try:
            self.__cache.pop(key)
            self.__dump()
        except KeyError:
            pass

    def get_all(self):
        return self.__cache.values()
