# Reynold Agus — quiet night

Satu halaman, satu file. Langit malam bergerak: bintang berkelip, meteor jatuh
(otomatis + saat layar diketuk), kereta malam lewat dengan jendela menyala,
tiang listrik, kunang-kunang, dan ilalang yang bergoyang.

- `index.html` — seluruh situs (HTML + CSS + Canvas), tanpa dependency build.
- `og-cover.jpg` — gambar kartu preview 1200x630 untuk Instagram / WhatsApp.
- `tools/make_og.py` — skrip pembuat `og-cover.jpg` (butuh Pillow).

## Ganti link Instagram

Cari baris ini di `index.html` lalu ubah `href`-nya:

```html
<a class="card" href="https://www.instagram.com/" target="_blank" rel="noopener">
```

## Jalankan lokal

```bash
python -m http.server 8080
```

Buka http://localhost:8080
