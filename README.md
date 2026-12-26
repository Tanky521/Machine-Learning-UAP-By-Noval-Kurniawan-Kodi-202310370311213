# 🧠 TechNLP Robustness Lab

### Analisis Ketahanan Model NLP (LSTM, GRU, BERT, dan Transformer) terhadap Kesalahan Tata Bahasa pada Teks Domain Teknologi

## 📌 Project Description

**TechNLP Robustness Lab** merupakan aplikasi berbasis web yang dikembangkan menggunakan Streamlit untuk mendukung eksplorasi dataset dan analisis ketahanan model Natural Language Processing (NLP) terhadap kesalahan tata bahasa pada teks domain teknologi.

Penelitian ini berfokus pada empat arsitektur NLP, yaitu:

- Long Short-Term Memory (LSTM)
- Gated Recurrent Unit (GRU)
- Bidirectional Encoder Representations from Transformers (BERT)
- Transformer

Aplikasi ini menyediakan fasilitas eksplorasi dataset, analisis karakteristik teks, perbandingan kalimat, serta visualisasi hasil evaluasi model.

## 🎯 Research Objectives

1. Mengeksplorasi dataset kalimat dalam domain teknologi.
2. Menganalisis karakteristik dan variasi kalimat.
3. Membandingkan performa model LSTM, GRU, BERT, dan Transformer.
4. Menganalisis perubahan performa model terhadap gangguan tata bahasa.
5. Menyajikan hasil analisis melalui visualisasi berbasis web.

## 📚 Dataset Information

Dataset yang digunakan dalam proyek ini berasal dari Hugging Face:

**Tech Sentences Error Robustness**

Dataset URL:  
https://huggingface.co/datasets/nadizik/tech-sentences-error-robustness

Informasi dataset:

| Informasi | Keterangan |
|---|---|
| Dataset | Tech Sentences Error Robustness |
| Total Records | 50,000 |
| Language | English |
| Domain | Software Engineering, DevOps, and IT |
| Split | Train |
| Format | JSON |

### Dataset Columns

Dataset memiliki lima kolom utama:

| Column | Description |
|---|---|
| `id` | Identifier setiap data |
| `term` | Informasi jenis data |
| `context` | Kalimat domain teknologi |
| `mapping` | Metadata kategori |
| `description` | Deskripsi data |

**Dataset Limitation:**

Dataset belum menyediakan label eksplisit untuk klasifikasi kalimat benar dan salah maupun pasangan kalimat bersih dan kalimat yang mengalami kesalahan. Oleh karena itu, data evaluasi dan label referensi perlu dipersiapkan secara terpisah untuk pengukuran robustness model.

## ✨ Application Features

### 1. Dashboard
Menampilkan informasi umum proyek, ringkasan dataset, dan navigasi aplikasi.

### 2. Dataset Explorer
Fitur untuk:
- Mengakses dataset dari Hugging Face.
- Menampilkan data dalam bentuk tabel.
- Mencari kalimat berdasarkan kata kunci.
- Mengatur jumlah baris yang ditampilkan.
- Mengunduh dataset dalam format CSV.

### 3. Data Analytics
Fitur analisis karakteristik teks yang mencakup:
- Word Count Distribution.
- Character Count Distribution.
- Most Frequent Words.
- Word and Character Relationship.
- Statistik panjang kalimat.

### 4. Text Playground
Fitur interaktif untuk:
- Memasukkan kalimat asli.
- Memasukkan kalimat yang telah dimodifikasi.
- Menghitung Jaccard Similarity.
- Menghitung Token Sequence Similarity.
- Mengidentifikasi perubahan token.
- Membandingkan karakteristik teks.
- Mengunduh hasil perbandingan dalam format CSV.

### 5. Model Comparison
Fitur untuk:
- Mengambil sampel kalimat dari dataset Hugging Face.
- Memilih jumlah sampel dan random seed.
- Melihat kalimat berdasarkan record ID.
- Mengunduh sampel dataset.
- Mengunggah hasil evaluasi model.
- Membandingkan metrik performa dan robustness.
- Menampilkan visualisasi perbandingan model.

Model yang menjadi fokus penelitian:
- LSTM
- GRU
- BERT
- Transformer

### 6. About
Menampilkan latar belakang penelitian, tujuan, informasi dataset, arsitektur model, metodologi, dan teknologi yang digunakan.

## 🤖 Model Evaluation Metrics

Aplikasi menyediakan struktur evaluasi untuk metrik berikut:

| Metric | Description |
|---|---|
| Accuracy | Tingkat ketepatan prediksi |
| Precision | Ketepatan prediksi kelas positif |
| Recall | Kemampuan mengidentifikasi kelas positif |
| F1-score | Harmonic mean precision dan recall |
| Clean Accuracy | Akurasi pada data bersih |
| Perturbed Accuracy | Akurasi pada data yang mengalami gangguan |
| Robustness Retention | Persentase akurasi yang dipertahankan |
| Inference Time | Waktu rata-rata prediksi model |

Robustness Retention dihitung menggunakan rumus:

\[
R = \frac{Accuracy_{perturbed}}{Accuracy_{clean}} \times 100\%
\]

Nilai evaluasi akan ditampilkan berdasarkan hasil eksperimen yang sebenarnya. Model terlatih dan hasil evaluasi aktual belum disertakan dalam versi aplikasi ini.

## 🛠️ Technology Stack

Teknologi yang digunakan:

- Python
- Streamlit
- Pandas
- NumPy
- Hugging Face Datasets
- Plotly
- PyArrow
- Git
- GitHub

## 📁 Project Structure

```text
TechNLP-Robustness-Lab/
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│
├── pages/
│   ├── 1_Dataset_Explorer.py
│   ├── 2_Data_Analytics.py
│   ├── 3_Text_Playground.py
│   ├── 4_Model_Comparison.py
│   └── 5_About.py
│
├── utils/
│   ├── data_loader.py
│   └── text_analysis.py
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation Steps

### 1. Clone Repository

```bash
git clone https://github.com/Tanky521/Machine-Learning-UAP-By-Noval-Kurniawan-Kodi-202310370311213.git
```

### 2. Enter Project Directory

```bash
cd TechNLP-Robustness-Lab
```

### 3. Create Virtual Environment

Windows:

```powershell
python -m venv .venv
```

### 4. Activate Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## 📊 Results and Analysis

The application provides interactive data exploration and visualization to support the analysis of grammatical robustness in technology-domain text.

The performance comparison dashboard is designed to display results from LSTM, GRU, BERT, and Transformer models.

Actual model evaluation results, comparison tables, and performance graphs will be added after the model evaluation experiments are completed.

No simulated performance metrics are presented as actual experimental findings.

## 🚀 Live Demo

Access the deployed application:

https://technlp-robustness-lab.streamlit.app

## 📌 Project Status

Current development includes:

- Streamlit dashboard implementation.
- Hugging Face dataset integration.
- Dataset exploration and text analytics.
- Interactive sentence comparison.
- Model comparison interface.
- CSV export and evaluation upload interface.

Integration of trained NLP models and actual experimental evaluation results remains a separate development step.

## 📄 License

This project is developed for academic and educational purposes. Please refer to the original dataset repository for its applicable license and usage conditions.

---

**TechNLP Robustness Lab**  
Grammar Robustness Analysis in Technology-Domain Text  
Built with Python and Streamlit.
