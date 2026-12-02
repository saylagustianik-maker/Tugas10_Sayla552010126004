# main.py

# Mengimpor fungsi dari utils.py
from utils import (
    tambah_mahasiswa,
    hitung_rata_rata,
    tentukan_status,
    nilai_tertinggi,
    nilai_terendah
)

# Menyimpan data mahasiswa
data_mahasiswa = []

# Memasukkan jumlah mahasiswa
jumlah = int(input("Masukkan jumlah mahasiswa: "))

# Menginput data mahasiswa
for i in range(jumlah):
    print("\nMahasiswa ke-", i + 1)

    nama = input("Masukkan nama: ")
    nilai1 = float(input("Masukkan nilai 1: "))
    nilai2 = float(input("Masukkan nilai 2: "))
    nilai3 = float(input("Masukkan nilai 3: "))

    # Menyimpan data mahasiswa
    tambah_mahasiswa(
        data_mahasiswa, nama, nilai1, nilai2, nilai3
    )

# Menampilkan hasil nilai mahasiswa
print("\n===== HASIL NILAI MAHASISWA =====")

for mahasiswa in data_mahasiswa:
    rata = hitung_rata_rata(mahasiswa)
    status = tentukan_status(rata)

    print("\nNama:", mahasiswa["nama"])
    print("Nilai 1:", mahasiswa["nilai1"])
    print("Nilai 2:", mahasiswa["nilai2"])
    print("Nilai 3:", mahasiswa["nilai3"])
    print("Rata-rata:", rata)
    print("Status:", status)

# Menampilkan nilai tertinggi dan terendah
if data_mahasiswa:
    tertinggi = nilai_tertinggi(data_mahasiswa)
    terendah = nilai_terendah(data_mahasiswa)

    print("\n===== NILAI TERTINGGI =====")
    print("Nama:", tertinggi["nama"])
    print("Rata-rata:", hitung_rata_rata(tertinggi))

    print("\n===== NILAI TERENDAH =====")
    print("Nama:", terendah["nama"])
    print("Rata-rata:", hitung_rata_rata(terendah))