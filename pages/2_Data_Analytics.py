import streamlit as st
import pandas as pd
import plotly.express as px
import re
import textwrap

from collections import Counter
from utils.data_loader import load_tech_dataset


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Data Analytics | TechNLP",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.analytics-header {
    background: linear-gradient(
        120deg,
        #142A43,
        #245B80
    );
    padding: 30px;
    border-radius: 15px;
    color: white;
    margin-bottom: 25px;
}

.analytics-header h1 {
    color: white;
    font-size: 32px;
}

.analytics-header p {
    color: #DCEAF5;
    font-size: 15px;
}

.section-title {
    color: #142A43;
    font-size: 23px;
    font-weight: 700;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

header_html = textwrap.dedent("""
<div class="analytics-header">
    <h1>📊 Data Analytics</h1>
    <p>
        Statistical analysis and visualization of
        technology-domain sentences.
    </p>
</div>
""").strip()

st.markdown(
    header_html,
    unsafe_allow_html=True
)


# ==========================================
# LOAD DATASET
# ==========================================

try:

    with st.spinner("Memuat data untuk analisis..."):

        df = load_tech_dataset()

except Exception as e:

    st.error("Dataset gagal dimuat.")

    st.exception(e)

    st.stop()


# ==========================================
# TEXT PROCESSING
# ==========================================

@st.cache_data
def process_text_data(data):

    result = data[["id", "context"]].copy()

    result["context"] = (
        result["context"]
        .fillna("")
        .astype(str)
    )

    # Menghitung jumlah karakter
    result["character_count"] = (
        result["context"].str.len()
    )

    # Menghitung jumlah kata
    result["word_count"] = (
        result["context"]
        .str.findall(r"\b[\w'-]+\b")
        .str.len()
    )

    return result


analytics_df = process_text_data(df)


# ==========================================
# SUMMARY STATISTICS
# ==========================================

st.markdown(
    '<div class="section-title">Dataset Overview</div>',
    unsafe_allow_html=True
)

total_sentences = len(analytics_df)

average_words = analytics_df["word_count"].mean()

average_characters = (
    analytics_df["character_count"].mean()
)

median_words = analytics_df["word_count"].median()


col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Total Sentences",
        f"{total_sentences:,}"
    )

with col2:

    st.metric(
        "Average Words",
        f"{average_words:.1f}"
    )

with col3:

    st.metric(
        "Average Characters",
        f"{average_characters:.1f}"
    )

with col4:

    st.metric(
        "Median Words",
        f"{median_words:.0f}"
    )


st.divider()


# ==========================================
# SENTENCE LENGTH DISTRIBUTION
# ==========================================

st.markdown(
    '<div class="section-title">Sentence Length Distribution</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


with col1:

    st.subheader("Word Count Distribution")

    fig_words = px.histogram(
        analytics_df,
        x="word_count",
        nbins=30,
        color_discrete_sequence=["#245B80"],
        labels={
            "word_count": "Number of Words",
            "count": "Frequency"
        }
    )

    fig_words.update_layout(
        template="plotly_white",
        xaxis_title="Number of Words",
        yaxis_title="Frequency",
        showlegend=False
    )

    st.plotly_chart(
        fig_words,
        use_container_width=True
    )


with col2:

    st.subheader("Character Count Distribution")

    fig_chars = px.histogram(
        analytics_df,
        x="character_count",
        nbins=30,
        color_discrete_sequence=["#E59B42"],
        labels={
            "character_count": "Number of Characters",
            "count": "Frequency"
        }
    )

    fig_chars.update_layout(
        template="plotly_white",
        xaxis_title="Number of Characters",
        yaxis_title="Frequency",
        showlegend=False
    )

    st.plotly_chart(
        fig_chars,
        use_container_width=True
    )


st.divider()


# ==========================================
# MOST FREQUENT WORDS
# ==========================================

st.markdown(
    '<div class="section-title">Most Frequent Words</div>',
    unsafe_allow_html=True
)

stopwords = {
    "the", "is", "are", "was", "were",
    "a", "an", "and", "or", "but",
    "to", "of", "in", "on", "at",
    "for", "with", "from", "by",
    "as", "it", "this", "that",
    "these", "those", "be", "been",
    "being", "has", "have", "had",
    "do", "does", "did", "will",
    "would", "can", "could", "should",
    "their", "they", "them", "he",
    "she", "we", "you", "i"
}


all_text = " ".join(
    analytics_df["context"].tolist()
).lower()

words = re.findall(
    r"[a-z]+(?:'[a-z]+)?",
    all_text
)

filtered_words = [
    word for word in words
    if word not in stopwords and len(word) > 2
]

word_counts = Counter(filtered_words)

top_words = pd.DataFrame(
    word_counts.most_common(15),
    columns=["Word", "Frequency"]
)


if not top_words.empty:

    fig_frequency = px.bar(
        top_words.sort_values("Frequency"),
        x="Frequency",
        y="Word",
        orientation="h",
        text="Frequency",
        color_discrete_sequence=["#245B80"],
        labels={
            "Frequency": "Frequency",
            "Word": "Word"
        }
    )

    fig_frequency.update_layout(
        template="plotly_white",
        yaxis_title="",
        xaxis_title="Frequency"
    )

    st.plotly_chart(
        fig_frequency,
        use_container_width=True
    )

else:

    st.info("Tidak ada kata yang dapat dianalisis.")


st.divider()


# ==========================================
# WORD AND CHARACTER RELATIONSHIP
# ==========================================

st.markdown(
    '<div class="section-title">Word and Character Relationship</div>',
    unsafe_allow_html=True
)

st.write(
    """
    Visualisasi ini memperlihatkan hubungan antara
    jumlah kata dan jumlah karakter pada setiap kalimat.
    """
)

scatter_data = analytics_df.sample(
    n=min(5000, len(analytics_df)),
    random_state=42
)

fig_scatter = px.scatter(
    scatter_data,
    x="word_count",
    y="character_count",
    opacity=0.5,
    color_discrete_sequence=["#245B80"],
    labels={
        "word_count": "Number of Words",
        "character_count": "Number of Characters"
    }
)

fig_scatter.update_layout(
    template="plotly_white",
    xaxis_title="Number of Words",
    yaxis_title="Number of Characters"
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True
)


# ==========================================
# DATA INTERPRETATION
# ==========================================

st.divider()

st.subheader("Analysis Summary")

st.markdown(f"""
Berdasarkan hasil analisis dataset:

- Total kalimat yang dianalisis sebanyak
  **{total_sentences:,} kalimat**.
- Rata-rata jumlah kata per kalimat adalah
  **{average_words:.1f} kata**.
- Rata-rata panjang kalimat adalah
  **{average_characters:.1f} karakter**.
- Median jumlah kata per kalimat adalah
  **{median_words:.0f} kata**.
""")

st.info(
    """
    Catatan penelitian:

    Analisis ini digunakan untuk memahami karakteristik
    teks domain teknologi. Distribusi panjang kalimat
    dan frekuensi kata belum menunjukkan tingkat kesalahan
    tata bahasa maupun robustness model NLP.
    """
)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "TechNLP Robustness Lab | Data Analytics"
)