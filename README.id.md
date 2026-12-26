# Dexter Forensic Toolkit — Toolkit Forensik Digital Python

[English](README.md) | **Bahasa Indonesia**

Dexter Forensic Toolkit adalah toolkit forensik digital open-source berbasis Python dengan antarmuka CLI untuk Linux. Dexter menggabungkan **The Sleuth Kit (TSK)**, **Binwalk**, **Volatility 3**, dan **ExifTool** dalam satu menu terminal interaktif, dilengkapi analisis file, pemeriksaan disk image, pemulihan file terhapus, memory forensics, verifikasi hash, file carving, audit log, dan pembuatan laporan kasus HTML. Toolkit ini dirancang sebagai alat computer forensics yang ringan untuk investigasi yang sah dan pembelajaran forensik digital.

- **Versi:** 1.2.1
- **Tipe:** CLI interaktif (menu bernomor)
- **Dependensi utama:** Python 3.8+ dan Sleuth Kit

---

## Fitur

### Disk Forensic (Sleuth Kit)

| Menu | Tool | Fungsi |
|------|------|--------|
| 1 | `mmls` | Menampilkan tata letak partisi dan tabel partisi |
| 2 | `fls` | Mendaftar file dan direktori dalam image, dengan penelusuran sub-direktori berdasarkan inode |
| 3 | `icat` | Mengekstrak isi file berdasarkan nomor inode (ke layar atau ke file) |
| 4 | `fsstat` | Detail file system (tipe, ukuran, label, dll.) |
| 5 | `istat` | Metadata inode (timestamp, ukuran, blok) |
| 6 | `ffind` | Mencari nama file dari nomor inode |
| 7 | `ifind` | Mencari nomor inode dari path file |
| 8 | `fls -r -d -p` | Mendaftar semua file yang terhapus |
| 9 | `tsk_recover` | Memulihkan file (hanya yang terhapus, atau semuanya) |
| 10 | `fls -m` + `mactime` | Timeline MAC (UTC, rentang tanggal opsional) |
| 11 | `img_stat` | Informasi image disk |
| 12 | `jls` | Entri jurnal ext3/ext4 |
| 13 | `blkls` | Mengekstrak unallocated space ke satu file |

### Binwalk

- **Scan** file untuk mencari signature dan file yang tertanam.
- **Extract** file tertanam ke folder output.

### Analisis File (Python murni)

- **Hash** MD5, SHA1, dan SHA256 sekaligus dalam satu kali baca, dengan perbandingan terhadap hash referensi.
- **Cek tipe file** menggunakan magic bytes, dengan peringatan bila ekstensi tidak sesuai isi file.
- **Strings** (ASCII) dengan offset, panjang minimum, dan filter kata kunci. Dibaca per chunk, sehingga aman untuk image berukuran besar.
- **Hex viewer** dengan offset dan panjang yang bisa dipilih (hingga 64 KB per tampilan).
- **Metadata EXIF** melalui `exiftool`.
- **File carving** berdasarkan signature header/footer untuk JPG, PNG, PDF, GIF, dan ZIP.
- **Hash set lookup** melalui `hfind` (NSRL atau daftar hash milikmu sendiri): membuat index, mencari hash, atau mencari hash dari sebuah file.

### Memory Forensic (Volatility 3)

Plugin siap pakai: `banners`, `windows.info`, `windows.pslist`, `windows.pstree`, `windows.psscan`, `windows.cmdline`, `windows.netscan`, `windows.dlllist`, `windows.malfind`, `windows.filescan`, `windows.registry.hivelist`, `linux.pslist`, `linux.bash`. Tersedia juga opsi **plugin kustom** dengan argumen tambahan (misalnya `--pid 4`).

### Report dan Log

- Setiap perintah yang dijalankan Dexter otomatis dicatat di `dexter_log.txt` beserta timestamp.
- Menu **Create Report** menghasilkan laporan HTML berisi detail kasus, hash barang bukti, dan log aksi lengkap.

---

## Instalasi

### 1. Python

Membutuhkan Python **3.8 atau lebih baru**.

```bash
python3 --version
```

### 2. Tool pendukung (Debian/Ubuntu/Kali)

```bash
sudo apt update
sudo apt install sleuthkit binwalk libimage-exiftool-perl
pip install volatility3
```

Tidak semua tool harus terpasang. Fitur yang tool-nya tidak ada akan menampilkan pesan `'nama_tool' not found`, sementara fitur lainnya tetap berjalan. **Analisis File** (kecuali EXIF dan hfind) sama sekali tidak butuh tool tambahan.

| Kebutuhan | Dipakai oleh |
|-----------|--------------|
| `sleuthkit` | Semua menu Disk Forensic dan Hash set lookup |
| `binwalk` | Menu Binwalk |
| `exiftool` | Metadata EXIF |
| `volatility3` | Menu Memory Forensic (perintah `vol`, `vol3`, atau `volatility3`) |

### 3. Install Dexter secara global (jalankan `dexter` dari mana saja)

Secara default kamu harus menjalankan `python3 dexter.py` dari folder tempat script berada. Supaya bisa dipanggil dengan satu perintah `dexter` dari folder mana pun, pasang sekali dengan langkah di bawah. Karena Dexter membaca barang bukti dari **direktori kerja saat ini**, alurnya menjadi: `cd` ke folder kasus, lalu jalankan `dexter`.

Langkah di bawah hanya memasang untuk **pengguna saat ini** dan tidak membutuhkan `sudo`.

#### Langkah 1: Jadikan script executable dan salin ke `~/.local/bin`

Pastikan baris pertama `dexter.py` adalah shebang `#!/usr/bin/env python3`. Lalu, dari folder yang berisi `dexter.py`:

```bash
mkdir -p ~/.local/bin
cp dexter.py ~/.local/bin/dexter
chmod +x ~/.local/bin/dexter
```

Cara ini sama untuk bash, zsh, dan fish. Nama file hasil salinan adalah `dexter` tanpa `.py`, karena shell menjalankannya lewat shebang, bukan lewat ekstensi. Kalau ingin tetap satu salinan script (supaya perubahan langsung berlaku), gunakan symlink sebagai ganti `cp`:

```bash
chmod +x dexter.py
ln -s "$PWD/dexter.py" ~/.local/bin/dexter
```

#### Langkah 2: Tambahkan `~/.local/bin` ke `PATH`

Pilih sesuai shell yang kamu pakai. Kalau tidak yakin, jalankan `echo $SHELL`.

**Bash**

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

> Pada beberapa sistem (misalnya macOS atau login shell lewat SSH), bash membaca `~/.bash_profile`, bukan `~/.bashrc`. Pakai file itu bila perintah tidak ditemukan setelah terminal dibuka ulang.

**Zsh**

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

**Fish**

```fish
fish_add_path $HOME/.local/bin
```

`fish_add_path` (fish 3.2 atau lebih baru) menyimpan perubahan secara permanen, jadi tidak ada file konfigurasi yang perlu diedit dan tidak perlu reload. Pada fish versi lama, gunakan perintah ini:

```fish
set -U fish_user_paths $HOME/.local/bin $fish_user_paths
```

#### Langkah 3: Verifikasi

Buka terminal baru (atau reload seperti di atas), lalu:

```bash
which dexter        # fish: type -p dexter
cd ~/cases/case01   # folder mana pun yang berisi barang bukti
dexter
```

`which dexter` seharusnya menampilkan `~/.local/bin/dexter`, dan menu utama Dexter akan terbuka.

#### Alternatif: pakai alias, bukan menyalin ke `PATH`

Kalau tidak ingin menaruh script di `~/.local/bin`, kamu bisa mengarahkan alias shell ke script. Simpan `dexter.py` di lokasi permanen, misalnya `~/tools/dexter/dexter.py`.

| Shell | Perintah |
|-------|----------|
| Bash | `echo "alias dexter='python3 ~/tools/dexter/dexter.py'" >> ~/.bashrc && source ~/.bashrc` |
| Zsh | `echo "alias dexter='python3 ~/tools/dexter/dexter.py'" >> ~/.zshrc && source ~/.zshrc` |
| Fish | `alias dexter 'python3 ~/tools/dexter/dexter.py'` lalu `funcsave dexter` |

Alias hanya bekerja di shell interaktif. Kalau `dexter` juga harus bisa dipanggil dari script atau program lain, gunakan metode `~/.local/bin` di atas.

#### Alternatif: instalasi system-wide (semua pengguna)

```bash
sudo install -m 755 dexter.py /usr/local/bin/dexter
```

`/usr/local/bin` sudah ada di `PATH` pada kebanyakan sistem, jadi tidak perlu konfigurasi shell untuk bash, zsh, maupun fish.

#### Update dan uninstall

Untuk update, salin `dexter.py` yang baru menimpa yang terpasang (tidak perlu bila memakai symlink):

```bash
cp dexter.py ~/.local/bin/dexter
```

Untuk uninstall:

```bash
rm ~/.local/bin/dexter
```

Lalu hapus baris `PATH` yang tadi ditambahkan ke `~/.bashrc` atau `~/.zshrc` (untuk fish, jalankan `set -U --erase fish_user_paths` hanya bila kamu tidak punya entri kustom lain, atau edit daftarnya secara manual; lihat isinya dengan `echo $fish_user_paths`).

---

## Penggunaan

Taruh `dexter.py` di folder yang sama dengan barang bukti (image disk, memory dump, dll.), lalu jalankan:

```bash
python3 dexter.py
```

Jika Dexter sudah dipasang secara global (lihat [Install Dexter secara global](#3-install-dexter-secara-global-jalankan-dexter-dari-mana-saja)), cukup `cd` ke folder barang bukti lalu jalankan:

```bash
dexter
```

Dexter membaca file dari **direktori kerja saat ini**, dan semua output juga disimpan di sana. Gunakan **1. List File** untuk melihat file yang tersedia.

Keluar kapan saja dengan **Quit** atau `Ctrl+C`.

### Contoh alur kerja: menyelidiki image disk

1. **Periksa partisi.** Disk Forensic, pilih `1 MMLS`, dan catat nilai **Start** dari partisi yang ingin diperiksa (misalnya `2048`).
2. **Cek file system.** Pilih `4 FSSTAT` dan masukkan offset `2048`.
3. **Telusuri file.** Pilih `2 FLS` dengan offset yang sama. Untuk masuk ke sub-direktori, jawab `y` lalu masukkan inode direktori tersebut.
4. **Ekstrak file penting.** Pilih `3 ICAT`, masukkan inode, lalu beri nama file output.
5. **Cari file terhapus.** Pilih `8 DELETED`, atau langsung ke `9 RECOVER`.
6. **Buat timeline.** Pilih `10 TIMELINE`. Hasilnya `timeline.csv`, yang bisa dibuka di spreadsheet apa pun.
7. **Carving sisa data.** Pilih `13 BLKLS` untuk menghasilkan `unallocated.bin`, lalu jalankan **Analisis File > File carving** pada file tersebut.
8. **Buat laporan.** Menu utama `6 Create Report (HTML)`.

> **Tentang offset:** offset adalah posisi awal partisi dalam satuan **sektor**, seperti yang ditampilkan `mmls`. Kosongkan (default `0`) bila image hanya berisi satu file system tanpa tabel partisi.

### Contoh alur kerja: menganalisis file mencurigakan

1. **Analisis File > Hash file** untuk mencatat hash dan membandingkannya dengan referensi.
2. **Cek tipe file** untuk memastikan ekstensi sesuai dengan isi.
3. **Strings** dengan kata kunci seperti `password`, `http`, atau `.exe`.
4. **Binwalk > Scan** bila dicurigai ada file yang tertanam.

---

## File yang Dihasilkan

| File / folder | Dibuat oleh |
|---------------|-------------|
| `dexter_log.txt` | Setiap perintah yang dijalankan (log audit) |
| `body.txt` | Bodyfile perantara untuk TIMELINE |
| `timeline.csv` | Hasil TIMELINE (nama bisa diubah) |
| `recovered_files/` | RECOVER (`tsk_recover`) |
| `unallocated.bin` | BLKLS |
| `binwalk_out/` | Binwalk > Extract |
| `carved/` | File carving (`jpg_<offset>.jpg`, dst.) |
| `report_YYYYMMDD_HHMMSS.html` | Create Report |

---

## Keterbatasan

- **Carving** hanya mengenali 5 tipe (JPG, PNG, PDF, GIF, ZIP), maksimal 1000 file per tipe dan batas ukuran per file (20 MB untuk gambar, 50 MB untuk PDF, 100 MB untuk ZIP). File yang terfragmentasi tidak akan pulih utuh.
- **Strings** hanya mengekstrak teks ASCII (bukan UTF-16 yang umum dipakai Windows).
- **Hex viewer** menampilkan maksimal 64 KB sekali tampil.
- Dexter tidak menggantikan tool profesional seperti Autopsy atau FTK. Ia dibuat sebagai toolkit yang ringan dan cepat.
- Dikembangkan dengan lingkungan Linux sebagai acuan. Warna terminal memakai kode ANSI.

---

## Catatan Keamanan dan Etika

- **Bekerja pada salinan.** Selalu analisis salinan (dibuat dengan `dd`/`dcfldd`/FTK Imager), bukan barang bukti asli. Dexter tidak menulis ke image sumber, tetapi semua hasil ekstraksi ditulis ke direktori kerja.
- **Catat hash sebelum dan sesudah** analisis (menu Hash file) untuk menunjukkan bahwa barang bukti tidak berubah.
- Semua perintah dijalankan **tanpa shell** (`subprocess` dengan daftar argumen), sehingga input pengguna tidak bisa disisipkan sebagai perintah shell. Input offset, inode, nama plugin, dan hash juga divalidasi.
- Gunakan Dexter hanya pada perangkat dan data milikmu sendiri atau yang secara hukum kamu berwenang untuk memeriksanya.
- File hasil carving atau recovery bisa mengandung malware. Jangan dibuka sembarangan; gunakan virtual machine atau lingkungan terisolasi.

---

## Pemecahan Masalah

| Masalah | Penyebab dan solusi |
|---------|---------------------|
| `'fls' not found` (atau tool lain) | Tool belum terpasang. Jalankan perintah instalasi di atas. |
| `Cannot determine file system type` | Offset salah. Jalankan `MMLS` dulu dan pakai nilai **Start** partisi yang benar. |
| `File not found!` | Nama file salah, atau file tidak ada di direktori kerja. Cek dengan **List File**. |
| `Offset must be a number!` | Offset harus berupa angka (sektor), tanpa spasi atau satuan. |
| `Invalid inode number!` | Inode harus berbentuk seperti `123` atau `123-128-1` (NTFS). |
| `Volatility 3 not found` | Jalankan `pip install volatility3` dan pastikan `vol` ada di `PATH`. |
| Error plugin Volatility | Pastikan plugin sesuai OS dump (`windows.*` untuk Windows, `linux.*` untuk Linux). |
| Binwalk extract tidak menghasilkan apa-apa | Tidak ada signature yang cocok, atau butuh tool ekstraksi tambahan (misalnya `unzip`, `squashfs-tools`). |
| `dexter: command not found` | `~/.local/bin` belum ada di `PATH`. Ulangi Langkah 2 sesuai shell-mu, lalu buka terminal baru. Cek dengan `echo $PATH`. |
| `Permission denied` saat menjalankan `dexter` | File belum executable. Jalankan `chmod +x ~/.local/bin/dexter`. |
| `dexter` masih menjalankan versi lama | Ada salinan lain yang lebih awal di `PATH`. Cek dengan `which -a dexter` (fish: `type -a dexter`). |

---

## Struktur Menu

```
MENU UTAMA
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
│   ├── 2 File type ├── 5 EXIF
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
| 1.2.1 | perbaikan bug dan perubahan pada pertanyaan yang ambigu |
| 1.2 | Memory Forensic (Volatility 3), laporan HTML, JLS, BLKLS, hash set lookup (hfind) |
| 1.1 | FSSTAT, ISTAT, FFIND, IFIND, DELETED, RECOVER, TIMELINE, IMG_STAT; menu Binwalk; menu File Analysis (hash, tipe file, strings, hex, EXIF, carving); log aksi |
| 1.0 | MMLS, FLS, ICAT |

---

## Lisensi

GNU General Public License v3.0
