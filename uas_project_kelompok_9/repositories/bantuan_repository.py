from repositories.base_repository import BaseRepository

class BantuanRepository(BaseRepository):
    def __init__(self):
        self.__data = []

    def add(self, bantuan):
        self.__data.append(bantuan)

    def get_all(self):
        return self.__data
