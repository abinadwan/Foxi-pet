<div align="center">

# Foxi · فوكسي

**Pendamping AI animasi untuk ChatGPT Work**

<img src="../../mudaqqiq-idle-preview.gif" alt="Diam" width="240">

[Unduh sprite V2](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png)

[English](../../README.md) · [العربية](./README.ar.md) · [简体中文](./README.zh-CN.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [हिन्दी](./README.hi.md) · [Türkçe](./README.tr.md) · **Bahasa Indonesia**

</div>

## Tentang

Foxi adalah rubah animasi kecil yang penuh rasa ingin tahu untuk ChatGPT Work. Ini adalah pendamping visual, bukan model AI terpisah, plugin, atau mesin pelaksana tugas.

| Spesifikasi | Nilai |
| --- | --- |
| Versi sprite | V2 |
| Format | PNG transparan |
| Dimensi | 1536 × 2288 piksel |
| Ukuran berkas | 3,117,916 byte (sekitar 2,97 MiB) |
| Status animasi | 9 |
| Arah pandangan | 16 |

## Pemasangan

### ChatGPT Work di web

1. [foxi-v2.png](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png) — Unduh PNG asli tanpa mengubah ukuran atau formatnya.
2. [ChatGPT](https://chatgpt.com/) — Buka ChatGPT dan masuk ke akun.
3. Buka pengaturan yang ditunjukkan di bawah. **Settings → Personalization → Pet → Select pet → Upload pet**.
4. Pada dialog unggah, isi nama Foxi, deskripsi opsional di bawah, dan pilih berkas sprite.

   - **Pet name:** Foxi
   - **Pet description (optional):** Foxi adalah rubah animasi ceria untuk ChatGPT Work karya ABINADWAN, dengan sembilan status animasi dan enam belas arah pandangan.
   - **Sprite sheet:** `foxi-v2.png`

5. Klik Upload lalu pilih Foxi di pemilih peliharaan.
6. Buka percakapan Work yang didukung untuk melihat peliharaan.

> Kompatibilitas: dialog unggah yang diamati selama proyek menerima PNG atau WebP transparan berukuran 1536 × 1872 (V1) atau 1536 × 2288 (V2), hingga 20 MiB. Beberapa versi dokumentasi web resmi hanya mencantumkan V1. Pastikan dialog Anda secara eksplisit mendukung V2; jika tidak, berkas dapat ditolak. Jangan mengubah ukurannya sembarangan. Ketersediaan bergantung pada akun, ruang kerja, dan antarmuka. Keberhasilan pemasangan belum diuji secara independen di sini.

Tidak perlu mengekstrak ZIP, menulis kode, atau memasang plugin untuk mengunggah peliharaan.

### Aplikasi desktop ChatGPT

Instalasi lokal direkomendasikan untuk desktop. Pemelihara proyek telah mengonfirmasi pemuatan lokal pada Windows; skrip baru menggunakan metode yang sama. Pemuatan di aplikasi macOS belum diuji. Unduh dan tinjau skrip sesuai sistem Anda, buka PowerShell atau Terminal di folder unduhan, lalu jalankan perintah yang sesuai. Mulai ulang aplikasi, pilih Foxi di Settings → Pets jika tersedia, lalu gunakan /pet. Peliharaan yang sudah ada tidak ditimpa. Instalasi web dan desktop mungkin tidak tersinkronisasi.

Nama Foxi sebelumnya adalah Mudaqqiq. Sprite utama kini bernama `foxi-v2.png`; ID peliharaan lokal dipertahankan demi kompatibilitas. Instalasi yang sudah ada tidak ditimpa dan mungkin tetap menampilkan nama lama.

- [Penginstal Windows](../../scripts/install-windows.ps1) — `.\install-windows.ps1`
- [Penginstal macOS](../../scripts/install-macos.sh) — `bash ./install-macos.sh`

[Instalasi terperinci dan pemecahan masalah](../../docs/installation.md) · [OpenAI Pets](https://learn.chatgpt.com/docs/pets)

## Pratinjau

| Gerakan | Diam |
| --- | --- |
| <img src="../../mudaqqiq-motion.gif" alt="Gerakan" width="320"> | <img src="../../mudaqqiq-idle-preview.gif" alt="Diam" width="160"> |

- [Lembar bingkai animasi](../../mudaqqiq-contact-sheet.png)
- [Enam belas arah pandangan](../../mudaqqiq-directions.png)
- [Bingkai diam](../../mudaqqiq-stills.png)
- [Lembar sprite V2 lengkap](../../foxi-v2.png)

## Berkas proyek

Tujuh arsip asli telah diekstrak ke folder yang dapat dijelajahi; ZIP asli tetap tersedia untuk diunduh. Arsip memuat aset akhir, karya seni sumber, instruksi generasi, bingkai hasil ekstraksi, pratinjau, dan laporan validasi.

| Bagian | Berkas hasil ekstraksi | Arsip asli |
| --- | --- | --- |
| 1 | [Jelajahi](../../extracted/mudaqqiq-project-01/) | [ZIP](../../mudaqqiq-project-01.zip) |
| 2 | [Jelajahi](../../extracted/mudaqqiq-project-02/) | [ZIP](../../mudaqqiq-project-02.zip) |
| 3 | [Jelajahi](../../extracted/mudaqqiq-project-03/) | [ZIP](../../mudaqqiq-project-03.zip) |
| 4 | [Jelajahi](../../extracted/mudaqqiq-project-04/) | [ZIP](../../mudaqqiq-project-04.zip) |
| 5 | [Jelajahi](../../extracted/mudaqqiq-project-05/) | [ZIP](../../mudaqqiq-project-05.zip) |
| 6 | [Jelajahi](../../extracted/mudaqqiq-project-06/) | [ZIP](../../mudaqqiq-project-06.zip) |
| 7 | [Jelajahi](../../extracted/mudaqqiq-project-07/) | [ZIP](../../mudaqqiq-project-07.zip) |

## Kualitas dan validasi

[Laporan kualitas lokal](../../mudaqqiq-quality.json)

Laporan mencatat validasi berhasil tanpa kesalahan, dengan peringatan mengenai transisi arah pandangan dan transparansi. SHA-256 sprite yang divalidasi tercantum di bawah. Laporan tidak menjamin penerimaan oleh semua klien ChatGPT.

```text
88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee
```

## Pengembangan dan validasi

Jalankan pemeriksaan hanya-baca berikut dari akar repositori menggunakan Python 3. Pemeriksaan memverifikasi PNG yang diterbitkan, checksum, piksel alfa, metadata tata letak, dan kecocokan tujuh arsip dengan salinan yang diekstrak. Pemeriksaan ini tidak mengulangi QA visual historis atau menguji pemasangan langsung.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_project.py
```

[Arsitektur](../../ARCHITECTURE.md) · [Catatan perubahan](../../CHANGELOG.md) · [Kontribusi](../../CONTRIBUTING.md) · [Aksesibilitas](../../ACCESSIBILITY.md) · [Keamanan](../../SECURITY.md) · [Daftar periksa rilis](../../docs/release-checklist.md)

## Lisensi

Perangkat lunak asli berlisensi MIT; karya seni asli berlisensi CC BY 4.0 sejauh pembuat berhak memberikan lisensi. Lihat informasi lisensi dan atribusi untuk cakupan dan pengecualian materi pihak ketiga. [Lisensi dan atribusi](../../LICENSING.md).

## Pemecahan masalah

| Masalah | Yang perlu diperiksa |
| --- | --- |
| Unggahan ditolak | Dukungan V2, dimensi asli, format PNG, dan batas 20 MiB. |
| Opsi peliharaan tidak ada | Ketersediaan Pets dan Work untuk akun serta ruang kerja. |
| Animasi tidak terlihat | Buka percakapan Work yang didukung; di desktop, bangunkan peliharaan dan periksa pengaturan pengurangan gerakan. |
| Berkas salah | Unduh lembar sprite asli, bukan GIF atau ZIP. |

## Kredit

Dibuat oleh [ABINADWAN](https://github.com/abinadwan).

Proyek peliharaan khusus independen, bukan produk resmi OpenAI.

[Panduan resmi peliharaan](https://learn.chatgpt.com/docs/pets) · [Laporkan masalah](https://github.com/abinadwan/Foxi-pet/issues)
