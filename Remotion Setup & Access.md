<<<<<<< HEAD
 # Remotion Quick Start

      -## Step 1: VPS (Terminal 1)
      +## Step 1: Masuk ke VPS (Terminal 1)
      +Di Mac terminal, ketik:
       ```bash
       ssh ubuntu@129.226.83.27
      +```
      +Masukkan password.
      +
      +---
      +
      +## Step 2: Jalankan Remotion (di Terminal 1 yang sama, VPS)
      +```bash
       cd ~/my-animation
       npm run dev

    -Tunggu sampai: Server ready - Local: http://localhost:3000 
    +Tunggu sampai keluar:
    +```
    +Server ready - Local: localhost
    +```
     ⚠️  Jangan tutup terminal ini.

    ────────────────────────────────────

    -## Step 2: Mac (Terminal 2 - Tab/Window Baru)
    -Buka terminal BARU (tab baru atau window baru):
    +## Step 3: Buat Terowongan (Terminal 2 - Tab/Window Baru di Mac)
    +Buka terminal BARU (tab baru atau window baru di Mac):

      ─ bash
       ssh -L 3000:localhost:3000 ubuntu@129.226.83.27

    +Masukkan password.
    +⚠️  Jangan tutup terminal ini.

    -Ini buat terowongan (tunnel):
    -- Port 3000 di Mac → diteruskan ke port 3000 di VPS
    -- Setelah login, tunnel aktif
    -- ⚠️  Jangan tutup terminal ini.
    +Ini menghubungkan Mac port 3000 → VPS port 3000 (terowongan).

    ────────────────────────────────────

    -## Step 3: Chrome (Mac)
    +## Step 4: Buka Chrome (Mac)
     Buka Chrome, ketik:

       http://localhost:3000

    -Remotion Studio akan muncul.
    +Remotion Studio siap.

    ────────────────────────────────────

    -## Flow Ringkas
    -1. Terminal 1 (VPS): npm run dev → Server jalan di VPS port 3000
    -2. Terminal 2 (Mac): SSH tunnel → Mac port 3000 connect ke VPS port 3000
    -3. Chrome: localhost:3000 → lewat tunnel → ke Remotion di VPS
    +## Quick Recap
    +1. SSH ke VPS (ssh ubuntu@129.226.83.27)
    +2. Run Remotion (cd ~/my-animation && npm run dev)
    +3. Terminal BARU: tunnel (ssh -L 3000:localhost:3000 ubuntu@129.226.83.27)
    +4. Chrome: http://localhost:3000


 ┊  Done. Catatan sudah rapi — urutan dari SSH masuk VPS sampai buka Chrome jelas.
=======
# Remotion Setup & Access

> ⚠️ Catatan ini sudah dipindah. Lihat **`Cara Masuk VPS.md`** — di situ lengkap:
> cara masuk VPS, cara konek Gallery aset (port 8080), dan cara konek Remotion Studio (port 3000).
>
> Untuk render + upload aset ke Adobe Stock: lihat **`Remotion Adobe Stock.md`**.
>>>>>>> origin/main
