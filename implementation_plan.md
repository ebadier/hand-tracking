# Implementasi Aplikasi Menggambar dengan Deteksi Tangan (Hand Tracking)

Plan ini bertujuan untuk menambahkan fitur menggambar interaktif menggunakan pergerakan dan gestur tangan pada aplikasi Anda.

## User Review Required

> [!IMPORTANT]
> Harap periksa apakah logika gestur jari yang diusulkan sudah sesuai dengan keinginan Anda.
> - **1 Jari (Telunjuk)**: Mode menggambar.
> - **2 Jari (Telunjuk & Tengah)**: Mode memilih warna dari palet.
> - **3 Jari (Telunjuk, Tengah, Manis)**: Mode penghapus (eraser).
> - **5 Jari (Semua terbuka)**: Reset / Hapus seluruh kanvas.
> - **Tangan tidak terdeteksi**: Mode berhenti menggambar (pause).

## Proposed Changes

Kita akan memodifikasi file utama `main.py` untuk mengintegrasikan logika deteksi jari, kanvas gambar, dan UI (User Interface) warna.

### Hand Tracking Logic & UI

#### [MODIFY] main.py
Perubahan yang akan dilakukan:
1.  **Menambahkan Logika Deteksi Jari Terbuka (`fingers_up`)**:
    *   Membuat fungsi untuk mendeteksi jari mana saja yang sedang terbuka dengan membandingkan koordinat Y dari ujung jari (tip) dengan sendi di bawahnya (pip/mcp).
2.  **Membuat State dan Kanvas**:
    *   Menambahkan variabel state seperti `xp`, `yp` (koordinat sebelumnya untuk menggambar garis).
    *   Menambahkan variabel untuk warna saat ini (default: putih), ketebalan kuas, dan ketebalan penghapus.
    *   Membuat layer gambar terpisah (`canvas_img`) yang transparan/hitam yang nantinya akan ditumpuk (overlay) ke frame kamera.
3.  **Membangun UI Palet Warna**:
    *   Menggambar kotak UI di pojok kanan atas dengan latar belakang gelap.
    *   Menggambar lingkaran untuk opsi warna (Putih, Merah, Hijau, Biru, Kuning, Pink, Ungu) sesuai desain yang diminta.
4.  **Implementasi Mode Berdasarkan Gestur**:
    *   **Pilih Warna (2 Jari)**: Jika telunjuk dan tengah naik, dan koordinat ujung telunjuk berada di area palet warna, maka ubah warna gambar saat ini.
    *   **Gambar (1 Jari)**: Jika hanya telunjuk yang naik, gambar garis dari posisi `(xp, yp)` ke posisi telunjuk saat ini di kanvas.
    *   **Hapus (3 Jari)**: Jika telunjuk, tengah, dan manis naik, gunakan warna hitam/masking tebal pada kanvas untuk menghapus coretan.
    *   **Reset (5 Jari)**: Jika semua jari naik, reset/bersihkan `canvas_img` menggunakan `np.zeros`.
5.  **Penggabungan Visual (Overlay)**:
    *   Menyisipkan `canvas_img` ke atas frame video utama menggunakan teknik masking atau `cv2.addWeighted`.

## Verification Plan

### Manual Verification
1.  Jalankan `main.py` menggunakan Python.
2.  Arahkan telunjuk ke arah kamera, dan gerakkan untuk menggambar garis.
3.  Naikkan telunjuk dan jari tengah, arahkan ke palet warna di kanan atas layar untuk mengubah warna kuas. Pastikan warna terganti.
4.  Naikkan telunjuk, jari tengah, dan jari manis, arahkan ke coretan gambar. Pastikan coretan terhapus.
5.  Buka semua jari tangan (high five), dan pastikan seluruh gambar di kanvas langsung hilang (reset).
6.  Turunkan tangan dari kamera, dan pastikan aplikasi tidak menggambar secara acak.
