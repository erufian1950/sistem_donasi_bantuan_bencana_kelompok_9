from abc import ABC, abstractmethod

class BaseRepository(ABC):
    @abstractmethod
    def add(self, data):
        pass

    @abstractmethod
    def get_all(self):
        pass
