# AI for Normal People - Skills

Kumpulan skill pendamping seri tulisan **AI for Normal People**. Skill pertama: **kenalan-claude**, yang menuntun kamu setup Claude lewat ngobrol santai.

## Apa yang dilakukan `kenalan-claude`?

Claude akan bertanya beberapa hal tentang kamu (satu per satu, dengan pilihan jawaban), lalu membantu:

1. **Kenalan** - bikin profil singkat kamu
2. **Instructions** - menulis teks Instructions yang siap ditempel
3. **Memory** - memilih hal penting yang perlu diingat Claude
4. **Connectors** - menyarankan aplikasi yang sebaiknya disambungkan
5. **Cari skill** - mencarikan 2-3 skill yang cocok dengan pekerjaanmu

Waktu yang dibutuhkan sekitar 10-15 menit.

## Cara install (Claude di web atau desktop app)

1. **Nyalakan code execution.** Buka **Settings > Capabilities**, nyalakan **Code execution and file creation** (di beberapa versi namanya *Create and edit files*).
   <!-- screenshot -->
2. **Download skill-nya.** Buka halaman [Releases](../../releases/latest), download `kenalan-claude.zip`. Jangan di-unzip.
   <!-- screenshot -->
3. **Upload ke Claude.** Buka **Customize > Skills**, klik **+**, pilih **Upload a skill**, lalu pilih `kenalan-claude.zip`.
   <!-- screenshot -->
4. **Pastikan toggle-nya menyala**, lalu buka chat baru dan ketik:

   > kenalan sama Claude

Kalau letak menu di app kamu berbeda, cari menu dengan nama yang mirip.

## Cara install (Claude Code atau agent terminal lain)

```bash
npx skills add has-bi/ai-for-normal-people-skills
```

## Daftar skill kurasi

[`curated-skills.md`](curated-skills.md) berisi skill dari komunitas yang sudah dicek. Skill `kenalan-claude` membaca daftar ini saat mencarikan skill untukmu.

## Kredit

Pola tanya-jawab di bagian Kenalan diadaptasi dari skill [grill-me](https://github.com/mattpocock/skills) karya Matt Pocock (MIT).

## Lisensi

MIT
