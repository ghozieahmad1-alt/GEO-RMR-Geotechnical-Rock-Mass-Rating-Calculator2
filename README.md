# Kalkulator Rock Mass Rating (RMR)

Aplikasi web berbasis **Streamlit** untuk menghitung nilai *Rock Mass Rating* (RMR) dari lima parameter lapangan, lengkap dengan klasifikasi massa batuan, rekomendasi penyangga, visual penampang batuan, dan grafik bobot parameter.

> Tugas Besar Berpikir Komputasional — Kelompok 1

## Fitur

- Input 5 parameter: UCS, RQD, spasi kekar, kondisi permukaan kekar, dan kondisi air tanah
- Perhitungan skor total RMR (0–100)
- Klasifikasi batuan Kelas I–V beserta rekomendasi penyangga terowongan
- Visualisasi penampang massa batuan (digambar dengan Pillow)
- Grafik distribusi bobot tiap parameter

## Cara Menjalankan

```bash
# 1. Clone repo
git clone https://github.com/<username>/kalkulator-rmr.git
cd kalkulator-rmr

# 2. (Opsional) buat virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependensi
pip install -r requirements.txt

# 4. Jalankan aplikasi
streamlit run app.py
```

Aplikasi akan terbuka di `http://localhost:8501`.

## Klasifikasi RMR

| Total Skor | Kelas | Kategori    |
|-----------:|:-----:|-------------|
| 81 – 100   | I     | Sangat Baik |
| 61 – 80    | II    | Baik        |
| 41 – 60    | III   | Sedang      |
| 21 – 40    | IV    | Buruk       |
| 0 – 20     | V     | Sangat Buruk|

## Deploy Gratis (Streamlit Community Cloud)

1. Push repo ini ke GitHub
2. Buka [share.streamlit.io](https://share.streamlit.io) dan login dengan GitHub
3. Pilih repo ini, *main file path*: `app.py`, lalu klik **Deploy**

## Struktur Proyek

```
kalkulator-rmr/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Anggota Kelompok 1

- (isi nama anggota di sini)
