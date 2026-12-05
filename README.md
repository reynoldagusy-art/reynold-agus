# Reynold Agus — quiet hours

Satu halaman, satu file. Langit yang mengikuti jam di HP: pagi dengan burung
melintas dan kabut, siang terang, sore cahaya emas, malam dengan bintang,
meteor, dan kereta terakhir yang jendelanya menyala.

- `index.html` — seluruh situs (HTML + CSS + Canvas), tanpa dependency build.
- `og-cover.jpg` — gambar kartu preview 1200x630 untuk Instagram / WhatsApp.
- `tools/make_og.py` — skrip pembuat `og-cover.jpg` (butuh Pillow).

## Lagu

"Helios" — haruka nakamura feat. LUCA, diputar lewat pemutar YouTube mini
(152px) di kiri bawah. Iframe YouTube **baru dibuat setelah tombol ▶ ditekan**,
jadi halaman tetap ringan saat pertama dibuka. Tidak ada file audio di repo.

Untuk mengganti lagu: ubah satu baris di `index.html`:

```js
var YT_ID = '7oTqxphu6Yc';
```

## Cuaca (opsional)

Halaman meminta izin lokasi sekali, lalu mengambil cuaca dari Open-Meteo
(tanpa API key). Kalau hujan: butir air jatuh di layar dan suara hujan
terdengar. Kalau izin ditolak atau offline, semuanya tetap jalan normal.

## Ganti link Instagram

```html
<a class="card" href="https://www.instagram.com/" target="_blank" rel="noopener">
```

## Jalankan lokal

```bash
python -m http.server 8080
```

Buka http://localhost:8080
