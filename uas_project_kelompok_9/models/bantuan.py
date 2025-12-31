from abc import ABC, abstractmethod

class Bantuan(ABC):
    def __init__(self, bantuan_id: int, nama: str, stok: int):
        self.__id = bantuan_id
        self.__nama = nama
        self.set_stok(stok)

    def set_stok(self, stok: int):
        if stok < 0:
            raise ValueError("Stok tidak boleh negatif")
        self.__stok = stok

    def get_stok(self):
        return self.__stok

    def tambah_stok(self, jumlah: int):
        self.set_stok(self.__stok + jumlah)

    def kurangi_stok(self, jumlah: int):
        if jumlah > self.__stok:
            raise ValueError("Stok tidak mencukupi")
        self.set_stok(self.__stok - jumlah)

    @abstractmethod
    def info(self):
        pass

class BantuanLogistik(Bantuan):
    def info(self):
        return f"Logistik: {self.get_stok()} unit"

class BantuanDana(Bantuan):
    def info(self):
        return f"Dana: Rp {self.get_stok():,}".replace(',', '.')
