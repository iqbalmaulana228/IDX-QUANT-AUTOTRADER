# Panduan Pengguna Windows

## Persiapan
Windows 10/11, Python 3.12+ dan internet saat install/data sync. Instal Python dari sumber resmi, centang Add Python to PATH. Extract folder ke path sederhana (mis. C:\\IDXQuant).

## Instalasi
1. Buka folder proyek.
2. Jalankan `install.bat` dan tunggu hingga selesai.
3. Jalankan `start.bat`; terminal server tetap terbuka.
4. Browser: http://127.0.0.1:8000.

## Import data
Dashboard Data Center: masukkan ticker comma-separated, misalnya `BBCA,BBRI,TLKM,ASII,IHSG`, pilih periode, lalu sync. `IHSG` dipetakan ke `^JKSE`.

CSV alternatif: satu file per ticker di `data/incoming`, format:
```csv
Date,Open,High,Low,Close,Volume
2025-01-02,9000,9100,8950,9050,1234567
```
Tanggal ISO, harga/volume numerik, volume non-negatif, High/Low valid. Import:
```powershell
.venv\\Scripts\\python.exe -m app.cli import-csv --directory data/incoming
```

## Scanner dan strategi
Dashboard Scanner/Market Radar: pilih MOMENTUM, PULLBACK atau BREAKOUT lalu scan. Review score, harga, stop, target dan risiko. Score adalah rule score, bukan probability.

## Backtesting
Pilih ticker, strategi, jalankan test dan review return, drawdown, win rate, profit factor, Sharpe dan expectancy. Test periode berbeda/out-of-sample. OHLCV tidak menggambarkan seluruh kondisi fill nyata.

## Paper account
Simulasi saja: risk gates, lot size, biaya/slippage asumsi, saldo dan ledger SQLite. Tidak ada order broker.

## Daily cycle manual
```powershell
.venv\\Scripts\\python.exe -m app.cli daily-cycle --symbols "BBCA,BBRI,TLKM,ASII,IHSG" --period 5y --strategy MOMENTUM
```
Cycle sync data, manage exits, scan, paper orders, report JSON di `reports/` dan Telegram (jika configured).

## Task Scheduler
```powershell
.\\setup_task.ps1 -Symbols "BBCA,BBRI,TLKM,ASII,IHSG" -StartTime "16:45" -Strategy "MOMENTUM"
```
Pilih waktu setelah sesi sesuai kalender bursa dan timezone lokal. Task tak akan berjalan jika komputer mati atau kebijakan OS membatasi.

## Telegram (opsional)
Bot dibuat lewat BotFather. Set variable:
```powershell
setx IDXQUANT_TELEGRAM_BOT_TOKEN "TOKEN"
setx IDXQUANT_TELEGRAM_CHAT_ID "CHAT_ID"
```
Buka terminal/task baru. Test via API `POST /api/telegram/test`. Jangan commit token.

## API dan backup
Swagger: http://127.0.0.1:8000/docs. Database default `data/idxquant.db`, report `reports/`. Hentikan server sebelum backup database.

## Troubleshooting
- Python tidak ditemukan: install Python dan PATH, buka terminal baru.
- Install gagal: cek internet, permission, versi Python dan terminal error.
- Server tidak terbuka: pastikan start.bat berjalan, cek port 8000.
- Yahoo gagal: request limit, ticker atau jaringan; gunakan CSV fallback.
- Scanner kosong: histori/filter/regime bisa menolak kandidat; jangan memaksa sinyal.
- Telegram gagal: verifikasi bot/token/chat ID dan environment.
- Test: `.venv\\Scripts\\python.exe -m pytest -q`; jangan lanjut automation jika gagal.
