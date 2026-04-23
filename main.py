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

from enum import Enum

class StatusSepeda(Enum):
    TERSEDIA = "Tersedia"
    DIPINJAM = "Dipinjam"


class Sepeda:
    def __init__(self, id_sepeda, baterai=None):
        self.id = id_sepeda
        self.status = StatusSepeda.TERSEDIA

        # Validasi baterai (0–100%)
        if baterai is not None:
            if 0 <= baterai <= 100:
                self.baterai = baterai
            else:
                print(f"Warning: baterai tidak valid, diset ke 100%")
                self.baterai = 100
        else:
            self.baterai = None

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

    def info(self):
        baterai_info = f"{self.baterai}%" if self.baterai is not None else "Non-listrik"
        return f"Sepeda {self.id} | Status: {self.status.value} | Baterai: {baterai_info}"


class Mahasiswa:
    def __init__(self, nama, poin):
        self.nama = nama
        self.poin = poin
        self.sepeda_dipinjam = None

    def pinjam_sepeda(self, sepeda):
        if self.sepeda_dipinjam:
            print("Sudah meminjam sepeda")
            return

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
        print(f"{self.nama} berhasil meminjam sepeda {sepeda.id}")

    def kembalikan_sepeda(self):
        if self.sepeda_dipinjam:
            self.sepeda_dipinjam.kembalikan()
            print(f"{self.nama} mengembalikan sepeda {self.sepeda_dipinjam.id}")
            self.sepeda_dipinjam = None


class StasiunSepeda:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_sepeda = []

    def tambah_sepeda(self, sepeda):
        self.daftar_sepeda.append(sepeda)

    def tampilkan_sepeda(self):
        print(f"\nStasiun {self.nama}")
        for s in self.daftar_sepeda:
            print(s.info())


# SIMULASI
stasiun = StasiunSepeda("ITK")

s1 = Sepeda(1, 120)
s2 = Sepeda(2, 50)

stasiun.tambah_sepeda(s1)
stasiun.tambah_sepeda(s2)

stasiun.tampilkan_sepeda()

mhs = Mahasiswa("Budi", 20)
mhs.pinjam_sepeda(s2)
mhs.kembalikan_sepeda()