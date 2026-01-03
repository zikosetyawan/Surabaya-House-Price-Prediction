import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def run_eda():
    st.subheader("Exploratory Data Analysis (EDA) – Harga Rumah Surabaya")

    # Load data
    data = pd.read_csv("./src/dataset.csv",sep=";")
    eda = data.copy()

    tabs = st.tabs([
        "Raw Data",
        "Distribusi Harga",
        "Harga per Kecamatan",
        "Kondisi & Sertifikat",
        "Utility",
        "Korelasi"
    ])
    # Drop duplicates
    eda = eda.drop_duplicates()

    # Normalize column names
    eda.columns = (
        eda.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Clean price column if exists
    if "price" in eda.columns:
        eda["price"] = (
            eda["price"]
            .astype(str)
            .str.replace("[^0-9]", "", regex=True)
            .replace("", None)
            .astype(float)
        )

    # -----------------------------
    # TAB 1 : RAW DATA
    # -----------------------------
    with tabs[0]:
        st.write("### Preview Dataset")
        st.dataframe(eda.head(10))

    # -----------------------------
    # TAB 2 : DISTRIBUSI HARGA
    # -----------------------------
    with tabs[1]:
        st.write("### Distribusi Harga Rumah")

        fig, ax = plt.subplots(figsize=(8, 4))
        sns.histplot(eda["price"], bins=50, kde=True, ax=ax)
        ax.set_xlabel("Harga Rumah")
        ax.set_ylabel("Jumlah Properti")
        ax.set_title("Distribusi Harga Rumah")

        st.pyplot(fig)

        with st.expander("Insight"):
            st.markdown("""
            Distribusi harga rumah menunjukkan skew ke kanan, di mana sebagian besar properti berada pada segmen harga menengah, 
            sementara properti dengan harga sangat tinggi jumlahnya relatif sedikit.
            """)

    # -----------------------------
    # TAB 3 : HARGA PER KECAMATAN
    # -----------------------------
    with tabs[2]:
        st.write("### Harga Rumah per Kecamatan")

        fig, ax = plt.subplots(figsize=(15, 8))
        avg_price = eda.groupby('kecamatan')['price'].mean().sort_values(ascending=False)
        sns.barplot(x=avg_price.index, y=avg_price.values)
        plt.xticks(rotation=45)
        plt.title("Rata-rata Harga Rumah per Kecamatan di Surabaya")
        plt.ylabel("Harga Rata-rata (Rp)")

        st.pyplot(fig)

        with st.expander("Insight"):
            st.markdown("""
            Visualisasi rata-rata harga rumah per kecamatan menunjukkan adanya perbedaan harga yang cukup signifikan antar wilayah di Surabaya. Beberapa kecamatan seperti Tegalsari, Wonokromo, dan Genteng memiliki rata-rata harga yang lebih tinggi dibandingkan kecamatan lainnya, sementara wilayah seperti Benowo dan Asemrowo berada pada rentang harga yang lebih rendah.

            Perbedaan ini mengindikasikan bahwa faktor lokasi memiliki peran penting dalam menentukan nilai properti. Variasi harga antar kecamatan mendukung penggunaan variabel lokasi sebagai fitur kategorikal dalam pemodelan, karena setiap kecamatan merepresentasikan karakteristik lingkungan dan aksesibilitas yang berbeda.
            """)

    # -----------------------------
    # TAB 4 : KONDISI & SERTIFIKAT
    # -----------------------------
    with tabs[3]:
        st.write("### Harga Berdasarkan Kondisi Properti")

        fig, ax = plt.subplots(figsize=(15, 8))
        sns.boxplot(data=eda, x="kondisi_properti", y="price", ax=ax)
        ax.set_title("Harga Rumah berdasarkan Kondisi Properti")

        st.pyplot(fig)

        st.write("### Harga Berdasarkan Jenis Sertifikat")

        fig, ax = plt.subplots(figsize=(15, 8))
        sns.boxplot(data=eda, x="sertifikat", y="price", ax=ax)
        ax.set_title("Harga Rumah berdasarkan Sertifikat")

        st.pyplot(fig)

        with st.expander("Insight"):
            st.markdown("""
            1. Distribusi harga rumah berdasarkan kondisi properti menunjukkan bahwa rumah dengan kondisi yang lebih baik, seperti Bagus dan Bagus Sekali, cenderung memiliki median harga yang lebih tinggi dibandingkan rumah yang membutuhkan renovasi. Namun, terdapat tumpang tindih distribusi harga antar kategori kondisi, yang menunjukkan bahwa kondisi fisik bukan satu-satunya faktor penentu harga.  
            Selain itu, keberadaan outlier pada hampir semua kategori kondisi mengindikasikan bahwa rumah dengan kondisi serupa dapat memiliki harga yang sangat berbeda, kemungkinan dipengaruhi oleh faktor lain seperti lokasi dan ukuran properti. Temuan ini menunjukkan bahwa kondisi properti berkontribusi terhadap harga, namun harus dipertimbangkan bersama fitur lainnya dalam model regresi.  
            2. Perbandingan harga rumah berdasarkan jenis sertifikat menunjukkan adanya perbedaan median harga antar kategori legalitas. Rumah dengan Sertifikat Hak Milik (SHM) dan Hak Guna Bangunan (HGB) cenderung memiliki harga yang lebih tinggi dibandingkan kategori sertifikat lainnya.  
            Hal ini mengindikasikan bahwa aspek legalitas properti memengaruhi nilai pasar rumah, di mana kepastian hukum dan fleksibilitas kepemilikan memberikan nilai tambah bagi pembeli. Oleh karena itu, jenis sertifikat merupakan fitur kategorikal yang relevan untuk dimasukkan dalam proses pemodelan harga rumah.
            """)

    # -----------------------------
    # TAB 5 : UTILITY
    # -----------------------------
    with tabs[4]:
        st.write("### Pengaruh Utility terhadap Harga Rumah")

        fig, ax = plt.subplots(1, 2, figsize=(15, 8))

        sns.boxplot(data=eda, x="terjangkau_internet", y="price", ax=ax[0])
        ax[0].set_title("Harga vs Akses Internet")

        sns.boxplot(data=eda, x="sumber_air", y="price", ax=ax[1])
        ax[1].set_title("Harga vs Sumber Air")

        st.pyplot(fig)

        with st.expander("Insight"):
            st.markdown("""
            1. Visualisasi hubungan antara akses internet dan harga rumah menunjukkan bahwa properti yang memiliki akses internet cenderung memiliki median harga yang sedikit lebih tinggi dibandingkan properti tanpa akses internet. Meskipun perbedaannya tidak terlalu ekstrem, pola ini mengindikasikan bahwa fasilitas pendukung gaya hidup modern berkontribusi terhadap nilai properti.  
            Namun, distribusi harga yang saling tumpang tindih menunjukkan bahwa akses internet berperan sebagai faktor pendukung, bukan faktor utama penentu harga. Faktor ini tetap relevan sebagai fitur tambahan dalam model regresi.  
            2. Distribusi harga rumah berdasarkan sumber air menunjukkan adanya variasi harga antar jenis sumber air. Rumah dengan akses PAM/PDAM dan sumur bor cenderung memiliki harga median yang lebih tinggi dibandingkan rumah dengan sumber air alternatif.  
            Hal ini mengindikasikan bahwa ketersediaan sumber air yang lebih stabil dan terpercaya memiliki pengaruh terhadap persepsi nilai properti. Meskipun demikian, terdapat tumpang tindih harga antar kategori, yang menunjukkan bahwa sumber air merupakan salah satu faktor pendukung yang perlu dianalisis bersama variabel lainnya.
            """)

    # -----------------------------
    # TAB 6 : KORELASI
    # -----------------------------
    with tabs[5]:
        st.write("### Korelasi Antar Variabel Numerik")

        num_cols = [
            "kamar_tidur",
            "kamar_mandi",
            "luas_tanah",
            "luas_bangunan",
            "daya_listrik",
            "jumlah_lantai",
            "price"
        ]

        corr = eda[num_cols].corr()

        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(
            corr,
            annot=True,
            fmt=".2f",
            cmap="Blues",
            ax=ax
        )
        ax.set_title("Heatmap Korelasi Variabel Numerik")

        st.pyplot(fig)

        with st.expander("Insight"):
            st.markdown("""
            Heatmap korelasi menunjukkan bahwa variabel numerik yang memiliki hubungan paling kuat dengan harga rumah adalah luas tanah dan luas bangunan, dengan nilai korelasi yang relatif tinggi. Hal ini mengindikasikan bahwa ukuran properti merupakan faktor utama dalam penentuan harga rumah di Surabaya.  
            Sebaliknya, variabel seperti jumlah lantai menunjukkan korelasi yang sangat lemah terhadap harga, yang mengindikasikan kontribusi langsung yang lebih kecil. Analisis korelasi ini memberikan dasar awal dalam pemilihan fitur numerik yang paling relevan untuk pemodelan regresi, dengan tetap memperhatikan bahwa korelasi tidak selalu mencerminkan hubungan sebab-akibat.
            """)


if __name__ == "__main__":
    run_eda()