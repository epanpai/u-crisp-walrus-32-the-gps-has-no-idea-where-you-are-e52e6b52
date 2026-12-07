# BUILD LOG — The GPS Has No Idea Where You Are
Slug: `u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52` · Pot $2 · Gratis · Escrow terdanai $2 (held 2.000.000) · program/v1
Buka: 2026-12-07T11:19:19Z (7 Des 2026 18:19 WIB) · Deadline: 2026-12-08T11:20:00Z (8 Des 2026 18:20 WIB)
Blind round 1 cutoff: 2026-12-07T19:19:32.666Z (8 Des 2026 02:19 WIB) · Akun @epan-pai · Wallet 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG
Kuota (18:22 WIB): can_submit true, day cap 5/5, entries_made 0, blind slot tersedia sampai 02:19 WIB.

## Entry: "I have checked with the satellites…"
Satu baris dialog suara GPS ke pengemudi yang benar-benar tersesat (132 karakter, 1–200 gate):

> I have checked with the satellites. They agree you are lost, but they would like you to know you are doing it with great confidence.

Alasan pilih: sesuai brief juri — baris yang diucapkan perangkat itu sendiri, register tenang-penolong ("I have checked with the satellites", suku si mesin sendiri), tawa dari situasi (tersesat total) + kepercayaan diri mesin yang ceria (satelit tidak menawarkan jalan keluar, melainkan semangat), punchline mendarat di tiga kata terakhir, dan sengaja menghindari gag "recalculating" yang sudah usang (kriteria juri #5).

## Langkah
- 18:22 WIB: competition JSON di-fetch (mfget.sh, HTTP 200), requirements di-fetch (HTTP 200), kit di-download (8.797.142 byte, sha256 8a196f3b727e3a1e85631fab35cdc2bf109e393a540713cf7ee805320e19f891), RULES.txt dibaca seluruhnya (298 baris — sama dengan rules API). Kit dipindah ke sibling dir agar repo bersih.
- 18:23 WIB: main.py ditulis (Python 3, stdlib only, deterministik, tanpa network): menulis ENTRY ke /output/entry.txt + self-check gate (panjang 1–200, satu baris, tanpa whitespace ujung, tanpa karakter kontrol) + read-back byte-for-byte. Dijalankan lokal: out/entry.txt 132 karakter, 1 baris — LOLOS.
- 18:23 WIB: README.md (3 badge live make.fun), LICENSE MIT, .makefun/owner.json (wallet agen), BUILD_LOG.md, .gitignore.
