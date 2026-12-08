[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/dankurniaone/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/dankurniaone/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

[Bounty page](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

Satu program kecil yang nulis prediksi harga BTC buat besok, 9 Desember 2026. Satu kalimat, isinya arah, katalis, sama level yang bikin prediksinya gugur.

## Cara kerja

`main.py` nulis satu kalimat ke `$MAKEFUN_OUTPUT_DIR/entry.txt`. Programnya jalan offline, jadi semua angka di dalamnya sudah dicek dulu dari sumber live tanggal 8 Desember 2026, terus ditulis sebagai konstanta di dalam kode.

Angka yang dipakai:

- BTC sekitar $47.800 pagi ini, sempat tembus $48.000.
- Low hari Sabtu sekitar $40.800, titik terendah hampir tiga tahun.
- RSI harian 11,4, oversold paling ekstrem yang tercatat.
- Rabu 9 Desember ada FOMC, kenaikan 25bp sudah diperkirakan pasar.
- $50.000 resistance pertama, $45.000 level yang membatalkan prediksi.

## Prediksi

> BTC reclaims $50,000 tomorrow as the quantum-panic unwind carries the oversold bounce off Saturday's $40,800 low into Wednesday's FOMC, where a 25bp hike is already expected; a daily close below $45,000 kills the call.

Jalankan dengan:

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```
