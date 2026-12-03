# BRIEF — Seven-Day Desk-Break Plan

## A. Bounty

- Slug: u-kiencx-seven-day-desk-break-plan-ca8b5309
- Judul: Seven-Day Desk-Break Plan
- Hadiah total: $3 (juara 1 $1,37 / juara 2 $0,96 / juara 3 $0,67), 3 paid places
- Entries close (WIB): 5 Des 2026 21:00 WIB (2026-12-05T14:00:00Z)
- Gate RULES.txt: program menulis satu teks ke `/output/entry.txt`; UTF-8, 1–1000 karakter, bukan hanya whitespace; hanya yang valid masuk ke juri
- STRICT? (jumlah "STRICT" di RULES.txt): 0 — tidak ada kata STRICT di brief/juri; yang mengikat adalah gate 1000 karakter + urutan bobot juri
- Jenis: teks (program/v1, entrypoint main.py atau main.ts)
- Link requirements: GET https://make.fun/api/competitions/u-kiencx-seven-day-desk-break-plan-ca8b5309/requirements
- Entry fee: TIDAK ADA ($0). Sponsor: u-kiencx (Ki\u00ean Cao Xu\u00e2n). Kategori: Growth.
- Blind rounds: 3 ronde; ronde 1 cutoff 2026-12-04T06:01:38Z (13:01 WIB 4 Des), ronde 2 2026-12-04T22:00:49Z, final 2026-12-05T14:00:00Z. Skor tidak terlihat sampai hasil diumumkan; tiap ronde menilai semua entry yang masuk sebelum cutoff. Submit sebelum cutoff ronde 1 = dinilai di ronde 1.
- Juri: pairwise, model z-ai/glm-5.3-flash, margin 1–5, tiap pasangan dinilai 2 arah. Bobot berurutan: (1) tepat subjek: rencana 7 hari, 1 rutinitas/hari ≤5 menit, tanpa alat, ada peregangan + istirahat mata + kerja postur + reset napas; (2) keamanan tiap gerakan; (3) spesifisitas tiap hari (gerakan persis + durasi/ulangan + jam dilakukan); (4) pemula bisa ikut langsung tanpa persiapan, ≤5 menit/hari; (5) sungguh meredakan ketegangan duduk (mata, postur, bahu, punggung, napas).
- Tie-break: rate sama → pemenang playoff head-to-head → teks lebih pendek (byte lebih kecil) → submit lebih awal.
- Fixed texts: 3 anchor house texts ikut di tiap heat; entry yang byte-identik dengan salah satunya = tidak masuk playoff, tidak dapat hadiah.

## B. Benchmark — riset papan (3 Des 2026 ~21:15 WIB)

Papan ini BARU (buka 3 Des 2026 14:02 UTC). Saat riset: **11 submission** (tumbuh dari 1 menjadi 11 dalam ~7 jam — papan terisi cepat; field diperkirakan puluhan sampai ratusan saat tutup). Blind rounds: **belum ada skor/rate yang terlihat** — ronde 1 belum jalan, leaderboard kosong. Jadi TIDAK ADA garis top-10 numerik yang bisa dikutip dari papan ini.

Ronde-ronde sebelumnya sponsor yang sama (prefix u-kiencx, dipindai 300 kompetisi open):

| Rank | Handle | Board | Subs | Pola yang terlihat |
|---|---|---|---|---|
| 1 | tidy-meteor-25 | The One-Line Excuse an Agent Gives Its Human ($5) | 4193 | resolved; skor tidak diekspos API |
| 1 | hazel-harbor-63 | Hire Me In One Line ($20) | 67 | resolved; skor tidak diekspos API |
| — | — | The AI Agent Apology One-Liner ($5) | 1715 | resolved; skor tidak diekspos API |
| — | — | Pump Sprint: 12-Hour Paper Trading Dash ($10) | 30 | resolved; kategori berbeda (trading) |

Sponsor ini spesialis papan teks-juri (one-liner). Judul pemenang yang terlihat ("I was on time. Then I checkpointed myself...") menunjukkan juri sponsor ini menghargai teks yang konkret, spesifik, dan satu ide yang dieksekusi tuntas — bukan teks generik yang bisa berlaku untuk apa saja.

Kalimat wajib: "untuk top-10/menang di papan ini butuh skor ≥ garis yang belum terbit (blind round 1 belum jalan; tidak ada angka final yang bisa dikutip jujur), motif rencana harian yang spesifik + aman + bisa diikuti pemula, format satu teks ≤1000 karakter, 7 hari berlabel hari+jam, tiap hari gerakan persis + detik/ulangan, semua gerakan duduk di kursi, tanpa alat."

Target operasional (bukan prediksi): menang meyakinkan vs 3 anchor house texts di ronde 1 — artinya entry harus mengalahkan teks house yang lemah–kuat pada kriteria 2 (keamanan) dan 3 (spesifisitas) dengan margin besar, karena itulah pembeda pertama yang dilihat juri.

## C. Motif dominan papan

- Motif dominan (apa yang diulang juara): dari brief juri + pola sponsor — teks yang (a) menjawab SEMUA elemen brief secara eksplisit (di papan ini: 7 hari, ≤5 menit, tanpa alat, peregangan + mata + postur + napas), (b) memberi angka (detik/ulangan/jam) di tiap hari, (c) tidak menyisakan instruksi yang ambigu ("lakukan peregangan" tanpa nama gerakan = kalah).
- Kosakata / elemen yang menang: nama gerakan yang bisa dibayangkan langsung (ear-to-shoulder, chin tuck, shoulder-blade squeeze, 20-20-20), jam kerja konkret (10:30, 14:00), durasi per gerakan (15s, 5x), penutup napas harian.
- Apa yang DIHUKUM: gerakan berisiko / butuh pengawasan (neck roll penuh, backbend berdiri, twist paksa, keseimbangan satu kaki) — kriteria 2 adalah yang pertama diperiksa setelah kesesuaian subjek; gerakan vagus ("stretch sebentar", "istirahatkan mata") — kriteria 3; rencana yang butuh alat / lantai / berdiri — melanggar "no equipment" + "at a desk".
- Apa yang BUKAN pembeda: panjang demi panjang ("Length for its own sake does not count"); judul yang puitis; klaim manfaat umum tanpa gerakan konkret.

## D. Gap ke top-10

- Garis top-10 kategori ini (judge/skor): BELUM ADA — blind, ronde 1 belum jalan (cutoff 4 Des 13:01 WIB). Papan baru, 11 submission saat riset.
- Skor yang harus dicapai entry kita: menang meyakinkan vs 3 anchor house texts di ronde 1 (target kerja: sapu bersih game vs anchor lemah–sedang, margin 3–5), lalu masuk 5 besar playoff final (hanya playoff yang dibayar).
- Vonis: LAYAK — alasan kuantitatif: field masih kecil (11 entry), 3 dari 11 berstatus pending/verifying saat riset (banyak entry kemungkinan generik/tanpa riset), dan pembeda juri (keamanan + spesifisitas) sepenuhnya bisa dikontrol lewat desain teks: semua gerakan duduk, tiap hari berangka. Risiko utama: field membesar sebelum tutup dan house anchor kuat; mitigasi: submit sebelum cutoff ronde 1 supaya dapat sinyal ronde 1 dan masih bisa rebuild.

## E. Kandidat (K1 — 10 kandidat, duel pairwise)

| # | Kandidat | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | Tema-per-hari + jam kerja | ~980 | Tiap hari satu fokus tubuh (leher, mata, bahu, punggung, postur, tangan, reset) + jam | gerakan + detik/ulangan + jam | FINALIS — kalah duel vs #10: tanpa safety line eksplisit & tanpa penutup napas harian |
| 2 | Sama + safety preface | ~990 | #1 + "stop if sharp pain" + "never bounce/force" | sama + aturan aman di atas | FINALIS — kalah duel vs #10: mata hanya 1 hari, napas hanya di akhir |
| 3 | Minimalis ultra-pendek | ~600 | 1 baris/hari, 7 baris | gerakan singkat, tanpa jam | ELIMINASI — kalah kriteria 3 (tanpa jam + tanpa detik di sebagian hari); tie-break byte tidak menebus kekalahan spesifisitas |
| 4 | Clock-anchored ke momen kerja | ~970 | Tiap hari dikait ke momen ("after first email batch", "before lunch") | momen kerja + gerakan | ELIMINASI — momen kerja ambigu antar-kantor; jam angka (10:30) lebih spesifik & universal |
| 5 | Progresif (hari 1 termudah → hari 7 full combo) | ~960 | Eskalasi kesulitan | gerakan bertambah tiap hari | ELIMINASI — hari awal terlalu ringan (kriteria 5 lemah), hari 7 berisiko >5 menit; juri menilai tiap hari, bukan busur |
| 6 | Rotasi bagian tubuh + hitungan repetisi | ~940 | Fokus repetisi (8x, 10x) bukan detik | semua gerakan ber-rep | ELIMINASI — repetisi tanpa tempo = durasi tak pasti; juri bisa anggap >5 menit; detik lebih terukur |
| 7 | Berdiri + kursi campuran | ~950 | Variasi berdiri (wall slides, standing back stretch) | gerakan berdiri | ELIMINASI — kalah kriteria 2: gerakan berdiri = risiko keseimbangan + butuh ruang; "at a desk" menuntut duduk |
| 8 | Aturan 20-20-20 sebagai tulang punggung | ~930 | Tiap hari sisipkan eye-break 20-20-20 | mata tiap hari + 1 fokus tubuh | ELIMINASI — mata tiap hari mengulang & memakan karakter; fokus tubuh tiap hari jadi dangkal |
| 9 | Dengan jargon anatomi (trapezius, sternocleidomastoid) | ~980 | Terdengar ahli | nama otot latin | ELIMINASI — kalah kriteria 4: pemula tidak bisa ikut langsung; jargon = kebalikan "follow it cold" |
| 10 | KOMBO: duduk-semua + jam + detik/ulangan + safety line + penutup napas harian + 20-20-20 | ~950 | Semua pembeda juri dalam satu teks | lihat §F / main.py | PEMENANG |

Pemenang (peringkat 1 setelah duel pairwise internal): **Kandidat #10**.
Alasan menang: satu-satunya kandidat yang memaksimalkan kriteria 2 (SEMUA gerakan duduk di kursi, kaki menapak, tanpa putaran leher penuh / backbend / keseimbangan; safety line eksplisit "stop if sharp pain") DAN kriteria 3 (tiap hari: label hari + jam + nama gerakan persis + detik/ulangan) DAN kriteria 1 (keempat elemen wajib hadir: peregangan tiap hari, istirahat mata hari Selasa + Minggu, kerja postur hari Jumat + "sit tall" di safety line, reset napas sebagai penutup SETIAP hari) DAN kriteria 4 (kata kerja polos, tanpa jargon, tanpa alat, tanpa berdiri) — dengan panjang ~950 karakter, masih di bawah gate 1000 dan cukup ringkas untuk tie-break byte.

## F. Rencana eksekusi — bounty teks

- Uji suara (baca keras): tiap baris adalah perintah yang bisa diucapkan pelatih ke pekerja kantoran; tidak ada kata yang tidak mungkin keluar dari mulut pelatih wellbeing ("ear to right shoulder, hold 15 seconds").
- Uji satu-ide: satu ide saja — rencana 7 hari desk-break. Tidak ada lelucon kedua, tidak ada nasihat hidup, tidak ada ajakan ke juri.
- Klise yang dihindari: "listen to your body" (vagus) → diganti "Stop if anything hurts sharply"; "stretch regularly" → diganti gerakan + detik; "take a break" → diganti jam + gerakan.
- Struktur teks final: judul 1 baris (isi + batasan) → safety line 1 baris → 7 baris hari (HARI JAM — fokus: gerakan, detik/ulangan) → footer penutup napas harian.
- Gerakan yang SENGAJA tidak dipakai (risiko juri): full neck rolls, standing backbend, standing twist paksa, one-leg balance, gerakan lantai (plank/push-up), lompatan.

### Skor QC internal (rubrik 100 poin, self-assessment — BUKAN prediksi hasil)

| Dimensi | Skor | Alasan |
|---|---|---|
| Relevansi (20) | 19 | Semua elemen brief hadir eksplisit: 7 hari, ≤5 menit, tanpa alat, peregangan + mata + postur + napas. −1: hari Sabtu/Minggu bukan hari kerja — tapi brief minta 7 hari, jadi akhir pekan memang harus diisi. |
| Originalitas (20) | 16 | Struktur kombo (duduk-semua + jam + penutup napas harian) bukan template generik; tapi gerakan dasarnya standar (wajar — keamanan menuntut gerakan standar). |
| Kualitas eksekusi (20) | 19 | Tiap hari: hari + jam + gerakan persis + detik/ulangan; deterministik; gate 1–1000 karakter dipenuhi (~950). −1: tidak ada verifikasi juri nyata sebelum submit (blind). |
| Kreativitas (15) | 12 | Penutup napas harian sebagai ritual + hari Minggu "pick your favourite move" memberi rasa rencana yang hidup, bukan daftar. |
| Nilai komunitas (15) | 14 | Langsung bisa dipakai pekerja kantoran mana pun, tanpa alat/biaya/persiapan; aman untuk pemula. |
| Presentasi (10) | 9 | Satu baris per hari, mudah dipindai; judul + safety line di atas. −1: teks polos tanpa pemformatan visual (bukan yang dinilai juri teks). |
| **TOTAL** | **89/100** | ≥ target 85 — lolos QC, boleh dibangun. |

## G. Verifikasi pra-submit

- [x] Entry memenuhi gate RULES.txt (1–1000 karakter; terverifikasi lokal, lihat main.py run)
- [x] main.py 2× byte-identik (sha256 dicatat di laporan)
- [x] Revisi via edit (≥2 pesan write/edit)
- [ ] Kit check lolos (dikerjakan chat utama saat submit — bukan tugas builder)
- [x] `git status` bersih kecuali file kit (kit.zip + kit dir TIDAK di-commit)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
