# Hermes Dashboard - Cara Masuk

Dashboard Hermes di VPS, dibuka dari browser Mac lewat internet (tanpa SSH).

**URL**: https://publishing-scholar-trailer-declaration.trycloudflare.com
**Username**: roy
**Password**: tgl1dPsbVI9H4sYJCJJkefgUxBAq6oDR

## Cara pakai
1. Buka URL di atas di browser Mac.
2. Login pakai username + password di atas.
3. Selesai.

## Kalau URL tidak bisa dibuka
Tunnel bisa berganti URL kalau service-nya di-restart. Cek URL terbaru:
```
bash ~/dashboard_url.sh
```

Ganti password sendiri:
```
hermes dashboard password --username roy
```

## Catatan
- Dashboard = service `hermes-dashboard.service` (port 9119, bind 0.0.0.0, wajib login).
- Akses dari internet = `cfdash.service` (cloudflared quick tunnel).
- Password ini juga berlaku untuk Webapp gateway.
- Jaga halaman ini: password = kunci admin VPS (bisa buka terminal + baca .env).
