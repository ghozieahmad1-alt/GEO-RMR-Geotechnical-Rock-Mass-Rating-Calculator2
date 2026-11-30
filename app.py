import streamlit as st
from PIL import Image, ImageDraw
import time

st.set_page_config(page_title="Kalkulator RMR", layout="wide")

st.title("Kalkulator Rock Mass Rating (RMR)")
st.write("Tugas Besar Berpikir Komputasional - Kelompok 1")
st.write("---")

# Fungsi menggambar penampang retakan batuan menggunakan library gambar dasar (Pillow)
def buat_gambar_batuan(ucs, skor_spasi, skor_kondisi, skor_air):
    lebar, tinggi = 500, 180

    # 1. Warna dasar batuan berdasarkan kekerasan UCS
    if ucs > 100:
        warna_batu = (71, 85, 105)      # Abu-abu gelap (batuan keras)
    elif ucs > 25:
        warna_batu = (100, 116, 139)    # Abu-abu sedang
    else:
        warna_batu = (120, 113, 108)    # Kecokelatan (batuan lunak)

    gambar = Image.new("RGB", (lebar, tinggi), warna_batu)
    kuas = ImageDraw.Draw(gambar)

    # 2. Jumlah garis retakan berdasarkan spasi kekar
    if skor_spasi == 20:
        jumlah_garis = 2
    elif skor_spasi == 15:
        jumlah_garis = 4
    elif skor_spasi == 10:
        jumlah_garis = 7
    elif skor_spasi == 8:
        jumlah_garis = 11
    else:
        jumlah_garis = 16

    # 3. Ketebalan & warna garis berdasarkan kondisi permukaan kekar
    if skor_kondisi == 30:
        tebal = 2
        warna_garis = (30, 41, 59)      # Garis tipis rapat
    elif skor_kondisi >= 20:
        tebal = 3
        warna_garis = (51, 65, 85)
    elif skor_kondisi == 10:
        tebal = 5
        warna_garis = (146, 64, 14)     # Cokelat (terisi lempung tipis)
    else:
        tebal = 8
        warna_garis = (180, 83, 9)      # Cokelat tebal (lempung lunak / terbuka)

    # Menggambar garis retakan menyilang dengan perulangan for
    jarak = lebar // (jumlah_garis + 1)
    for i in range(1, jumlah_garis + 1):
        x = i * jarak
        kuas.line([(x, 0), (x + 50, tinggi)], fill=warna_garis, width=tebal)
        if i % 2 == 0:
            kuas.line([(x + 35, 0), (x - 45, tinggi)], fill=warna_garis, width=tebal)

    # 4. Efek genangan & tetesan air tanah
    if skor_air == 10:      # Lembap
        kuas.rectangle([(0, tinggi - 15), (lebar, tinggi)], fill=(56, 189, 248))
    elif skor_air == 7:     # Basah
        kuas.rectangle([(0, tinggi - 30), (lebar, tinggi)], fill=(2, 132, 199))
    elif skor_air == 4:     # Menetes
        kuas.rectangle([(0, tinggi - 45), (lebar, tinggi)], fill=(2, 132, 199))
        for t in range(40, lebar, 70):
            kuas.ellipse([(t, 90), (t + 6, 98)], fill=(224, 242, 254))
    elif skor_air == 0:     # Mengalir
        kuas.rectangle([(0, tinggi - 65), (lebar, tinggi)], fill=(3, 105, 161))
        for t in range(30, lebar, 55):
            kuas.ellipse([(t, 70), (t + 7, 80)], fill=(224, 242, 254))

    return gambar


kolom_kiri, kolom_kanan = st.columns([1, 1.2], gap="large")

with kolom_kiri:
    st.subheader("Parameter Input Lapangan")
    lokasi = st.text_input("Identitas Titik Bor / Lokasi:", "BH-01 Terowongan Akses Timur")

    ucs = st.number_input("1. Kuat Tekan Batuan / UCS (MPa):", min_value=0.0, value=120.0)
    if ucs > 250:
        skor_ucs = 15
    elif ucs > 100:
        skor_ucs = 12
    elif ucs > 50:
        skor_ucs = 7
    elif ucs > 25:
        skor_ucs = 4
    elif ucs > 5:
        skor_ucs = 2
    elif ucs > 1:
        skor_ucs = 1
    else:
        skor_ucs = 0

    rqd = st.number_input("2. Nilai RQD (%):", min_value=0.0, max_value=100.0, value=85.0)
    if rqd >= 90:
        skor_rqd = 20
    elif rqd >= 75:
        skor_rqd = 17
    elif rqd >= 50:
        skor_rqd = 13
    elif rqd >= 25:
        skor_rqd = 8
    else:
        skor_rqd = 3

    pilih_spasi = st.selectbox(
        "3. Jarak Antar Kekar (Spasi):",
        [
            "Sangat Lebar (> 2 m)",
            "Lebar (0.6 - 2 m)",
            "Sedang (200 - 600 mm)",
            "Rapat (60 - 200 mm)",
            "Sangat Rapat (< 60 mm)"
        ],
        index=1
    )
    if pilih_spasi == "Sangat Lebar (> 2 m)":
        skor_spasi = 20
    elif pilih_spasi == "Lebar (0.6 - 2 m)":
        skor_spasi = 15
    elif pilih_spasi == "Sedang (200 - 600 mm)":
        skor_spasi = 10
    elif pilih_spasi == "Rapat (60 - 200 mm)":
        skor_spasi = 8
    else:
        skor_spasi = 5

    pilih_kondisi = st.selectbox(
        "4. Kondisi Permukaan Kekar:",
        [
            "Sangat kasar, tidak menerus, rapat",
            "Agak kasar, celah < 1 mm, agak lapuk",
            "Agak kasar, celah < 1 mm, sangat lapuk",
            "Licin atau terisi lempung < 5 mm",
            "Terisi lempung lunak > 5 mm atau terbuka > 5 mm"
        ],
        index=1
    )
    if pilih_kondisi == "Sangat kasar, tidak menerus, rapat":
        skor_kondisi = 30
    elif pilih_kondisi == "Agak kasar, celah < 1 mm, agak lapuk":
        skor_kondisi = 25
    elif pilih_kondisi == "Agak kasar, celah < 1 mm, sangat lapuk":
        skor_kondisi = 20
    elif pilih_kondisi == "Licin atau terisi lempung < 5 mm":
        skor_kondisi = 10
    else:
        skor_kondisi = 0

    pilih_air = st.selectbox(
        "5. Kondisi Air Tanah:",
        ["Kering", "Lembap", "Basah", "Menetes", "Mengalir"],
        index=1
    )
    if pilih_air == "Kering":
        skor_air = 15
    elif pilih_air == "Lembap":
        skor_air = 10
    elif pilih_air == "Basah":
        skor_air = 7
    elif pilih_air == "Menetes":
        skor_air = 4
    else:
        skor_air = 0

    tombol_hitung = st.button("Hitung Nilai RMR", type="primary", use_container_width=True)

with kolom_kanan:
    st.subheader("Hasil Evaluasi Geoteknik")

    if tombol_hitung:
        with st.spinner("Menghitung pembobotan parameter..."):
            bar = st.progress(0)
            for i in range(100):
                time.sleep(0.01)
                bar.progress(i + 1)
            bar.empty()

        total = skor_ucs + skor_rqd + skor_spasi + skor_kondisi + skor_air

        st.metric(label=f"Titik Pengamatan: {lokasi}", value=f"{total} / 100")

        if total >= 81:
            st.success("Kategori Batuan: Kelas I — Sangat Baik")
            saran = "Penggalian penuh (full face). Tidak memerlukan penyangga sistematis."
        elif total >= 61:
            st.success("Kategori Batuan: Kelas II — Baik")
            saran = "Penggalian penuh. Pasang rockbolt lokal panjang 3 m dengan spasi 2,5 m."
        elif total >= 41:
            st.warning("Kategori Batuan: Kelas III — Sedang")
            saran = "Penggalian bertahap. Pasang rockbolt 4 m (spasi 1,5–2 m) dan shotcrete 50–100 mm."
        elif total >= 21:
            st.error("Kategori Batuan: Kelas IV — Buruk")
            saran = "Penggalian bertahap pendek. Wajib pasang rockbolt rapat, shotcrete tebal, dan penyangga baja."
        else:
            st.error("Kategori Batuan: Kelas V — Sangat Buruk")
            saran = "Sangat rawan runtuh! Wajib pakai penyangga baja berat dan shotcrete tebal."

        st.info(f"Rekomendasi Penyangga: {saran}")

        # Menampilkan visual penampang batuan
        st.write("*Model Penampang Massa Batuan:*")
        gambar_batu = buat_gambar_batuan(ucs, skor_spasi, skor_kondisi, skor_air)
        st.image(gambar_batu, caption=f"Kepadatan Kekar: {pilih_spasi} | Kondisi Air: {pilih_air}", use_container_width=True)

        st.subheader("Distribusi Bobot Parameter")
        data_grafik = {
            "1. UCS (Maks 15)": skor_ucs,
            "2. RQD (Maks 20)": skor_rqd,
            "3. Spasi Kekar (Maks 20)": skor_spasi,
            "4. Kondisi Kekar (Maks 30)": skor_kondisi,
            "5. Air Tanah (Maks 15)": skor_air
        }
        st.bar_chart(data_grafik, horizontal=True)
    else:
        st.write("Masukkan parameter di panel kiri, lalu klik tombol *Hitung Nilai RMR*.")
