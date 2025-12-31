from models.user import Donatur
from models.bantuan import BantuanLogistik
from repositories.bantuan_repository import BantuanRepository
from services.donasi_service import DonasiService

repo = BantuanRepository()
service = DonasiService(repo)

donatur = Donatur(1, "krisna")
bantuan = BantuanLogistik(1, "Beras", 0)

donatur = Donatur(2, "zhico")
bantuan = BantuanLogistik(2, "Pakaian", 0)

donatur = Donatur(3, "Rufia")
bantuan = BantuanLogistik(3, "alat berat", 20)

repo.add(bantuan)
donasi = service.lakukan_donasi(donatur, bantuan, 10)

print(donasi.info())
print(bantuan.info())
