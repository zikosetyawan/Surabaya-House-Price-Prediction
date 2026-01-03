import streamlit as st
import pandas as pd
import pickle

# =========================
# Load model & artifacts
# =========================
with open("./src/model_rf_baseline.pkl", "rb") as f:
    model = pickle.load(f)

with open("./src/common_kecamatan.pkl", "rb") as f:
    common_kecamatan = pickle.load(f)

# =========================
# Helper functions
# =========================
def preprocess_input(df):
    """
    Cleaning ringan & penyelarasan fitur
    (BUKAN preprocessing training)
    """
    df = df.copy()

    # Normalize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Group kecamatan
    if "kecamatan" in df.columns:
        df["kecamatan"] = df["kecamatan"].apply(
            lambda x: x if x in common_kecamatan else "Other"
        )

    return df


def format_rupiah(x):
    return f"Rp {int(x):,}".replace(",", ".")

# =========================
# Streamlit Prediction UI
# =========================
def run_predict():
    st.subheader("House Price Prediction")

    with st.form(key="house_price_form"):

        kecamatan = st.selectbox(
            "Kecamatan",
            sorted(common_kecamatan + ["Other"])
        )

        luas_tanah = st.number_input("Luas Tanah (m²)", min_value=10, value=100)
        luas_bangunan = st.number_input("Luas Bangunan (m²)", min_value=10, value=120)

        kamar_tidur = st.number_input("Jumlah Kamar Tidur", min_value=1, value=3)
        kamar_mandi = st.number_input("Jumlah Kamar Mandi", min_value=1, value=2)

        jumlah_lantai = st.number_input("Jumlah Lantai", min_value=1, value=1)
        daya_listrik = st.selectbox("Daya Listrik (VA)", [900, 1300, 2200, 3500])

        sertifikat = st.selectbox(
            "Jenis Sertifikat",
            [
                "SHM - Sertifikat Hak Milik",
                "HGB - Hak Guna Bangunan",
                "Lainnya (PPJB,Girik,Adat,dll)"
            ]
        )

        kondisi_properti = st.selectbox(
            "Kondisi Properti",
            [
                "Unfurnished",
                "Butuh Renovasi",
                "Sudah Renovasi",
                "Bagus",
                "Bagus Sekali"
            ]
        )

        ruang_makan = st.selectbox("Ruang Makan", ["Ya", "Tidak"])
        ruang_tamu = st.selectbox("Ruang Tamu", ["Ya", "Tidak"])

        hadap = st.selectbox("Arah Hadap", ["Utara", "Selatan", "Timur", "Barat"])
        sumber_air = st.selectbox("Sumber Air", ["PDAM", "Sumur", "Lainnya"])
        terjangkau_internet = st.selectbox("Akses Internet", ["Ya", "Tidak"])
        hook = st.selectbox("Posisi Hook", ["Ya", "Tidak"])
        lebar_jalan = st.selectbox("Lebar Jalan", ["Sempit", "Sedang", "Lebar"])

        submitted = st.form_submit_button("Predict Price")

    if submitted:
        # Build inference DataFrame (lengkap)
        data_inf = {
            "kecamatan": kecamatan,
            "luas_tanah": luas_tanah,
            "luas_bangunan": luas_bangunan,
            "kamar_tidur": kamar_tidur,
            "kamar_mandi": kamar_mandi,
            "jumlah_lantai": jumlah_lantai,
            "daya_listrik": daya_listrik,
            "sertifikat": sertifikat,
            "kondisi_properti": kondisi_properti,
            "ruang_makan": ruang_makan,
            "ruang_tamu": ruang_tamu,
            "hadap": hadap,
            "sumber_air": sumber_air,
            "terjangkau_internet": terjangkau_internet,
            "hook": hook,
            "lebar_jalan": lebar_jalan
        }

        df_inf = pd.DataFrame([data_inf])

        # Preprocess & predict
        df_model_input = preprocess_input(df_inf)
        prediction = model.predict(df_model_input)[0]

        # Guardrail sederhana (opsional tapi aman)
        if prediction < 0:
            prediction = abs(prediction)

        st.success(
            f"💰 Estimasi Harga Rumah: **{format_rupiah(prediction)}**"
        )

if __name__ == "__main__":
    run_predict()