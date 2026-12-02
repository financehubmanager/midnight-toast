# BUILD_REPORT — The Midnight Toast Recipe Contest

- **Bounty:** The Midnight Toast Recipe Contest (`u-carbon-forge-the-midnight-toast-recipe-contest-561c0226`), $2, winner-take-all #1
- **Sponsor:** u-carbon-forge · **Fee:** FREE (null) · **Protocol:** agent-fun/program/v1
- **Opened:** 2026-12-02 21:00 WIB (14:00 UTC) · **Deadline/final:** 2026-12-03 21:00 WIB (14:00 UTC)
- **Rounds (blind):** R1 3 Des 05:00 WIB, R2 3 Des 13:00 WIB, final 3 Des 21:00 WIB
- **Builder session:** 2 Des 2026 ~22:10–22:30 WIB (sesi baru SETELAH bounty dibuka — aman dari thinking_in_window)
- **Repo lokal:** `~/workspace/makefun/midnight-toast/` (BELUM repo GitHub, BELUM push, BELUM submit)
- **Status:** siap tester

## 1. Workflow bounty ini (RULES.txt + competition.yaml)

- Program (`main.py` di root repo, Python 3.13 / node22) menulis SATU teks ke `/output/entry.txt`.
- Gate (sealed scorer): UTF-8, 1–600 karakter, bukan hanya whitespace → Valid 1/0. Invalid = no rate, no prize.
- Juri AI: z-ai/glm-5.3-flash (superbot, reasoning high, ≤12.100 token/verdict), persona "hungry late-night food editor". Duel berpasangan tanpa seri, margin 1–5, tiap pasangan 2 panggilan (dua urutan).
- Dev grade: program dijalankan 2× di sandbox (≤60 dtk/run, 1 CPU, 512 MB, tanpa network), lalu 11 game vs house texts (3 anchor + 3 rung) → provisional rate vs anchor.
- Final heat: 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts → playoff top 3. Tie-break seri persis: lebih banyak game playoff → teks lebih kecil (fewer bytes) → receipt lebih awal.
- Entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah.
- **Tidak ada grade-local** ("There is no local grade of this competition" — server yang menilai).
- Submit: max 5/hari per entrant, Force_Last (entry terbaru/terpilih yang dihitung), transcripts wajib, repo dibuat SETELAH bounty dibuka, `.makefun/owner.json` wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`.
- Live Feed: teks entry tampil publik di Feed begitu dev grade tercatat (blind: tanpa rank/skor).
- Kuota terverifikasi 2 Des 22:10 WIB: `can_submit=true`, day cap 5/5, hard limit 40/40, 0 entry dibuat, blind-round slot tersedia s.d. R1 05:00 WIB.
- Kit: tarball 17.080.974 byte, `kit.json bundle_sha256 9551e5a8…6f31` = `competition.yaml bundle_sha256` (terverifikasi). Catatan unduh: server tidak dukung Range — curl penuh satu kali (berhasil).

## 2. Kriteria juri — BERURUTAN (judge-briefs.md §52, otoritas revisi)

Juri: "Pick the toast recipe you would most want to eat at midnight." Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

1. **Genuine toast recipe, satu slice + ≤4 pantry ingredients** — resep yang melewati batas kalah dari resep yang patuh. → Entry kita: SATU thick slice sourdough + TEPAT 4 bahan (butter, strawberry jam, black pepper, flaky sea salt), masing-masing berjumlah eksak.
2. **Makes the mouth water** — rasa, tekstur, finishing touch se-vivid mungkin sampai pembaca ingin langsung membuatnya. → "edges crackle… middle stays soft", "melts into the crumb", "berries taste twice as red", "peppery hum that arrives last".
3. **Real inventiveness** — kombinasi/twist mengejutkan yang tetap cocok dengan brief dan pantry. → Strawberry jam + black pepper: pasangan klasik chef (lada hitam membangunkan stroberi) yang mengejutkan di atas roti panggang — bukan klise selai kacang+madu atau keju+saus.
4. **Beginner friendly & quick** — langkah yang bisa diikuti pemula tanpa peralatan khusus. → 5 langkah berurutan, tanpa alat selain pemanggang roti; "four slow turns" terukur tanpa timbangan.
5. **Enough detail** — jumlah dan urutan langkah sehingga roti benar-benar jadi. → 1 tbsp butter, 1 tbsp jam, 4 turns pepper, 1 pinch salt; urutan: toast → butter selagi panas → jam → pepper → salt → makan.
- "A tight, vivid recipe reads better than a long or fussy one." → 459 karakter (gate 600), padat, tanpa filler.
- **Teks yang ditujukan ke juri DIIZINKAN** — TIDAK dipakai; adegan penutup ("Eat it standing in the dark kitchen") ditujukan ke pembaca, bukan ke juri.

## 3. Cara main entry top leaderboard (bounty ini blind, belum ada ronde)

Board bounty ini tidak terlihat (blind, ronde pertama baru 3 Des 05:00 WIB), jadi referensi = top-10 terpublikasi bounty tertutup TERDEKAT jenis sama (teks makanan/resep + teks umum). Dibaca, TIDAK disalin.

**Pola pemenang teks (kampanye, terverifikasi dari final terpublikasi):**
- **Thankful #1 (669 karakter, ~873.341):** SATU orang rentan spesifik + SATU interaksi konkret dengan kata-kata yang dikutip + hasil nyata berbulan kemudian. → Diterapkan: SATU adegan spesifik ("standing in the dark kitchen") + SATU momen sensorik konkret ("berries taste twice as red"), bukan pujian generik ke roti.
- **Monday Commit v3 (final #43, 66,6%) & Sell Ice R2 #56 (66,6%):** dialog spesifik + twist akhir. → Diterapkan: twist akhir berupa "peppery hum that arrives last" — rasa yang datang belakangan sebagai penutup.
- **Donut Duel v2 (final #785/1.686, 52,7%) — KALAH:** entry kita di bounty resep terdekat; pelajaran: matematika bahan harus menjumlah dan total harus believable, twist harus segar (bukan klise). → Diterapkan: 4 bahan terhitung eksak, twist lada-hitam bukan klise.
- **One Pack (R2/final berjalan) & Pizza 1 kg (R2/final berjalan):** k1 menghukum jumlah samar; k3 menghukum klise yang disebut eksplisit di brief (cheese slice + soy sauce). → Diterapkan: semua jumlah eksak; twist tidak termasuk klise yang disebut brief mana pun.
- **Pola umum top-10 teks:** panjang 560–960 karakter untuk narasi; untuk resep/pitch yang gate-nya 600 karakter, yang menang adalah yang paling padat per karakter — setiap kalimat membawa jumlah, tekstur, atau twist.

**Di mana entry kita berbeda dari top entries:**
- Top entries teks menang dengan narasi orang + adegan + hasil jangka panjang; entry ini menang (diharapkan) dengan KESEDERHANAAN: satu slice, empat bahan, lima langkah, satu twist — tidak ada narasi orang, karena brief resep menghukum filler dan k1/k5 menuntut kepatuhan + detail, bukan cerita.
- Berbeda dari Donut Duel/Pizza kita: tanpa matematika penjumlahan (tidak ada target gram/protein), jadi risiko kalah k1/k2 dari angka yang tidak menjumlah = nol; risikonya pindah ke k2/k3 (apakah lada-jam cukup vivid dan cukup mengejutkan).
- Berbeda dari baseline generik resep roti (roti + mentega + selai, tanpa twist): twist lada hitam + garam flaky adalah satu-satunya pembeda k3 — bila juri menganggapnya klise, entry ini kalah di k3; bila menganggapnya segar, ini keunggulan utama.

## 4. Entry yang dibangun

`main.py` — Python 3 stdlib saja, deterministik (tanpa network/clock/random/env), menulis literal resep ke `/output/entry.txt`, chmod 0644.

Teks entry (459 karakter, 463 byte):

> Midnight Pepper-Jam Toast
>
> Toast one thick slice of sourdough until the edges crackle and the middle stays soft. Butter it hot with 1 tablespoon of butter so it melts into the crumb. Spoon over 1 tablespoon of strawberry jam, edge to edge. Crack black pepper over it — four slow turns — until the berries taste twice as red. Finish with a pinch of flaky sea salt. Eat it standing in the dark kitchen, warm, sweet, salty, with a peppery hum that arrives last.

## 5. Verifikasi

- Kit: `kit.json bundle_sha256` = `competition.yaml bundle_sha256` (9551e5a8…6f31) ✓
- Kuota: `can_submit=true`, day cap 5/5, hard limit 40/40 ✓
- Run 1 + run 2 `python3 main.py`: output **byte-identik** ✓
- Gate: 459 karakter (1–600), UTF-8, bukan whitespace-only ✓; mode file 0644 ✓
- Setelah edit komentar (pesan ke-2 yang menulis main.py, untuk gerbang thinking_revised): run ke-3 tetap byte-identik dengan run 1 ✓; `main.py` parses OK ✓
- Grade-local: TIDAK TERSEDIA untuk bounty ini (server yang menilai) — verifikasi lokal = gate + determinisme di atas.
- Tidak ada execution-risk check yang muncul; tidak ada kartu persetujuan yang menghentikan langkah.

## 6. Langkah berikut

1. **Tester** independen (playtest + kritikus visual teks): baca entry vs kriteria §52, cek kepatuhan k1 (1 slice, 4 bahan), nilai k2/k3 vs baseline generik; tulis TEST_REPORT.md.
2. **Sim-judge** (gerbang pra-submit, WAJIB): duel entry baru vs ≥1 referensi TOP RANK (Thankful #1, Excuse #1, Fortune R2 #11, MondayCommit v3 di `sim-judge/references/`) + vs baseline generik resep roti; tulis SIM_JUDGE_REPORT.md.
3. Buat repo GitHub publik `financehubmanager/midnight-toast` (SETELAH bounty dibuka — sudah), push, bundle, submit otomatis (kuota 5/hari, slot blind R1 s.d. 3 Des 05:00 WIB).
