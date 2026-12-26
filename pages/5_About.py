import streamlit as st
import textwrap

st.set_page_config(
    page_title="About | TechNLP",
    page_icon="ℹ️",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.about-header {
    background: linear-gradient(120deg, #142A43, #245B80);
    padding: 35px;
    border-radius: 16px;
    margin-bottom: 25px;
}

.about-header h1 {
    color: white;
    font-size: 34px;
}

.about-header p {
    color: #DCEAF5;
    font-size: 16px;
}

.section-title {
    color: #142A43;
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

.info-card {
    background: white;
    border: 1px solid #E4EAF1;
    border-radius: 12px;
    padding: 20px;
    min-height: 130px;
}

.info-card h3 {
    color: #183B56;
}

.info-card p {
    color: #64748B;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

header = textwrap.dedent("""
<div class="about-header">
    <h1>ℹ️ About TechNLP Robustness Lab</h1>
    <p>
        Understanding NLP model robustness against
        grammatical errors in technology-domain text.
    </p>
</div>
""").strip()

st.markdown(header, unsafe_allow_html=True)


# ==========================================
# PROJECT DESCRIPTION
# ==========================================

st.header("Project Description")

st.write("""
TechNLP Robustness Lab merupakan aplikasi berbasis web
yang dikembangkan untuk mendukung analisis ketahanan
model Natural Language Processing (NLP) terhadap
kesalahan tata bahasa pada teks domain teknologi.

Penelitian ini berfokus pada empat arsitektur NLP,
yaitu Long Short-Term Memory (LSTM), Gated Recurrent
Unit (GRU), Bidirectional Encoder Representations
from Transformers (BERT), dan Transformer.

Aplikasi ini menyediakan fitur eksplorasi dataset,
analisis karakteristik teks, perbandingan kalimat,
dan visualisasi hasil evaluasi model.
""")


# ==========================================
# RESEARCH BACKGROUND
# ==========================================

st.markdown(
    '<div class="section-title">Research Background</div>',
    unsafe_allow_html=True
)

st.write("""
Teks dalam domain teknologi sering mengandung istilah
teknis, struktur kalimat yang kompleks, serta variasi
penulisan.

Kesalahan tata bahasa dapat memengaruhi proses
pemahaman teks oleh model NLP.

Oleh karena itu, diperlukan analisis untuk mengetahui
bagaimana model NLP mempertahankan performanya ketika
diberikan teks yang mengalami kesalahan tata bahasa.
""")


# ==========================================
# RESEARCH OBJECTIVES
# ==========================================

st.markdown(
    '<div class="section-title">Research Objectives</div>',
    unsafe_allow_html=True
)

objectives = [
    "Mengeksplorasi dataset teks domain teknologi.",
    "Menganalisis karakteristik dan variasi kalimat.",
    "Membandingkan model LSTM, GRU, BERT, dan Transformer.",
    "Menganalisis perubahan performa model terhadap gangguan tata bahasa.",
    "Menyajikan hasil analisis melalui visualisasi berbasis web."
]

for item in objectives:
    st.markdown(f"- {item}")


# ==========================================
# DATASET INFORMATION
# ==========================================

st.markdown(
    '<div class="section-title">Dataset Information</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card">
        <h3>📚 Dataset Name</h3>
        <p>Tech Sentences Error Robustness</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h3>🌐 Language</h3>
        <p>English</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h3>💻 Domain</h3>
        <p>Software Engineering, DevOps, and IT</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h3>📊 Dataset Size</h3>
        <p>50,000 records (train split)</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("**Dataset Source**")

st.markdown(
    "[Tech Sentences Error Robustness - Hugging Face]"
    "(https://huggingface.co/datasets/nadizik/tech-sentences-error-robustness)"
)

st.markdown("**Dataset Columns**")

st.code("""
id
term
context
mapping
description
""", language="text")

st.info("""
Dataset belum menyediakan label eksplisit benar/salah
maupun pasangan kalimat asli dan kalimat yang telah
dimodifikasi. Data evaluasi perlu dipersiapkan secara
terpisah untuk mengukur robustness model.
""")


# ==========================================
# NLP MODEL ARCHITECTURES
# ==========================================

st.markdown(
    '<div class="section-title">NLP Model Architectures</div>',
    unsafe_allow_html=True
)

models = [
    ("LSTM", "Long Short-Term Memory"),
    ("GRU", "Gated Recurrent Unit"),
    ("BERT", "Bidirectional Encoder Representations from Transformers"),
    ("Transformer", "Attention-based Architecture")
]

col1, col2 = st.columns(2)

for index, (name, description) in enumerate(models):

    target_col = col1 if index % 2 == 0 else col2

    with target_col:
        st.markdown(f"""
        <div class="info-card">
            <h3>{name}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# RESEARCH WORKFLOW
# ==========================================

st.markdown(
    '<div class="section-title">Research Workflow</div>',
    unsafe_allow_html=True
)

workflow = [
    ("01", "Dataset Collection",
     "Mengambil dataset dari Hugging Face."),

    ("02", "Data Exploration",
     "Mengeksplorasi struktur dan karakteristik data."),

    ("03", "Data Preparation",
     "Menyiapkan data pengujian dan variasi kesalahan tata bahasa."),

    ("04", "Model Evaluation",
     "Menyiapkan evaluasi empat model NLP."),

    ("05", "Performance Analysis",
     "Membandingkan performa dan ketahanan model."),

    ("06", "Visualization",
     "Menyajikan hasil melalui dashboard Streamlit.")
]

for number, title, description in workflow:

    col1, col2 = st.columns([1, 5])

    with col1:
        st.markdown(f"### {number}")

    with col2:
        st.markdown(f"**{title}**")
        st.caption(description)


# ==========================================
# TECHNOLOGY STACK
# ==========================================

st.markdown(
    '<div class="section-title">Technology Stack</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <h3>🐍 Python</h3>
        <p>Programming Language</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <h3>🎈 Streamlit</h3>
        <p>Web Application Framework</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <h3>📈 Plotly</h3>
        <p>Interactive Data Visualization</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# PROJECT STATUS
# ==========================================

st.divider()

st.header("Project Development Status")

st.write("""
TechNLP Robustness Lab menyediakan antarmuka
untuk eksplorasi dataset, analisis teks, dan
visualisasi perbandingan model NLP.

Integrasi model terlatih dan hasil evaluasi
eksperimen masih menjadi tahap pengembangan
selanjutnya.
""")

st.warning("""
Hasil evaluasi LSTM, GRU, BERT, dan Transformer
belum ditampilkan karena belum tersedia data
eksperimen yang telah divalidasi.
""")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="text-align:center; padding:20px;">
    <h3>TechNLP Robustness Lab</h3>
    <p>Grammar Robustness Analysis in Technology-Domain Text</p>
    <p>Built with Python and Streamlit</p>
</div>
""", unsafe_allow_html=True)