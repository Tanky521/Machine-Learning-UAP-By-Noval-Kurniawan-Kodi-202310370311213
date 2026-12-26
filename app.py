import streamlit as st

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="TechNLP Robustness Lab",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F5F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

.hero {
    background: linear-gradient(120deg, #142A43, #245B80);
    padding: 38px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    margin-bottom: 10px;
}

.hero p {
    color: #DCEAF5;
    font-size: 16px;
}

.section-title {
    color: #142A43;
    font-size: 23px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 15px;
}

.feature-card {
    background-color: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E4EAF1;
    min-height: 155px;
    margin-bottom: 10px;
}

.feature-card h3 {
    color: #183B56;
    font-size: 19px;
}

.feature-card p {
    color: #64748B;
    font-size: 14px;
}

/* SIDEBAR DARK THEME */

[data-testid="stSidebar"] {
    background-color: #262833;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #F8FAFC;
}

/* MAIN CONTENT */

[data-testid="stAppViewContainer"] {
    background-color: #F5F7FB;
}

[data-testid="stMain"] {
    color: #142A43;
}

[data-testid="stMarkdownContainer"] p {
    color: #334155;
}

[data-testid="stMetricValue"] {
    color: #142A43;
}

[data-testid="stMetricLabel"] {
    color: #64748B;
}

/* HERO TEXT CONTRAST */
.hero p {
    color: #DCEAF5 !important;
}

/* SIDEBAR NAVIGATION */
[data-testid="stSidebarNav"] * {
    color: #F8FAFC !important;
    opacity: 1 !important;
}

/* SIDEBAR CONTENT */
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #F8FAFC !important;
}

/* SIDEBAR ALERT */
[data-testid="stSidebar"] [data-testid="stAlert"] p {
    color: #F8FAFC !important;
}


</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🧠 TechNLP Lab")

    st.caption("Grammar Robustness Analysis")

    st.divider()

    st.markdown("### Navigation")

    st.info(
        "Gunakan menu navigasi di atas untuk "
        "menjelajahi setiap halaman aplikasi."
    )

    st.divider()

    st.caption("NLP Research Project")

    st.caption("Dataset: Hugging Face")


# ==========================================
# HERO SECTION
# ==========================================

st.markdown(
    """
<div class="hero">
    <h1>TechNLP Robustness Lab</h1>
    <p>
        Analisis Ketahanan Model NLP terhadap Kesalahan
        Tata Bahasa pada Teks Domain Teknologi.
    </p>
    <p>
        Explore technical sentences, analyze linguistic
        characteristics, and compare NLP model robustness.
    </p>
</div>
""",
    unsafe_allow_html=True
)


# ==========================================
# PROJECT OVERVIEW
# ==========================================

st.markdown(
    '<div class="section-title">Project Overview</div>',
    unsafe_allow_html=True
)

st.write("""
**TechNLP Robustness Lab** merupakan aplikasi berbasis web
untuk mengeksplorasi dataset teks domain teknologi dan
menganalisis ketahanan model Natural Language Processing
(NLP) terhadap kesalahan tata bahasa.

Aplikasi ini berfokus pada eksplorasi dataset,
analisis karakteristik teks, pengujian input kalimat,
dan visualisasi perbandingan model NLP.
""")


# ==========================================
# STATISTICS
# ==========================================

st.markdown(
    '<div class="section-title">Project Information</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Dataset Source",
        value="Hugging Face"
    )

with col2:
    st.metric(
        label="NLP Models",
        value="4"
    )

with col3:
    st.metric(
        label="Language",
        value="English"
    )

with col4:
    st.metric(
        label="Text Domain",
        value="Technology"
    )


# ==========================================
# FEATURES
# ==========================================

st.markdown(
    '<div class="section-title">Application Features</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    st.markdown(
        """
<div class="feature-card">
    <h3>📚 Dataset Explorer</h3>
    <p>
        Explore the technology sentence dataset,
        search records, filter data, and view
        sentence information.
    </p>
</div>
""",
        unsafe_allow_html=True
    )

    st.markdown(
        """
<div class="feature-card">
    <h3>🧪 Text Playground</h3>
    <p>
        Enter custom sentences and explore their
        linguistic characteristics interactively.
    </p>
</div>
""",
        unsafe_allow_html=True
    )


with col2:

    st.markdown(
        """
<div class="feature-card">
    <h3>📊 Data Analytics</h3>
    <p>
        Visualize dataset statistics, word
        distribution, and sentence characteristics.
    </p>
</div>
""",
        unsafe_allow_html=True
    )

    st.markdown(
        """
<div class="feature-card">
    <h3>🤖 Model Comparison</h3>
    <p>
        Explore comparison visualizations for
        LSTM, GRU, BERT, and Transformer models.
    </p>
</div>
""",
        unsafe_allow_html=True
    )


# ==========================================
# MODELS
# ==========================================

st.markdown(
    '<div class="section-title">NLP Models in This Project</div>',
    unsafe_allow_html=True
)

models = st.columns(4)

model_names = [
    ("LSTM", "Long Short-Term Memory"),
    ("GRU", "Gated Recurrent Unit"),
    ("BERT", "Bidirectional Encoder Representations"),
    ("Transformer", "Attention-based Architecture")
]

for column, (name, description) in zip(models, model_names):

    with column:

        with st.container(border=True):

            st.subheader(name)
            st.caption(description)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#64748B;">

        <b>TechNLP Robustness Lab</b>

        <br>

        NLP Research Project

        <br>

        Built with Python and Streamlit

    </div>
    """,
    unsafe_allow_html=True
)