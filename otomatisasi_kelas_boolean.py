"""
Otomatisasi Lampu dan Kipas Ruang Kelas
Materi: Aljabar Boolean (Matematika Diskrit)

Variabel input (1 = ya, 0 = tidak):
    A = ada orang di kelas      (sensor gerak)
    B = ruangan gelap           (sensor cahaya)
    C = ruangan panas           (sensor suhu)

Variabel output:
    L = lampu menyala
    K = kipas menyala

Ekspresi Boolean dari tabel kebenaran (bentuk SOP / jumlah minterm):
    L = A.B.C' + A.B.C
    K = A.B'.C + A.B.C

Penyederhanaan dengan hukum aljabar Boolean:
    L = A.B.(C' + C)  = A.B.1 = A.B     (distributif, komplemen, identitas)
    K = A.C.(B' + B)  = A.C.1 = A.C     (distributif, komplemen, identitas)
"""

from itertools import product


# ---------------------------------------------------------------
# 1. Fungsi sebelum disederhanakan (bentuk SOP dari minterm)
# ---------------------------------------------------------------
def lampu_sop(a, b, c):
    """L = A.B.C' + A.B.C"""
    return int((a and b and not c) or (a and b and c))


def kipas_sop(a, b, c):
    """K = A.B'.C + A.B.C"""
    return int((a and not b and c) or (a and b and c))


# ---------------------------------------------------------------
# 2. Fungsi setelah disederhanakan
# ---------------------------------------------------------------
def lampu(a, b, c):
    """L = A.B"""
    return int(a and b)


def kipas(a, b, c):
    """K = A.C"""
    return int(a and c)


# ---------------------------------------------------------------
# 3. Tabel kebenaran
# ---------------------------------------------------------------
def cetak_tabel_kebenaran():
    print("=" * 60)
    print("TABEL KEBENARAN OTOMATISASI LAMPU DAN KIPAS KELAS")
    print("=" * 60)
    print("A = ada orang | B = gelap | C = panas")
    print("-" * 60)
    print(f"{'A':^3}{'B':^3}{'C':^3}| {'L=A.B':^7}{'K=A.C':^7}| Keterangan")
    print("-" * 60)
    for a, b, c in product([0, 1], repeat=3):
        l, k = lampu(a, b, c), kipas(a, b, c)
        if not a:
            ket = "Kelas kosong, semua mati"
        elif l and k:
            ket = "Lampu dan kipas ON"
        elif l:
            ket = "Hanya lampu ON"
        elif k:
            ket = "Hanya kipas ON"
        else:
            ket = "Ada orang, kondisi nyaman"
        print(f"{a:^3}{b:^3}{c:^3}| {l:^7}{k:^7}| {ket}")
    print("-" * 60)


# ---------------------------------------------------------------
# 4. Verifikasi: bentuk SOP == bentuk sederhana untuk semua input
# ---------------------------------------------------------------
def verifikasi_ekuivalensi():
    print("\nVERIFIKASI HASIL PENYEDERHANAAN")
    print("-" * 60)
    semua_sama = True
    for a, b, c in product([0, 1], repeat=3):
        sama_l = lampu_sop(a, b, c) == lampu(a, b, c)
        sama_k = kipas_sop(a, b, c) == kipas(a, b, c)
        if not (sama_l and sama_k):
            semua_sama = False
            print(f"Beda pada A={a}, B={b}, C={c}")
    if semua_sama:
        print("Semua 8 kombinasi input menghasilkan output yang sama.")
        print("Maka: A.B.C' + A.B.C = A.B  dan  A.B'.C + A.B.C = A.C  (terbukti)")


# ---------------------------------------------------------------
# 5. Simulasi interaktif
# ---------------------------------------------------------------
def tanya_biner(pertanyaan):
    while True:
        jawab = input(pertanyaan + " (1 = ya, 0 = tidak): ").strip()
        if jawab in ("0", "1"):
            return int(jawab)
        print("Masukkan hanya 0 atau 1.")


def simulasi():
    print("\nSIMULASI SENSOR KELAS")
    print("-" * 60)
    while True:
        a = tanya_biner("Apakah ada orang di kelas?")
        b = tanya_biner("Apakah ruangan gelap?")
        c = tanya_biner("Apakah ruangan panas?")
        print(f"\nA={a}, B={b}, C={c}")
        print("Lampu :", "MENYALA" if lampu(a, b, c) else "MATI")
        print("Kipas :", "MENYALA" if kipas(a, b, c) else "MATI")
        lagi = input("\nCoba lagi? (y/n): ").strip().lower()
        if lagi != "y":
            print("Terima kasih!")
            break
        print()


if __name__ == "__main__":
    cetak_tabel_kebenaran()
    verifikasi_ekuivalensi()
    simulasi()
