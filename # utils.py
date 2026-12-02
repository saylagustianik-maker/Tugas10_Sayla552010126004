# utils.py

# Fungsi untuk menyimpan data mahasiswa
def tambah_mahasiswa(data_mahasiswa, nama, nilai1, nilai2, nilai3):
    mahasiswa = {
        "nama": nama,
        "nilai1": nilai1,
        "nilai2": nilai2,
        "nilai3": nilai3
    }
    data_mahasiswa.append(mahasiswa)


# Fungsi menghitung rata-rata mahasiswa
def hitung_rata_rata(mahasiswa):
    rata = (
        mahasiswa["nilai1"] +
        mahasiswa["nilai2"] +
        mahasiswa["nilai3"]
    ) / 3
    return rata


# Fungsi menentukan status lulus atau tidak
def tentukan_status(rata):
    if rata >= 75:
        return "LULUS"
    else:
        return "TIDAK LULUS"


# Fungsi mencari mahasiswa dengan nilai tertinggi
def nilai_tertinggi(data_mahasiswa):
    return max(data_mahasiswa, key=hitung_rata_rata)


# Fungsi mencari mahasiswa dengan nilai terendah
def nilai_terendah(data_mahasiswa):
    return min(data_mahasiswa, key=hitung_rata_rata)