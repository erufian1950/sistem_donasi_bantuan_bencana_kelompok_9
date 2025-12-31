from abc import ABC, abstractmethod

class User(ABC):
    def __init__(self, user_id: int, nama: str):
        self.__id = user_id
        self.__nama = nama

    def get_id(self):
        return self.__id

    def get_nama(self):
        return self.__nama

    @abstractmethod
    def get_role(self):
        pass

class Donatur(User):
    def get_role(self):
        return "Donatur"

class Relawan(User):
    def get_role(self):
        return "Relawan"
