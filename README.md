# Otomatisasi Lampu dan Kipas Ruang Kelas

Tugas project Matematika Diskrit, materi Aljabar Boolean.

Program ini menunjukkan cara kerja lampu dan kipas otomatis di ruang kelas dengan memakai rumus Aljabar Boolean. Rumusnya dibuat dari tabel kebenaran, lalu disederhanakan dengan hukum-hukum Aljabar Boolean.

## Variabel

Input (nilai 1 = ya, 0 = tidak):

| Simbol | Arti |
|--------|------|
| A | Ada orang di kelas |
| B | Ruangan gelap |
| C | Ruangan panas |

Output:

| Simbol | Arti |
|--------|------|
| L | Lampu menyala |
| K | Kipas menyala |

## Rumus

Dari tabel kebenaran, didapat bentuk jumlah dari hasil kali (SOP):

- L = A·B·C' + A·B·C
- K = A·B'·C + A·B·C

Setelah disederhanakan:

- L = A·B
- K = A·C

Langkah penyederhanaan untuk lampu:

```
L = A·B·C' + A·B·C
  = A·B·(C' + C)     (hukum distributif)
  = A·B·1            (hukum komplemen)
  = A·B              (hukum identitas)
```

Untuk kipas caranya sama, hanya variabel B yang dikeluarkan.

## Aturan sistem

- Lampu menyala kalau ada orang dan ruangan gelap.
- Kipas menyala kalau ada orang dan ruangan panas.
- Kalau kelas kosong, lampu dan kipas mati.

## Cara menjalankan

Pastikan Python 3 sudah terpasang, lalu jalankan:

```
python otomatisasi_kelas_boolean.py
```

Program akan menampilkan tabel kebenaran, mengecek bahwa rumus awal dan rumus hasil penyederhanaan menghasilkan output yang sama, lalu masuk ke simulasi. Di simulasi, kita diminta mengisi 0 atau 1 untuk tiap sensor dan program menampilkan lampu dan kipas menyala atau mati.

## Contoh tampilan

```
TABEL KEBENARAN OTOMATISASI LAMPU DAN KIPAS KELAS
 A  B  C |  L=A.B  K=A.C | Keterangan
 0  0  0 |    0      0   | Kelas kosong, semua mati
 ...
 1  1  1 |    1      1   | Lampu dan kipas ON
```

## Pembuat

- Nama: Dafa Alfatul Auly
- NIM: F1E126083
- Program Studi: Sistem Informasi
- Fakultas Sains dan Teknologi, Universitas Jambi
