from collections import defaultdict
import heapq
import os
from datetime import datetime

# Class dan Struktur Data Pasien
class Pasien:
    # Kelas ini digunakan untuk menyimpan informasi tentang pasien.
    # Setiap pasien memiliki NIM, nama lengkap, tanggal lahir, dan program studi.
    def __init__(self, nim, nama, tgl_lahir, prodi):
        self.nim = nim
        self.nama = nama
        self.tgl_lahir = tgl_lahir  # Tanggal lahir disimpan dalam format DD-MM-YYYY
        self.prodi = prodi

# Ukuran tabel hash yang digunakan untuk menyimpan data pasien
UKURAN_PASIEN = 29
# Inisialisasi tabel kosong untuk menyimpan data pasien
hash_pasien = [None] * UKURAN_PASIEN

def hash_pasien_function(nim):
    # Fungsi ini menghitung indeks untuk menyimpan data pasien berdasarkan NIM.
    # Metode yang digunakan adalah dengan mengambil sisa hasil bagi NIM dengan ukuran tabel.
    return int(nim) % UKURAN_PASIEN

def tambah_data_pasien(nim, nama, tgl_lahir, prodi):
    # Fungsi ini menambahkan data pasien ke dalam tabel hash.
    # Jika terjadi tabrakan (collision), kita akan mencari indeks kosong berikutnya.
    index = hash_pasien_function(nim)
    start_index = index  
    while hash_pasien[index] is not None and hash_pasien[index].nim != nim:
        index = (index + 1) % UKURAN_PASIEN
        if index == start_index:
            print("Tabel pasien sudah penuh, tidak bisa menambah data baru.")
            return False
    # Simpan data pasien pada indeks yang tersedia
    hash_pasien[index] = Pasien(nim, nama, tgl_lahir, prodi)
    return True

def cari_data_pasien(nim):
    # Fungsi ini mencari data pasien berdasarkan NIM yang diberikan.
    # Jika pasien ditemukan, detailnya akan ditampilkan; jika tidak, pengguna akan diberi tahu.
    index = hash_pasien_function(nim)
    start_index = index
    while hash_pasien[index] is not None:
        if hash_pasien[index].nim == nim:
            pasien = hash_pasien[index]
            return pasien  # return objek Pasien, bukan print
        index = (index + 1) % UKURAN_PASIEN
        if index == start_index:
            break
    return None

def cari_nama_pasien(nim):
    # Fungsi ini mengembalikan nama pasien berdasarkan NIM-nya.
    # Jika pasien tidak ditemukan, akan mengembalikan string '-'.
    index = hash_pasien_function(nim)
    start_index = index
    while hash_pasien[index] is not None:
        if hash_pasien[index].nim == nim:
            return hash_pasien[index].nama
        index = (index + 1) % UKURAN_PASIEN
        if index == start_index:
            break
    return "-"  # Jika nama pasien tidak ditemukan

# Struktur Data Kunjungan Pasien==
class NodeKunjungan:
    # Kelas ini merepresentasikan node dalam linked list untuk riwayat kunjungan pasien.
    # Setiap node menyimpan informasi tentang tanggal kunjungan, gejala, diagnosa, dan obat yang diberikan.
    def __init__(self, tanggal, gejala, diagnosa, obat):
        self.tanggal = tanggal  # Simpan tanggal kunjungan dalam format DD-MM-YYYY
        self.gejala = gejala
        self.diagnosa = diagnosa
        self.obat = obat
        self.next = None  # Referensi ke node kunjungan berikutnya

class RiwayatKunjungan:
    # Kelas ini digunakan untuk menyimpan riwayat kunjungan pasien dalam bentuk linked list.
    def __init__(self):
        self.head = None  # Awal linked list kosong

    def tambah_kunjungan(self, tanggal, gejala, diagnosa, obat):
        # Fungsi ini menambahkan kunjungan baru di akhir linked list.
        baru = NodeKunjungan(tanggal, gejala, diagnosa, obat)
        if not self.head:
            self.head = baru  # Jika linked list kosong, node baru menjadi head
        else:
            current = self.head
            while current.next:
                current = current.next  # Mencari node terakhir
            current.next = baru  # Menambahkan node baru di akhir

    def tampilkan_kunjungan(self):
        # Fungsi ini menampilkan semua kunjungan pasien secara berurutan.
        if not self.head:
            print("Belum ada kunjungan yang tercatat.")
            return
        current = self.head
        i = 1
        while current:
            print(f"Kunjungan ke-{i}:")
            print(f"  Tanggal  : {current.tanggal}")  # Format tanggal DD-MM-YYYY
            print(f"  Gejala   : {current.gejala}")
            print(f"  Diagnosa : {current.diagnosa}")
            print(f"  Obat     : {current.obat}")
            print("-" * 40)
            current = current.next
            i += 1

# Tabel Hash Penyimpanan Kunjungan Pasien
UKURAN_TABEL = 29
hash_kunjungan = [None] * UKURAN_TABEL  # Tabel hash untuk menyimpan kunjungan, menyimpan tuple (nim, RiwayatKunjungan)

def hash_function(nim):
    # Fungsi ini menghitung indeks untuk menyimpan data kunjungan berdasarkan NIM pasien.
    return int(nim) % UKURAN_TABEL

# Statistik untuk menghitung jumlah penyakit dan kunjungan
penyakit_counter = defaultdict(int)
kunjungan_counter = defaultdict(int)

def tambah_kunjungan(nim, tanggal, gejala, diagnosa, obat):
    # Fungsi ini menambahkan data kunjungan baru ke tabel hash kunjungan.
    # Jika terjadi tabrakan indeks, kita akan mencari indeks kosong berikutnya.
    index = hash_function(nim)
    start_index = index
    while hash_kunjungan[index] is not None and hash_kunjungan[index][0] != nim:
        index = (index + 1) % UKURAN_TABEL
        if index == start_index:
            print("Tabel kunjungan sudah penuh.")
            return False
    if hash_kunjungan[index] is None:
        hash_kunjungan[index] = (nim, RiwayatKunjungan())
    hash_kunjungan[index][1].tambah_kunjungan(tanggal, gejala, diagnosa, obat)

    # Update statistik untuk diagnosa dan jumlah kunjungan pasien
    penyakit_counter[diagnosa] += 1
    kunjungan_counter[nim] += 1
    return True

def tampilkan_kunjungan_pasien(nim):
    # Fungsi ini mencari riwayat kunjungan pasien berdasarkan NIM dan menampilkannya.
    index = hash_function(nim)
    start_index = index
    while hash_kunjungan[index] is not None:
        if hash_kunjungan[index][0] == nim:
            nama = cari_nama_pasien(nim)
            print(f"\n Riwayat kunjungan NIM {nim} - {nama}:")
            print("-" * 40)
            hash_kunjungan[index][1].tampilkan_kunjungan()
            return True
        index = (index + 1) % UKURAN_TABEL
        if index == start_index:
            break
    print("Riwayat kunjungan pasien tidak ditemukan.")
    return False

# Menampilkan Statistik Penyakit dan Pengunjung
def tampilkan_top_penyakit():
    # Fungsi ini menampilkan 3 penyakit paling sering.
    print("\n 3 Penyakit Paling Sering:")
    if not penyakit_counter:
        print("Belum ada data kunjungan.")
        return
    top3 = heapq.nlargest(3, penyakit_counter.items(), key=lambda x: x[1])
    # Header tabel
    print(f"{'No':<5}{'Penyakit':<20}{'Jumlah Kasus':<15}")
    print("-" * 40)
    for i, (penyakit, jumlah) in enumerate(top3, 1):
        print(f"{i:<5}{penyakit:<20}{jumlah:<15}")

def tampilkan_top_pengunjung():
    # Fungsi ini menampilkan 3 mahasiswa dengan jumlah kunjungan terbanyak.
    print("\n 3 Mahasiswa Paling Sering Berkunjung:")
    if not kunjungan_counter:
        print("Belum ada data kunjungan yang tersedia.")
        return
    top3 = heapq.nlargest(3, kunjungan_counter.items(), key=lambda x: x[1])
    # Header tabel
    print(f"{'No':<5}{'NIM':<12}{'Nama':<25}{'Jumlah Kunjungan':<20}")
    print("-" * 65)
    for i, (nim, jumlah) in enumerate(top3, 1):
        nama = cari_nama_pasien(nim)
        print(f"{i:<5}{nim:<12}{nama:<25}{jumlah:<20}")

# Data Dummy Pasien dan Kunjungan
dummy_pasien = [
    ("241011001", "Andi Wijaya", "05-01-2002", "Informatika"),
    ("241011002", "Budi Hartono", "03-12-2001", "Teknik Elektro"),
    ("241011003", "Citra Lestari", "15-06-2002", "Sistem Informasi"),
    ("241011004", "Dewi Pertiwi", "10-02-2003", "Teknik Mesin"),
    ("241011005", "Eka Saputra", "21-08-2002", "Teknik Sipil"),
    ("241011006", "Fajar Nugroho", "30-03-2002", "Manajemen"),
    ("241011007", "Gina Rahma", "14-09-2002", "Informatika"),
    ("241011008", "Hendra Salim", "25-07-2001", "Akuntansi"),
    ("241011009", "Ira Kartika", "11-11-2002", "Teknik Industri"),
    ("241011010", "Joko Prasetyo", "17-01-2003", "Teknik Elektro"),
    ("241011011", "Kiki Amelia", "09-05-2002", "Sistem Informasi"),
    ("241011012", "Lukman Hakim", "13-10-2001", "Teknik Mesin"),
    ("241011013", "Mega Yuliana", "03-03-2003", "Informatika"),
    ("241011014", "Nanda Sari", "23-12-2002", "Teknik Sipil"),
    ("241011015", "Oki Pratama", "18-07-2002", "Teknik Industri"),
    ("241011016", "Ayu Lestari", "26-09-2001", "Manajemen"),
    ("241011017", "Qory Hasanah", "07-04-2003", "Informatika"),
    ("241011018", "Rendi Maulana", "19-02-2002", "Teknik Elektro"),
    ("241011019", "Sari Dewanti", "08-06-2001", "Sistem Informasi"),
    ("241011020", "Taufik Ramadhan", "30-10-2002", "Teknik Mesin"),
]

dummy_kunjungan = [
    ("241011001", "10-01-2025", "Batuk", "Flu", "Paracetamol"),
    ("241011001", "14-02-2025", "Demam", "Tipes", "Antibiotik"),
    ("241011002", "01-03-2025", "Sakit kepala", "Migrain", "Ibuprofen"),
    ("241011003", "28-02-2025", "Pilek", "Flu", "Decolgen"),
    ("241011003", "04-04-2025", "Batuk", "Flu", "Paracetamol"),
    ("241011004", "15-01-2025", "Mual", "Maag", "Antasida"),
    ("241011005", "20-02-2025", "Demam", "Demam Berdarah", "Paracetamol"),
    ("241011006", "25-02-2025", "Pusing", "Vertigo", "Betaserc"),
    ("241011006", "20-03-2025", "Mual", "Maag", "Promag"),
    ("241011007", "02-03-2025", "Nyeri otot", "Fatigue", "Ibuprofen"),
    ("241011008", "08-01-2025", "Flu", "Flu", "Paracetamol"),
    ("241011008", "19-03-2025", "Sakit perut", "Diare", "Diapet"),
    ("241011009", "18-01-2025", "Batuk", "Bronkitis", "Antibiotik"),
    ("241011010", "11-02-2025", "Sesak nafas", "Asma", "Salbutamol"),
    ("241011011", "18-02-2025", "Demam", "Flu", "Panadol"),
    ("241011012", "22-03-2025", "Pusing", "Hipotensi", "Neurobion"),
    ("241011013", "05-02-2025", "Pilek", "Flu", "Paracetamol"),
    ("241011014", "01-04-2025", "Sakit tenggorokan", "Flu", "Strepsil"),
    ("241011015", "25-01-2025", "Demam", "Covid-19", "Multivitamin"),
    ("241011015", "12-03-2025", "Batuk", "Covid-19", "Vitamin C"),
    ("241011016", "08-02-2025", "Nyeri haid", "Dismenore", "Ibuprofen"),
    ("241011017", "17-03-2025", "Mual", "Maag", "Antasida"),
    ("241011018", "05-04-2025", "Demam", "Tipes", "Antibiotik"),
    ("241011006", "27-02-2025", "Batuk", "Bronkitis", "Antibiotik"),
    ("241011020", "03-01-2025", "Sakit kepala", "Migrain", "Ibuprofen"),
    ("241011001", "05-05-2025", "Demam", "Flu", "Paracetamol"),
    ("241011002", "06-05-2025", "Sakit tenggorokan", "Radang", "Paracetamol"),
    ("241011003", "07-05-2025", "Mual", "Maag", "Antasida"),
    ("241011004", "08-05-2025", "Pusing", "Vertigo", "Betaserc"),
    ("241011005", "09-05-2025", "Flu", "Flu", "Paracetamol"),
    ("241011006", "10-05-2025", "Demam", "Flu", "Paracetamol"),
    ("241011007", "11-05-2025", "Batuk", "Flu", "Paracetamol"),
    ("241011008", "12-05-2025", "Pilek", "Flu", "Paracetamol"),
    ("241011009", "13-05-2025", "Mual", "Maag", "Promag"),
    ("241011010", "14-05-2025", "Nyeri otot", "Fatigue", "Ibuprofen"),
    ("241011011", "15-05-2025", "Pusing", "Migrain", "Ibuprofen"),
    ("241011012", "16-05-2025", "Demam", "Tipes", "Antibiotik"),
    ("241011013", "17-05-2025", "Sakit kepala", "Migrain", "Ibuprofen"),
    ("241011014", "18-05-2025", "Batuk", "Flu", "Paracetamol"),
    ("241011017", "07-04-2025", "Sakit tenggorokan", "Flu", "Strepsil"),
]

# Fungsi Validasi Tanggal
def validasi_tanggal(tanggal_str):
   # Fungsi ini memeriksa apakah format tanggal yang diberikan valid.
    try:
        datetime.strptime(tanggal_str, "%d-%m-%Y")
        return True
    except ValueError:
        return False
    
# Untuk Tampilan
def clear_screen():
    # Fungsi ini untuk membersihkan layar, 
    # berfungsi pada sistem operasi Windows dan UNIX
    os.system('cls' if os.name == 'nt' else 'clear')

def pause_and_return():
    # Fungsi ini untuk menunggu input dari pengguna
    # Sebelum kembali ke menu utama
    input("\nTekan Enter untuk kembali ke menu utama...")

def header_title(title):
    # Fungsi ini untuk menampilkan header utama dengan judul yang diberikan
    # Menggunakan garis pemisah di atas dan bawah
    print("=" * 60)
    print(f"{title}".center(50))
    print(" ")
    print("Nama Anggota Kelompok:".center(50))
    print("1. abc - 24101101".center(50))
    print("2. def - 24101102".center(50))
    print("3. ghi - 24101103".center(50))
    print("4. jkl - 24101104".center(50))
    print(" ")
    print("=" * 60)

def header(title):
    # Fungsi ini untuk menampilkan header dengan judul yang diberikan
    # Menggunakan garis pemisah di atas dan bawah
    print("=" * 60)
    print(f"{title}".center(50))
    print("=" * 60)

# Pengelola Menu
def menu_tambah_pasien():
    # Menampilkan menu untuk menambah data pasien
    clear_screen()
    header("Tambah Data Pasien")
    print("[Info] Ketik 'batal' atau kosongkan untuk kembali ke menu utama tanpa menyimpan.\n")
    
    # Mengambil input NIM pasien
    nim = input("Masukkan NIM            : ").strip()
    if nim == "" or nim.lower() == "batal":
        print("\nOperasi dibatalkan. Kembali ke menu utama.")
        pause_and_return()
        return
    
    # Mengambil input nama pasien
    nama = input("Masukkan Nama           : ").strip()
    if nama == "" or nama.lower() == "batal":
        print("\nOperasi dibatalkan. Kembali ke menu utama.")
        pause_and_return()
        return
    
    # Mengambil input tanggal lahir pasien
    while True:
        tgl_lahir = input("Masukkan Tanggal Lahir (DD-MM-YYYY): ").strip()
        if tgl_lahir == "" or tgl_lahir.lower() == "batal":
            print("\nOperasi dibatalkan. Kembali ke menu utama.")
            pause_and_return()
            return
        if validasi_tanggal(tgl_lahir):
            break
        else:
            print("Format tanggal tidak valid. Pastikan menggunakan format DD-MM-YYYY yang benar.")
    
    # Mengambil input program studi pasien
    prodi = input("Masukkan Prodi          : ").strip()
    if prodi == "" or prodi.lower() == "batal":
        print("\nOperasi dibatalkan. Kembali ke menu utama.")
        pause_and_return()
        return
    
    # Menambahkan data pasien ke dalam sistem
    if tambah_data_pasien(nim, nama, tgl_lahir, prodi):
        print("\n Data pasien berhasil ditambahkan.")
    else:
        print("\n Gagal menambahkan data pasien.")
    pause_and_return()

def menu_cari_pasien():
    clear_screen()
    header("Cari Data Pasien")
    print("[Info] Ketik 'batal' atau kosongkan untuk kembali ke menu utama.\n")
    
    nim = input("Masukkan NIM yang ingin dicari: ").strip()
    if nim == "" or nim.lower() == "batal":
        print("\nOperasi dibatalkan. Kembali ke menu utama.")
        pause_and_return()
        return
    
    pasien = cari_data_pasien(nim)
    if pasien is None:
        print("\n Pasien dengan NIM tersebut tidak ditemukan.")
    else:
        print("\n Informasi Data Pasien:")
        print("-" * 50)
        print(f"{'NIM':<20}: {pasien.nim}")
        print(f"{'Nama':<20}: {pasien.nama}")
        print(f"{'Tanggal Lahir':<20}: {pasien.tgl_lahir}")
        print(f"{'Program Studi':<20}: {pasien.prodi}")
        print("-" * 50)
    pause_and_return()

def menu_tambah_kunjungan():
    # Menampilkan menu untuk menambah data kunjungan
    clear_screen()
    header("Tambah Data Kunjungan")
    print("[Info] Ketik 'batal' atau kosongkan untuk kembali ke menu utama tanpa menyimpan.\n")
    
    # Mengambil input NIM pasien
    nim = input("Masukkan NIM pasien     : ").strip()
    if nim == "" or nim.lower() == "batal":
        print("\nOperasi dibatalkan. Kembali ke menu utama.")
        pause_and_return()
        return

    # Validasi apakah NIM ada di data pasien
    if not cari_data_pasien(nim):
        print("\n NIM tidak tersedia.")
        pause_and_return()
        return

    # Jika valid, lanjutkan pengisian data kunjungan
    while True:
        tanggal = input("Masukkan Tanggal Kunjungan (DD-MM-YYYY): ").strip()
        if tanggal == "" or tanggal.lower() == "batal":
            print("\nOperasi dibatalkan. Kembali ke menu utama.")
            pause_and_return()
            return
        if validasi_tanggal(tanggal):
            break
        else:
            print("Format tanggal tidak valid. Pastikan menggunakan format DD-MM-YYYY yang benar.")
    
    gejala = input("Masukkan Gejala         : ").strip()
    if gejala == "" or gejala.lower() == "batal":
        print("\nOperasi dibatalkan. Kembali ke menu utama.")
        pause_and_return()
        return
    
    diagnosa = input("Masukkan Diagnosa       : ").strip()
    if diagnosa == "" or diagnosa.lower() == "batal":
        print("\nOperasi dibatalkan. Kembali ke menu utama.")
        pause_and_return()
        return
    
    obat = input("Masukkan Obat           : ").strip()
    if obat == "" or obat.lower() == "batal":
        print("\nOperasi dibatalkan. Kembali ke menu utama.")
        pause_and_return()
        return
    
    if tambah_kunjungan(nim, tanggal, gejala, diagnosa, obat):
        print("\n Data kunjungan berhasil ditambahkan.")
    else:
        print("\n Gagal menambahkan data kunjungan.")
    pause_and_return()

def menu_tampilkan_riwayat():
    # Menampilkan menu untuk melihat riwayat kunjungan pasien
    clear_screen()
    header("Riwayat Kunjungan Pasien")
    print("[Info] Ketik 'batal' atau kosongkan untuk kembali ke menu utama.\n")
    
    # Mengambil input NIM pasien untuk menampilkan riwayat
    nim = input("Masukkan NIM pasien untuk menampilkan riwayat kunjungan: ").strip()
    if nim == "" or nim.lower() == "batal":
        print("\nOperasi dibatalkan. Kembali ke menu utama.")
        pause_and_return()
        return
    
    # Menampilkan riwayat kunjungan pasien berdasarkan NIM
    if not tampilkan_kunjungan_pasien(nim):
        print("Silakan coba lagi.")
    pause_and_return()

def menu_statistik_penyakit():
    # Menampilkan statistik penyakit yang paling sering muncul
    clear_screen()
    header("Statistik 3 Penyakit Paling Sering")
    tampilkan_top_penyakit()
    pause_and_return()

def menu_statistik_pengunjung():
    # Menampilkan statistik mahasiswa yang paling sering berkunjung
    clear_screen()
    header("Statistik 3 Mahasiswa Paling Sering Berkunjung")
    tampilkan_top_pengunjung()
    pause_and_return()

def tampilkan_semua_data_pasien():
    clear_screen()
    header("Daftar Semua Data Pasien")
    ada_data = False

    # Kumpulkan semua data pasien dalam list sementara
    daftar_pasien = []
    for pasien in hash_pasien:
        if pasien is not None:
            daftar_pasien.append(pasien)

    if not daftar_pasien:
        print("Belum ada data pasien.")
        pause_and_return()
        return

    # Urutkan berdasarkan NIM
    daftar_pasien.sort(key=lambda p: int(p.nim))

    # Tampilkan tabel
    print(f"{'No':<4}{'NIM':<12}{'Nama':<20}{'Tanggal Lahir':<15}{'Prodi':<20}")
    print("-" * 75)

    for no, pasien in enumerate(daftar_pasien, 1):
        print(f"{no:<4}{pasien.nim:<12}{pasien.nama:<20}{pasien.tgl_lahir:<15}{pasien.prodi:<20}")

    pause_and_return()

def tampilkan_semua_riwayat_kunjungan():
    clear_screen()
    header("Daftar Semua Riwayat Kunjungan Pasien")
    ada_data = False

    semua_kunjungan = []

    for data in hash_kunjungan:
        if data is not None:
            nim, riwayat = data
            nama = cari_nama_pasien(nim) # Cari nama pasien berdasarkan NIM
            current = riwayat.head
            while current:
                semua_kunjungan.append({
                    'nim': nim,
                    'nama': nama,
                    'tanggal': current.tanggal,
                    'tanggal_obj': datetime.strptime(current.tanggal, "%d-%m-%Y"),  # konversi ke datetime
                    'gejala': current.gejala,
                    'diagnosa': current.diagnosa,
                    'obat': current.obat
                })
                current = current.next

    # Mengurutkan semua data kunjungan berdasarkan tanggal kunjungan (tanggal terbaru muncul paling atas)
    semua_kunjungan.sort(key=lambda x: x['tanggal_obj'], reverse=True)

    if not semua_kunjungan:
        print("Belum ada data kunjungan.") # Jika tidak ada data kunjungan
        pause_and_return() # Kembali ke menu utama
        return

    print(f"{'No':<4}{'Tanggal':<12}{'NIM':<12}{'Nama':<20}{'Gejala':<20}{'Diagnosa':<17}{'Obat':<15}")
    print("-" * 98)

    for no, data in enumerate(semua_kunjungan, 1):
        print(f"{no:<4}{data['tanggal']:<12}{data['nim']:<12}{data['nama']:<20}{data['gejala']:<20}{data['diagnosa']:<17}{data['obat']:<15}")

    pause_and_return() # Kembali ke menu utama

    # Edit data Pasien
def edit_data_pasien(nim):
    pasien = cari_data_pasien(nim)
    if pasien is None:
        print(f" Pasien dengan NIM {nim} tidak ditemukan.")
        return False
    
    print(f"\nData lama pasien:")
    print(f"Nama          : {pasien.nama}")
    print(f"Tanggal Lahir : {pasien.tgl_lahir}")
    print(f"Prodi         : {pasien.prodi}")

    nama_baru = input("Nama baru (kosongkan jika tidak diubah): ").strip()
    tgl_baru = input("Tanggal lahir baru (DD-MM-YYYY, kosongkan jika tidak diubah): ").strip()
    prodi_baru = input("Prodi baru (kosongkan jika tidak diubah): ").strip()

    if nama_baru:
        pasien.nama = nama_baru
    if tgl_baru:
        if validasi_tanggal(tgl_baru):
            pasien.tgl_lahir = tgl_baru
        else:
            print("Format tanggal tidak valid. Perubahan dibatalkan.")
            return False
    if prodi_baru:
        pasien.prodi = prodi_baru

    print("Data pasien berhasil diperbarui.")
    return True

    # Menu edit pasien
def menu_edit_pasien():
    clear_screen()
    header("Edit Data Pasien")
    nim = input("Masukkan NIM pasien yang ingin diedit: ").strip()
    if nim == "" or nim.lower() == "batal":
        print("Operasi dibatalkan.")
        pause_and_return()
        return
    edit_data_pasien(nim)
    pause_and_return()

  # Menghapus data pasien  
def hapus_data_pasien(nim):
    index = hash_pasien_function(nim)
    start_index = index
    while hash_pasien[index] is not None:
        if hash_pasien[index].nim == nim:
            hash_pasien[index] = None  # Hapus pasien
            # Hapus riwayat kunjungan jika ada
            hapus_kunjungan_pasien(nim)
            print(f"Data pasien dengan NIM {nim} berhasil dihapus.")
            return True
        index = (index + 1) % UKURAN_PASIEN
        if index == start_index:
            break
    print(f"Pasien dengan NIM {nim} tidak ditemukan.")
    return False

def hapus_kunjungan_pasien(nim):
    index = hash_function(nim)
    start_index = index
    while hash_kunjungan[index] is not None:
        if hash_kunjungan[index][0] == nim:
            del kunjungan_counter[nim]
            hash_kunjungan[index] = None
            return
        index = (index + 1) % UKURAN_TABEL
        if index == start_index:
            break

    # Menu Hapus pasien
def menu_hapus_pasien():
    clear_screen()
    header("Hapus Data Pasien")
    nim = input("Masukkan NIM yang ingin dihapus: ").strip()
    if nim == "" or nim.lower() == "batal":
        print("Operasi dibatalkan.")
        pause_and_return()
        return
    hapus_data_pasien(nim)
    pause_and_return()

# Menu Utama
def menu():
    # Memasukkan data dummy pasien ke dalam sistem
    for nim, nama, tgl, prodi in dummy_pasien:
        tambah_data_pasien(nim, nama, tgl, prodi)

    # Memasukkan data dummy kunjungan ke dalam sistem
    for nim, tgl, gejala, diagnosa, obat in dummy_kunjungan:
        tambah_kunjungan(nim, tgl, gejala, diagnosa, obat)

    # Menampilkan menu utama dan menangani pilihan pengguna
    while True:
        clear_screen()
        header_title("Selamat Datang di Menu Sistem Klinik Mahasiswa")  
        print(" ")
        print("1. Tambah Data Pasien")
        print("2. Cari Data Pasien berdasarkan NIM")
        print("3. Tampilkan Semua Data Pasien")
        print("4. Tambah Data Kunjungan")
        print("5. Tampilkan Riwayat Kunjungan Pasien")
        print("6. Tampilkan Semua Riwayat Kunjungan")
        print("7. Statistik 3 Penyakit Paling Sering")
        print("8. Statistik 3 Mahasiswa Paling Sering Berkunjung")
        print("9. Edit Data Pasien")
        print("10. Hapus Data Pasien")
        print("0. Keluar")
        pilihan = input("\nPilih menu: ").strip()
        
        # Menangani pilihan menu yang dipilih pengguna
        if pilihan == "1":
            menu_tambah_pasien()
        elif pilihan == "2":
            menu_cari_pasien()
        elif pilihan == "3":
            tampilkan_semua_data_pasien()
        elif pilihan == "4":
            menu_tambah_kunjungan()
        elif pilihan == "5":
            menu_tampilkan_riwayat()
        elif pilihan == "6":
             tampilkan_semua_riwayat_kunjungan()
        elif pilihan == "7":
            menu_statistik_penyakit()
        elif pilihan == "8":
            menu_statistik_pengunjung()
        elif pilihan == "9":
            menu_edit_pasien()
        elif pilihan == "10":
            menu_hapus_pasien()
        elif pilihan == "0":
            clear_screen()
            print("Terima kasih, program selesai.")
            break
        else:
            print("\nPilihan tidak valid. Silakan coba lagi.")
            pause_and_return()

if __name__ == "__main__":
    menu()
