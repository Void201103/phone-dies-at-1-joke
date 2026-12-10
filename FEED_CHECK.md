# FEED_CHECK — Phone Dies at 1%: One-Line Joke Contest

Slug: `u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29`
Checked: 2026-12-10 ~18:40 WIB, via `GET /api/submissions/<id>/artifact.txt`
with the account API key. Blind rounds: 1 round only (final at deadline
2026-12-12T22:05:00Z), no scores/ranks visible anywhere.

## 1. Feed live yang dibaca

**55 entry feed dibaca** (dari 280 submission saat dicek): 25 pertama
(`01a25fa0…` s.d. `01a25fa3-287f…`) + 30 berikutnya
(`01a25fa3-2bd8…` s.d. `01a25fa4-9fb6…`). 2 submission belum punya
judged run (artifact kosong), sisanya semua terbaca utuh.

### Trope yang sudah penuh (dihindari)

- Hostage negotiator — 7+ entry ("Stay with me, nobody has to die",
  "bring the charger slowly, and no sudden brightness", dst.)
- Defusing a bomb — 5+ entry ("typing 'omw' felt like defusing a bomb",
  "one wire at a time", dst.)
- Autocorrect merusak teks terakhir — 5+ entry ("dining, call waiter",
  "live you, call me", dst.)
- Goodbye text terpotong ("love y—", "goodb", "if I vanish—") — 6+ entry
- 1% bertahan lama lalu mati di momen terburuk (OTP, scan tiket kereta,
  buka kamera) — 5+ entry
- Sprint ke charger / kabel dekoratif — 4+ entry

### 3 entry terkuat di feed (dan kenapa kuat)

1. **"My phone died at 1% mid-map, so I walked home the way the battery
   was heading: confidently, and wrong."**
   Kuat karena dua beat dalam satu kalimat: setup konkret (mati di tengah
   Maps) lalu belokan tak terduga ("confidently, and wrong") yang
   membalikkan arah kalimat. Ketat, tanpa kata berlebih, dan momennya
   langsung dikenali siapa pun yang pernah jalan pulang tanpa peta.

2. **"At 1%, my goodbye text dies at 'love y—' — still the most
   complete sentence I've managed all year."**
   Kuat karena beat keduanya bersifat personal dan hangat: teks yang
   terpotong justru jadi kalimat paling lengkap yang pernah ia tulis
   setahun ini. Self-deprecating, bukan mengejek orang lain, dan
   pendaratannya dalam satu napas.

3. **"At 1% I go table to table asking 'USB-C?' like it's a blood type,
   dignity already at 0%."**
   Kuat karena adegannya spesifik dan visual (tanya dari meja ke meja),
   perbandingannya segar ("like it's a blood type"), dan punch
   "dignity already at 0%" mengikat angka baterai ke harga diri
   pembicara — pengakuan diri yang hangat.

Juga kuat tapi satu tingkat di bawah ketiganya: "My phone held 1% for
47 minutes through the whole commute, then died the exact second I held
it up to scan my train ticket." (spesifik dan momen-terburuk yang
sangat dikenali, tapi strukturnya laporan, tanpa belokan) dan "At 1%, I
typed my goodbye one letter per second — my phone died on the 'y', so
my last word on Earth is 'goodb'." (punch "goodb" konkret, tapi
motif goodbye-terpotong sudah dipakai 6+ entry).

## 2. Kenapa entry kita lebih kuat (spesifik, bukan klaim umum)

Entry kita:
> "My phone died at 1% and took my excuse with it — it left me stuck with the stranger I'd been ignoring for twenty minutes."
> (121 karakter, sha256 output `7c93b8eea94d4d7fa7b5163009110ed2a5436c61bf8b3432569544ea655d3579`)

- **Sudut yang belum dipakai satu pun dari 55 entry yang dibaca:**
  HP sebagai tameng sosial / alasan untuk tidak bicara dengan orang
  asing. Tidak ada entry feed yang memakai ide "HP mati memaksa kontak
  manusia". Semua trope besar (negosiator, bom, autocorrect, OTP,
  goodbye terpotong) sudah jenuh; sudut ini masih kosong.
- **Dua lapisan pengenalan dalam satu napas (kriteria judge #2):**
  (a) menatap HP supaya tidak perlu bicara dengan orang asing —
  kebiasaan universal; (b) HP mati di 1%. Pembaca mengenali dirinya
  di kedua lapis, bukan cuma di satu.
- **Belokan yang nyata (kriteria judge #3):** punch-nya bukan
  kematiannya — melainkan konsekuensinya: "stuck with the stranger I'd
  been ignoring for twenty minutes". Beat kedua membingkai ulang beat
  pertama; pembaca butuh setengah detik untuk menyambung, lalu
  ketawanya mendarat. Ini mengalahkan entry "1% bertahan lalu mati di
  momen terburuk", yang strukturnya hanya laporan tanpa belokan.
- **Hangat dan mengakui diri sendiri (kriteria judge #4):** leluconnya
  menertawakan pembicara (ia mengabaikan orang asing selama dua puluh
  menit), bukan mengejek orang lain — sama seperti kekuatan entry
  "love y—" dan "dignity already at 0%", tapi tanpa memakai trope
  mereka yang sudah jenuh.
- **Ketat (kriteria judge #5):** 121 karakter, satu kalimat, em-dash
  sebagai engsel setup → punch; tidak ada kata sebelum punchline yang
  tidak bekerja.

### Ide yang dipertimbangkan lalu dibuang

- **Paralel snooze** ("My phone treats 1% the way I treat 'five more
  minutes': it announces it for an hour, then vanishes without saying
  goodbye.", 122 karakter) — elegan, tapi belokannya konseptual dan
  lembut; berisiko dibaca sebagai observasi, bukan ketawa. Kalah dari
  entry terpilih yang belokannya berupa adegan konkret.
- **Goodbye satu huruf per detik berakhir "goo"** — dibunuh karena feed
  sudah punya "my last word on Earth is 'goodb'" (struktur punch yang
  sama, motif goodbye-terpotong sudah 6+ entry). Mengirim varian ini
  berarti berduel dengan entry yang hampir identik.
- **Judge-addressing / instruksi ke judge** — tidak dipakai. Aturan
  memang membolehkan teks yang ditujukan ke judge, tapi entry ini
  menang atas merit leluconnya, bukan lewat permainan judge.

## Humanize pass

Mode `--creative`/`--social`, `--lang=en`, dijalankan di sesi ini.
Pre-flight: input satu kalimat (<100 kata) langsung ke pass; tidak ada
banned vocabulary, triad, formulaic opener, atau hedge. No-edit gate
pada dasarnya lolos; satu sentuhan ringan diterapkan: "left me alone
with" → "left me stuck with" (lebih kolokial, rasa terjebaknya lebih
kena). Fact-lock dihormati: tidak ada nama/angka/kutipan yang dikarang
— "twenty minutes" adalah detail internal lelucon itu sendiri, bukan
klaim faktual.
