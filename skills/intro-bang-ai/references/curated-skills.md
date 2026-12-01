# Daftar skill kurasi - AI for Normal People

Daftar ini dibaca oleh skill `intro-bang-ai` saat mencari skill untuk pembaca. Setiap skill di sini sudah dibaca SKILL.md-nya dan dicek: lisensi, script, dan kecocokan untuk pengguna Claude di web/desktop.

Format tiap baris: `nama | untuk kebutuhan apa | link folder | catatan`

Arti catatan:
- **siap** → bisa langsung di-zip dan di-upload.
- **perlu dirapikan** → description lebih dari 200 karakter (batas upload Claude.ai). Tawarkan versi rapi: description dipendekkan, isi lain tidak diubah.
- **khusus Claude Code** → butuh terminal atau program yang terinstal di komputer. Jangan rekomendasikan ke pengguna web/desktop.

## Menulis & komunikasi

## Kerja kantoran & dokumen

## Usaha / UMKM

Sumber: [julisman/founder-id](https://github.com/julisman/founder-id) (MIT). Paket 18 skill untuk menguji dan menjalankan usaha di Indonesia (angka Rupiah, aturan Indonesia). Beberapa skill di paket ini memakai sub-agent dan saling bergantung, jadi hanya yang bisa berdiri sendiri yang dimasukkan di sini.

- founder-indonesia | referensi pajak, perizinan, payroll, biaya pembayaran, dan kalender penjualan di Indonesia | https://github.com/julisman/founder-id/tree/main/skills/founder-indonesia | perlu dirapikan (description ~690 karakter). Angka pajak dan izin tetap dicek ke akuntan atau sumber resmi.
- founder-cfo | hitung unit economics, titik impas (break-even), dan proyeksi tahun pertama | https://github.com/julisman/founder-id/tree/main/skills/founder-cfo | perlu dirapikan. Ada script Python bawaan (tanpa internet).
- founder-id (paket lengkap) | validasi ide usaha sampai rencana launch | https://github.com/julisman/founder-id | khusus Claude Code (sub-agent dan skill saling bergantung).

## Belajar

## Produktivitas pribadi

Sumber: [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) (MIT, resmi dari tim Obsidian). Cocok untuk yang mencatat di Obsidian. Claude membuat file-nya, lalu user menyimpannya ke vault.

- obsidian-markdown | menulis catatan Obsidian dengan wikilink, callout, embed, dan properties | https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-markdown | perlu dirapikan (description 262 karakter). Tanpa script.
- obsidian-bases | membuat tampilan database di Obsidian (file .base) dengan filter dan formula | https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-bases | perlu dirapikan (270 karakter). Tanpa script.
- json-canvas | membuat mind map atau papan visual di Obsidian Canvas (file .canvas) | https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/json-canvas | perlu dirapikan (~225 karakter). Tanpa script.
- obsidian-cli, obsidian-headless | mengelola vault dari command line | https://github.com/obsidianmd/obsidian-skills | khusus Claude Code.

## Video & audio

- ffmpeg-skill | edit video dan audio: potong, caption, atur volume, ekspor untuk platform | https://github.com/kajisho5/ffmpeg-skill | khusus Claude Code (butuh FFmpeg dan Python terinstal, dijalankan dari terminal). MIT.

## Referensi (bukan skill)

Situs yang bisa disarankan sebagai bahan rujukan. Tidak di-install; cukup kirim link-nya atau minta Claude membukanya saat mengerjakan tugas terkait.

- The Component Gallery | contoh komponen UI dari banyak design system, supaya desain tidak terasa generik | https://component.gallery/ | situs referensi, tidak ada lisensi penggunaan ulang yang tertulis.

---
Terakhir diperbarui: 2026-12-01
