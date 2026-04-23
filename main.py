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