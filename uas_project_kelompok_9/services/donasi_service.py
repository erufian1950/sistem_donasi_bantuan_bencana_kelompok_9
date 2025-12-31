from utils.logger import logger
from models.donasi import Donasi

class DonasiService:
    def __init__(self, bantuan_repository):
        self._repo = bantuan_repository
        self.__donasi = []

    def lakukan_donasi(self, donatur, bantuan, jumlah):
        bantuan.tambah_stok(jumlah)
        donasi = Donasi(len(self.__donasi)+1, donatur, bantuan, jumlah)
        self.__donasi.append(donasi)
        logger.info("Donasi berhasil ditambahkan")
        return donasi

    def list_donasi(self):
        return self.__donasi
