# Dexter Forensik Kit

[English](README.md) | **Bahasa Indonesia**

Toolkit forensik digital berbasis terminal, ditulis dengan Python. Dexter membungkus **The Sleuth Kit**, **Binwalk**, **Volatility 3**, dan **exiftool** ke dalam satu menu interaktif, ditambah beberapa fitur analisis file yang ditulis langsung dengan Python.

- **Versi:** 1.2
- **Tipe:** CLI interaktif (menu angka)
- **Dependensi inti:** Python 3.8+ dan Sleuth Kit

---

## Fitur

### Disk Forensic (Sleuth Kit)

| Menu | Tool | Fungsi |
|------|------|--------|
| 1 | `mmls` | Menampilkan layout partisi dan tabel partisi |
| 2 | `fls` | Daftar file dan direktori di image, bisa menelusuri sub-direktori lewat inode |
| 3 | `icat` | Mengekstrak isi file berdasarkan nomor inode (ke layar atau file) |
| 4 | `fsstat` | Detail file system (tipe, ukuran, label, dll.) |
| 5 | `istat` | Metadata inode (timestamp, ukuran, block) |
| 6 | `ffind` | Mencari nama file dari nomor inode |
| 7 | `ifind` | Mencari nomor inode dari path file |
| 8 | `fls -r -d -p` | Daftar semua file yang sudah dihapus |
| 9 | `tsk_recover` | Recover file (hanya yang terhapus, atau semua) |
| 10 | `fls -m` + `mactime` | Timeline MAC (zona waktu UTC, bisa dibatasi rentang tanggal) |
| 11 | `img_stat` | Informasi image disk |
| 12 | `jls` | Journal ext3/ext4 |
| 13 | `blkls` | Ekstrak unallocated space ke satu file |

### Binwalk

- **Scan** file untuk mencari signature dan file yang tertanam.
- **Extract** file yang tertanam ke folder output.

### File Analysis (Python murni)

- **Hash** MD5, SHA1, SHA256 sekaligus, plus pembanding dengan hash referensi.
- **Cek tipe file** lewat magic bytes, dengan peringatan jika ekstensi tidak cocok dengan isi file.
- **Strings** ASCII dengan offset, panjang minimal, dan filter keyword. Dibaca per chunk, jadi aman untuk image besar.
- **Hex viewer** dengan offset dan panjang yang bisa dipilih (maksimal 64 KB per tampilan).
- **Metadata EXIF** lewat `exiftool`.
- **File carving** berbasis header/footer untuk JPG, PNG, PDF, GIF, dan ZIP.
- **Hash set lookup** lewat `hfind` (NSRL atau daftar hash sendiri): buat index, cari hash, atau cari hash dari sebuah file.

### Memory Forensic (Volatility 3)

Plugin siap pakai: `banners`, `windows.info`, `windows.pslist`, `windows.pstree`, `windows.psscan`, `windows.cmdline`, `windows.netscan`, `windows.dlllist`, `windows.malfind`, `windows.filescan`, `windows.registry.hivelist`, `linux.pslist`, `linux.bash`. Tersedia juga opsi **custom plugin** dengan argumen tambahan (misalnya `--pid 4`).

### Laporan dan Log

- Semua perintah yang dijalankan dicatat otomatis ke `dexter_log.txt` beserta timestamp.
- Menu **Create Report** membuat laporan HTML berisi data kasus, hash barang bukti, dan seluruh log aksi.

---

## Instalasi

### 1. Python

Butuh Python **3.8 atau lebih baru**.

```bash
python3 --version
```

### 2. Tools pendukung (Debian/Ubuntu/Kali)

```bash
sudo apt update
sudo apt install sleuthkit binwalk libimage-exiftool-perl
pip install volatility3
```

Tidak semua tool wajib terpasang. Fitur yang tool-nya belum ada akan menampilkan pesan `'nama_tool' not found`, sementara fitur lain tetap jalan. Fitur **File Analysis** (kecuali EXIF dan hfind) tidak butuh tool tambahan sama sekali.

| Kebutuhan | Dipakai oleh |
|-----------|--------------|
| `sleuthkit` | Seluruh menu Disk Forensic dan Hash set lookup |
| `binwalk` | Menu Binwalk |
| `exiftool` | Metadata EXIF |
| `volatility3` | Menu Memory Forensic (perintah `vol`, `vol3`, atau `volatility3`) |

---

## Cara Pakai

Taruh `dexter.py` di folder yang sama dengan barang bukti (image disk, memory dump, dll.), lalu jalankan:

```bash
python3 dexter.py
```

Dexter membaca file dari **direktori kerja saat ini**, dan semua hasil juga disimpan di sana. Gunakan menu **1. List File** untuk melihat file yang tersedia.

Keluar kapan saja dengan menu **Quit** atau tekan `Ctrl+C`.

### Contoh alur kerja: investigasi image disk

1. **Lihat partisi.** Disk Forensic, pilih `1 MMLS`, lalu catat nilai **Start** partisi yang ingin diperiksa (misalnya `2048`).
2. **Cek file system.** Pilih `4 FSSTAT`, isi offset `2048`.
3. **Telusuri file.** Pilih `2 FLS` dengan offset yang sama. Untuk masuk ke sub-direktori, jawab `y` lalu masukkan inode direktorinya.
4. **Ambil file penting.** Pilih `3 ICAT`, masukkan inode, lalu isi nama file output.
5. **Cari yang terhapus.** Pilih `8 DELETED`, atau langsung `9 RECOVER`.
6. **Buat timeline.** Pilih `10 TIMELINE`, hasilnya `timeline.csv` yang bisa dibuka di spreadsheet.
7. **Cari sisa file.** Pilih `13 BLKLS` untuk menghasilkan `unallocated.bin`, lalu jalankan **File Analysis > File carving** pada file itu.
8. **Buat laporan.** Menu utama `6 Create Report (HTML)`.

> **Soal offset:** angka offset adalah posisi awal partisi dalam **sektor**, sesuai output `mmls`. Kosongkan (default `0`) jika image berisi satu file system saja tanpa tabel partisi.

### Contoh alur kerja: analisis file mencurigakan

1. **File Analysis > Hash file** untuk mencatat hash dan membandingkannya dengan referensi.
2. **Cek tipe file** untuk memastikan ekstensinya sesuai dengan isinya.
3. **Strings** dengan keyword seperti `password`, `http`, atau `.exe`.
4. **Binwalk > Scan** jika dicurigai ada file yang tertanam.

---

## File yang Dihasilkan

| File / folder | Dibuat oleh |
|---------------|-------------|
| `dexter_log.txt` | Semua perintah yang dijalankan (log audit) |
| `body.txt` | Bodyfile antara untuk TIMELINE |
| `timeline.csv` | Hasil TIMELINE (nama bisa diubah) |
| `recovered_files/` | RECOVER (`tsk_recover`) |
| `unallocated.bin` | BLKLS |
| `binwalk_out/` | Binwalk > Extract |
| `carved/` | File carving (`jpg_<offset>.jpg`, dst.) |
| `report_YYYYMMDD_HHMMSS.html` | Create Report |

---

## Batasan

- **Carving** hanya mengenali 5 tipe (JPG, PNG, PDF, GIF, ZIP). Maksimal 1000 file per tipe, dengan batas ukuran tiap file (20 MB untuk gambar, 50 MB untuk PDF, 100 MB untuk ZIP). File yang terfragmentasi tidak akan terpulihkan utuh.
- **Strings** hanya mengambil teks ASCII (bukan UTF-16, yang sering dipakai Windows).
- **Hex viewer** menampilkan maksimal 64 KB sekali tampil.
- Dexter tidak menggantikan tool profesional seperti Autopsy atau FTK. Ia dibuat sebagai toolkit ringan dan cepat.
- Dikembangkan dengan asumsi lingkungan Linux. Warna terminal memakai kode ANSI.

---

## Catatan Keamanan dan Etika

- **Bekerja pada salinan.** Selalu analisis salinan (hasil `dd`/`dcfldd`/FTK Imager) dan bukan bukti asli. Dexter tidak menulis ke image sumber, tapi semua hasil ekstraksi ditulis ke direktori kerja.
- **Catat hash sebelum dan sesudah** analisis (menu Hash file) untuk membuktikan bukti tidak berubah.
- Semua perintah dijalankan **tanpa shell** (`subprocess` dengan list argumen), sehingga input pengguna tidak bisa disuntikkan sebagai perintah shell. Input offset, inode, nama plugin, dan hash juga divalidasi.
- Gunakan hanya pada perangkat dan data yang kamu miliki atau yang secara sah kamu berwenang untuk memeriksanya.
- File hasil carving atau recover bisa berisi malware. Jangan dibuka sembarangan, sebaiknya di mesin virtual atau lingkungan terisolasi.

---

## Troubleshooting

| Masalah | Penyebab dan solusi |
|---------|---------------------|
| `'fls' not found` (atau tool lain) | Tool belum terpasang. Jalankan perintah instalasi di atas. |
| `Cannot determine file system type` | Offset salah. Jalankan `MMLS` dulu dan pakai nilai **Start** partisi yang benar. |
| `File not found!` | Nama file salah atau tidak ada di direktori kerja. Cek lewat **List File**. |
| `Offset must be a number!` | Offset harus angka (sektor), tanpa spasi atau satuan. |
| `Invalid inode number!` | Inode harus berformat `123` atau `123-128-1` (NTFS). |
| `Volatility 3 not found` | Jalankan `pip install volatility3` dan pastikan `vol` ada di `PATH`. |
| Plugin Volatility error | Pastikan jenis plugin cocok dengan OS dump (`windows.*` untuk Windows, `linux.*` untuk Linux). |
| Binwalk extract tidak menghasilkan apa pun | Tidak ada signature yang cocok, atau butuh tool ekstraksi tambahan (misalnya `unzip`, `squashfs-tools`). |

---

## Struktur Menu

```
MAIN MENU
├── 1. List File
├── 2. Disk Forensic
│   ├── 1 MMLS      ├── 6 FFIND     ├── 11 IMG_STAT
│   ├── 2 FLS       ├── 7 IFIND     ├── 12 JLS
│   ├── 3 ICAT      ├── 8 DELETED   ├── 13 BLKLS
│   ├── 4 FSSTAT    ├── 9 RECOVER   └── 14 Go Back
│   └── 5 ISTAT     └── 10 TIMELINE
├── 3. Binwalk (scan, extract)
├── 4. File Analysis
│   ├── 1 Hash      ├── 4 Hex viewer
│   ├── 2 Tipe file ├── 5 EXIF
│   ├── 3 Strings   ├── 6 Carving
│   └── 7 Hash set lookup (hfind)
├── 5. Memory Forensic (Volatility 3)
├── 6. Create Report (HTML)
└── 7. Quit
```

---

## Riwayat Versi

| Versi | Perubahan |
|-------|-----------|
| 1.2 | Memory Forensic (Volatility 3), laporan HTML, JLS, BLKLS, hash set lookup (hfind) |
| 1.1 | FSSTAT, ISTAT, FFIND, IFIND, DELETED, RECOVER, TIMELINE, IMG_STAT; menu Binwalk; menu File Analysis (hash, tipe file, strings, hex, EXIF, carving); log aksi |
| 1.0 | MMLS, FLS, ICAT |

---

## Lisensi

Belum ditentukan. Tambahkan file `LICENSE` (misalnya MIT atau GPLv3) sebelum dipublikasikan.
