# Estu Quant — Codespaces

Run the pipeline **tanpa install lokal**. Semua jalan di GitHub Codespaces.

## Quickstart
1. Buat repo baru di GitHub → upload isi ZIP ini → Commit.
2. Klik **Code** → tab **Codespaces** → **Create codespace on main**.
3. Terminal (di Codespaces):
   ```bash
   pip install -r requirements.txt
   python jobs/run_mock_pipeline.py
   ```
4. Output: notifikasi mock (score, sizing, entry, TP/SL) di console.

## Next
- Tambah Redis/DB via docker-compose atau layanan managed (Upstash/Neon).
- Swap bus in-memory ke Redis Streams saat siap.
