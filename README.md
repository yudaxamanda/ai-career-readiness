# 📊 AI Career Readiness Dashboard

Sebuah aplikasi _Machine Learning Full-Stack_ yang dirancang untuk memprediksi tingkat kesiapan karier dan risiko kelelahan (_burnout_) mahasiswa. Prediksi ini didasarkan pada metrik perilaku seperti pola penggunaan alat AI, jam tidur, jam belajar, dan tingkat stres.

## ✨ Fitur Utama

- **Prediksi Cerdas Real-time:** Ditenagai oleh algoritma `RandomForestRegressor` dari Scikit-Learn.
- **Speedometer Interaktif:** Visualisasi skor secara langsung (dari rentang 0 hingga 10) menggunakan Chart.js.
- **Saran AI Dinamis (_Actionable Insights_):** Sistem otomatis memberikan rekomendasi spesifik berdasarkan input pengguna (misalnya: peringatan tentang kurang tidur atau tingkat stres yang kritis).
- **Glassmorphism UI:** Desain antarmuka yang modern, transparan bergaya kaca, dan responsif.

## 🛠️ Teknologi yang Digunakan

- **Model ML:** Python, Scikit-Learn, Pandas, Joblib.
- **Backend API:** Flask, Flask-CORS.
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Chart.js.

---

## 💻 Panduan Instalasi & Persiapan

### 1. Prasyarat Sistem

Pastikan komputer Anda sudah terinstal **Python versi 3.x**. Anda bisa mengeceknya dengan mengetik `python --version` di terminal.

### 2. Instalasi Library (Pustaka)

Buka terminal di VS Code (`Ctrl` + `~`), lalu jalankan perintah berikut untuk menginstal semua _library_ yang dibutuhkan oleh sistem:

```bash
pip install pandas scikit-learn flask flask-cors joblib

## Melatih model traning di terminal

python train_model.py

## Menjalankan server  API

python app.py
```
