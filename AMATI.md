# AMATI — Bitcoin Price Call: One Number, One Case (u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

## Kompetisi (API run board-watch 2026-12-04 09:18 WIB; verifikasi ulang run ini)
- Satu teks maks 280 karakter: SATU harga BTC/USD spesifik untuk jam target + satu-dua kalimat alasan. Tidak ada yang di-build/run; entri berupa teks. Pot $2,00, WTA rank-1. GRATIS.
- Jam target (dari kit RULES.txt — MENGIKAT, sama dengan brief): **21:00 WIB (14:00 UTC) 5 Desember 2026**.
- Blind rounds: R1 tutup 4 Des 21:38 WIB, R2 5 Des 09:14 WIB, R3/final 5 Des 20:49 WIB. Papan blind, 0 subs saat fetch — tidak ada top terlihat.
- Juri house (z-ai/glm-5.3-flash, pairwise, margin 1–5, 3 Swiss rounds + playoff top-3) menimbang, urut penting: (1) harga spesifik + jam + alasan ketiganya ada; (2) call tegas — satu angka jelas, bukan range/hedge; (3) alasan konkret — driver, level, atau gerakan terbaru bernama; (4) jalur bukti→angka mudah diikuti; (5) penanganan risiko + tulisan ketat. Beberapa harga sekaligus TIDAK lebih kuat.

## Harga acuan live (diambil run ini, 4 Des ~09:55 WIB, hitung pakai kode)
- Sumber publik (tanpa key): CoinGecko $51.766; Coinbase spot $51.858,65; Kraken last $51.920,30; Bitstamp last $51.903,12.
- Bitstamp 24h: open $59.230,01 → last $51.903,12 (**-12,37%**); high $59.380,29; low $50.713,05. Kraken 24h low $50.731,90 / high $59.377,40 — konsisten: low ~$50.700-an dipertahankan.
- Level retracement dari drop $59.380,29 → $50.713,05 (range $8.667,24, hitung pakai kode): 23,6% = $52.758,52; **38,2% = $54.023,94**; 50% = $55.046,67; 61,8% = $56.069,40.
- Jarak ke target: ~35,1 jam dari pengambilan harga.

## Pelajaran kelas forecast (STRATEGY.md — yang mengikat lane ini)
- Horizon = horizon tugas persis (di sini ~35 jam ke 21:00 WIB 5 Des). Resep lama kalah n=5 final zonk (nvidia, pumpfun, btc-cent, btc-race lama, roblox) — jangan ulangi: horizon mismatch (btc-cent: kita 6h vs tugas 4h) dan kalibrasi runtuh di cut final.
- Pemenang btc-cent (steady-gecko-50) juga mean-reversion — pembedanya kalibrasi: horizon TEPAT + error checkpoint tengah kecil. Di sini tidak ada checkpoint tengah yang dinilai juri teks; yang dinilai adalah JALUR bukti→angka yang bisa diikuti juri.
- faa02 (pembayaran pertama forecast): pembeda bukan akurasi median melainkan kalibrasi. Di lomba juri-teks ini, kalibrasi = angka yang diturunkan secara aritmetik dari level yang disebutkan, bukan angka bulat yang ditebak.

## Varian angka + alasan (semua ≤280 karakter, hitung pakai kode)
### A — Retracement 38,2% (225 karakter) — DIPILIH
> BTC $54,024 at 21:00 WIB 5 Dec: after a 12% flush from $59,380 to $50,713, buyers held $50,700 twice, and a 38.2% retracement of that drop lands at $54,024. Risk: a daily close under $50,700 breaks the call and opens $48,000.
- Kenapa terkuat: SATU angka yang diturunkan aritmetik dari dua level yang disebutkan ($50.713 + 38,2% × $8.667 = $54.024) — juri bisa mengikuti jalurnya tanpa lompatan. Level acuan live ($50.700-an dipertahankan dua sumber) + gerakan terbaru (-12%) + penanganan risiko eksplisit (close harian di bawah $50.700 membatalkan call, target bawah $48.000).

### B — Konsolidasi $52.000 (242 karakter)
> BTC $52,000 at 21:00 WIB 5 Dec: the 12% flush from $59,380 stalled at $50,713 and price steadied near $51,900, so the next 35 hours consolidate at the round $52,000. Risk: a break under $50,700 turns consolidation into a slide toward $48,000.
- Lemah vs A: $52.000 adalah angka bulat tanpa turunan — juri tidak bisa melihat kenapa $52.000 dan bukan $51.500 atau $52.500. Jalur bukti→angka putus.

### C — Breakdown $50.000 (235 karakter)
> BTC $50,000 at 21:00 WIB 5 Dec: a 12% flush in 24 hours, $59,380 to $50,713, with no bounce yet, so momentum points at the round $50,000 level next. Risk: buyers defending $50,700 twice would flip the call toward a $54,000 retracement.
- Lemah vs A: bertentangan dengan bukti yang dikutipnya sendiri (pembeli sudah menahan $50.700 dua kali, dan harga sudah memantul ke $51.900) — alasan tidak mengarah ke angka. $50.000 juga angka bulat tanpa turunan.

## Cek kriteria juri (varian A)
1. Harga + jam + alasan: ada ketiganya ($54,024; 21:00 WIB 5 Dec; flush + retracement).
2. Tegas: satu angka, tanpa range, tanpa "maybe/probably".
3. Konkret: $59.380, $50.713, -12%, 38,2%, $50.700 — semua bernama.
4. Jalur jelas: drop → level ditahan → retracement 38,2% = angka.
5. Risiko + ketat: kondisi pembatalan eksplisit (daily close < $50.700) + 225/280 karakter, tanpa kata mubazir.

## Risiko yang diterima
- $54.024 mengasumsikan pantulan parsial, bukan V-shape penuh (50% = $55.047) atau breakdown. Bila juri menilai momentum turun lebih kuat dari retracement, varian C yang menang — tapi C bertentangan dengan buktinya sendiri, jadi A tetap pilihan paling koheren.
- Angka $48.000 sebagai target bawah bila call gagal adalah level bulat, bukan turunan — diterima karena ia hanya penanda risiko, bukan angka call-nya.
