from enum import Enum

class StatusSepeda(Enum):
    TERSEDIA = "Tersedia"
    DIPINJAM = "Dipinjam"


class Sepeda:
    def __init__(self, id_sepeda, baterai=None):
        self.id = id_sepeda
        self.status = StatusSepeda.TERSEDIA
        self.baterai = baterai

    def info(self):
        return f"Sepeda {self.id} - Status: {self.status.value}"


class Mahasiswa:
    def __init__(self, nama, poin):
        self.nama = nama
        self.poin = poin


class StasiunSepeda:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_sepeda = []

    def tambah_sepeda(self, sepeda):
        self.daftar_sepeda.append(sepeda)

from enum import Enum

class StatusSepeda(Enum):
    TERSEDIA = "Tersedia"
    DIPINJAM = "Dipinjam"


class Sepeda:
    def __init__(self, id_sepeda, baterai=None):
        self.id = id_sepeda
        self.status = StatusSepeda.TERSEDIA
        self.baterai = baterai

    def bisa_dipinjam(self):
        if self.status != StatusSepeda.TERSEDIA:
            return False, "Sepeda sedang dipinjam"

        if self.baterai is not None and self.baterai <= 20:
            return False, "Baterai harus > 20%"

        return True, "Bisa dipinjam"

    def pinjam(self):
        self.status = StatusSepeda.DIPINJAM

    def kembalikan(self):
        self.status = StatusSepeda.TERSEDIA


class Mahasiswa:
    def __init__(self, nama, poin):
        self.nama = nama
        self.poin = poin
        self.sepeda_dipinjam = None

    def pinjam_sepeda(self, sepeda):
        bisa, pesan = sepeda.bisa_dipinjam()
        if not bisa:
            print(pesan)
            return

        if self.poin < 10:
            print("Poin tidak cukup")
            return

        sepeda.pinjam()
        self.sepeda_dipinjam = sepeda
        self.poin -= 10
        print(f"{self.nama} meminjam sepeda {sepeda.id}")

    def kembalikan_sepeda(self):
        if self.sepeda_dipinjam:
            self.sepeda_dipinjam.kembalikan()
            self.sepeda_dipinjam = None


class StasiunSepeda:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_sepeda = []

    def tambah_sepeda(self, sepeda):
        self.daftar_sepeda.append(sepeda)