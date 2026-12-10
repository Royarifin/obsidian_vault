CARA KIRIM FILE KE HERMES
=========================

Folder ini pintu masuk file dari kamu ke Hermes (di VPS).

LANGKAH (di Mac kamu):
1. Simpan/copy file (foto, screenshot, PDF, Word, dll) KE FOLDER INI
   (di Obsidian: ~/Documents/Obsidian_Vault/Untuk Hermes/)
2. Buka Obsidian -> Command Palette (Cmd+P) -> cari:
   "Obsidian Git: Commit-and-sync"  (atau "Commit all and push")
3. Tunggu selesai (biasanya beberapa detik)
4. Bilang ke Hermes: "udah gua kirim"

Hermes akan tarik (git pull) dan langsung bisa lihat/gunain file-nya.

CATATAN:
- File gambar (PNG/JPG) -> Hermes bisa LIHAT langsung.
- File Word/Excel/PDF -> Hermes bisa BACA isinya.
- Nama file sebaiknya jelas, contoh: "referensi-desain.png" atau "cv-klien-roy.docx".
- Kalau Obsidian Git belum auto-push, cek Settings -> Obsidian Git
  -> Backup: "Commit-and-sync" / "Push on backup".

Ini jalan dua arah:
- Hermes -> kamu : Hermes taruh file di vault, sync, muncul di Mac kamu.
- Kamu -> Hermes : kamu taruh file di folder ini, push, Hermes tarik.
