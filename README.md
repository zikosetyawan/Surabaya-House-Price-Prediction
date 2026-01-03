# Surabaya House Price Prediction

---

## Repository Outline
```
1. README.md                 - Dokumentasi dan penjelasan project
2. modeling_and_eda.ipynb    - Notebook EDA, feature engineering, modeling, dan evaluasi
3. inference.ipynb           - Notebook untuk uji coba inference menggunakan data baru
4. dataset/
   ├── dataset_raw.csv       - Dataset asli harga rumah Surabaya
   └── dataset_inference.csv - Dataset contoh untuk proses inference
5. deployment/
   ├── src/
   │   ├── streamlit.py      - Main Streamlit app (UI routing)
   │   ├── eda.py            - EDA visualization untuk deployment
   │   ├── predict.py        - Logic inference dan prediksi harga
   │   ├── model_rf_baseline.pkl
   │   ├── common_kecamatan.pkl
   │   └── final_features.pkl
   ├── requirements.txt      - Daftar dependency untuk deployment
6. url.txt                   - URL dataset dan deployment

```

---

## Problem Background
Harga properti di Surabaya sangat bervariasi dan dipengaruhi oleh banyak faktor, seperti lokasi (kecamatan), luas tanah dan bangunan, kondisi properti, legalitas, serta fasilitas pendukung. Variasi ini sering menyulitkan calon pembeli, penjual, maupun analis properti dalam menentukan estimasi harga yang wajar.  
Oleh karena itu, diperlukan sebuah pendekatan berbasis data untuk memodelkan hubungan antara karakteristik properti dan harga rumah guna menghasilkan estimasi harga yang lebih objektif dan konsisten.

---

## Project Output
Output dari project ini adalah:
1. Model Machine Learning Regression untuk prediksi harga rumah
2. Notebook analisis (EDA, modeling, dan evaluasi)
3. Notebook inference untuk data baru
4. Web application berbasis Streamlit yang memungkinkan user melakukan prediksi harga rumah secara interaktif

---

## Data
Dataset yang digunakan merupakan dataset harga rumah di Surabaya yang diperoleh dari sumber publik (Kaggle).  
Karakteristik data secara umum:
1. Berisi data properti rumah di Surabaya
2. Terdiri dari fitur numerik dan kategorikal
3. Memiliki missing values pada beberapa kolom
4. Memiliki high-cardinality feature pada kolom lokasi (kecamatan)
5. Dataset inference disediakan sebagai contoh input data baru untuk prediksi

---

## Method
Project ini menggunakan pendekatan Supervised Learning – Regression dengan tahapan utama sebagai berikut:
1. Exploratory Data Analysis (EDA)
2. Feature Engineering
    - Handling missing values
    - Handling high-cardinality categorical features
    - Outlier handling (training set only)
    - Feature selection
    - Feature scaling dan encoding menggunakan ColumnTransformer
3. Model Training dan Evaluation
    - KNN Regressor
    - Support Vector Regressor (SVR)
    - Decision Tree Regressor
    - Random Forest Regressor
    - AdaBoost Regressor
4. Model Evaluation menggunakan:
    - MAE
    - RMSE
    - R² Score
5. Model Deployment menggunakan Streamlit  

Model Random Forest Regressor (baseline) dipilih sebagai model final karena memberikan performa terbaik dan generalisasi yang lebih stabil dibandingkan model hasil tuning.

---

## Stacks
1. Programming Language: Python
2. Data Processing: Pandas, NumPy
3. Machine Learning: Scikit-Learn
4. Visualization: Matplotlib, Seaborn
5. Deployment: Streamlit
6. Model Serialization: Pickle

---

## Reference
1. Dataset: Kaggle – [Surabaya House Price](https://www.kaggle.com/datasets/hanselds/surabaya-housing-dataset)
2. Deployment: [Streamlit Web Application](https://huggingface.co/spaces/zikosetyawan/Surabaya-House-Price-Prediction)
3. Tools & Libraries:
    - https://scikit-learn.org/
    - https://streamlit.io/

---
