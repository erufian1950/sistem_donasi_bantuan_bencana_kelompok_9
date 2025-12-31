from utils.formatter import current_time

class Donasi:
    def __init__(self, donasi_id, donatur, bantuan, jumlah):
        self.__id = donasi_id
        self.__donatur = donatur
        self.__bantuan = bantuan
        self.__jumlah = jumlah
        self.__timestamp = current_time()

    def info(self):
        return (
            f"Donasi oleh {self.__donatur.get_nama()} | "
            f"Jumlah: {self.__jumlah} | "
            f"Waktu: {self.__timestamp}"
        )
