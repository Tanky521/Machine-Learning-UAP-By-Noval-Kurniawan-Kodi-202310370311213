import streamlit as st
import pandas as pd

from utils.data_loader import load_tech_dataset


# ==========================================
# PAGE HEADER
# ==========================================

st.title("📚 Dataset Explorer")

st.write(
    """
    Jelajahi dataset Tech Sentences Error Robustness
    yang berisi kalimat bahasa Inggris dalam domain teknologi.
    """
)

st.divider()


# ==========================================
# LOAD DATASET
# ==========================================

try:

    with st.spinner("Mengambil dataset dari Hugging Face..."):

        df = load_tech_dataset()

except Exception as e:

    st.error("Gagal mengambil dataset.")

    st.exception(e)

    st.stop()


# ==========================================
# DATASET STATISTICS
# ==========================================

total_data = len(df)

total_columns = len(df.columns)

unique_sentences = df["context"].nunique()

avg_length = df["context"].astype(str).str.len().mean()


st.subheader("Dataset Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Data",
        f"{total_data:,}"
    )

with col2:
    st.metric(
        "Total Columns",
        total_columns
    )

with col3:
    st.metric(
        "Unique Sentences",
        f"{unique_sentences:,}"
    )

with col4:
    st.metric(
        "Average Characters",
        f"{avg_length:.1f}"
    )


st.divider()


# ==========================================
# FILTER DATASET
# ==========================================

st.subheader("Search and Filter")

col1, col2 = st.columns([2, 1])

with col1:

    search_query = st.text_input(
        "Search Technical Sentences",
        placeholder="Contoh: encryption, database, API..."
    )

with col2:

    rows_per_page = st.selectbox(
        "Rows to Display",
        [10, 25, 50, 100],
        index=1
    )


# ==========================================
# FILTER PROCESSING
# ==========================================

filtered_df = df.copy()

if search_query:

    filtered_df = filtered_df[
        filtered_df["context"].astype(str).str.contains(
            search_query,
            case=False,
            na=False
        )
    ]


# ==========================================
# DISPLAY RESULT
# ==========================================

st.subheader("Dataset Records")

st.write(
    f"Menampilkan {len(filtered_df):,} data hasil pencarian."
)

display_df = filtered_df.head(rows_per_page)

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# DOWNLOAD DATASET
# ==========================================

st.divider()

st.subheader("Export Dataset")

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Dataset CSV",
    data=csv_data,
    file_name="tech_sentences_dataset.csv",
    mime="text/csv"
)


# ==========================================
# DATASET INFORMATION
# ==========================================

with st.expander("Dataset Information"):

    st.write("Dataset ID:", "nadizik/tech-sentences-error-robustness")

    st.write("Dataset Split:", "train")

    st.write("Available Columns:")

    st.dataframe(
        pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values
        }),
        use_container_width=True,
        hide_index=True
    )


st.info(
    """
    Catatan penelitian: Dataset ini tidak menyediakan
    label eksplisit untuk klasifikasi kalimat benar dan salah.
    Eksplorasi pada halaman ini berfokus pada isi kalimat
    serta metadata dataset.
    """
)