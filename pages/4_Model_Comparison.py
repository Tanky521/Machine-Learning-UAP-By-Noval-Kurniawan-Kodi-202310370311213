import streamlit as st
import pandas as pd
import plotly.express as px
import textwrap

from utils.data_loader import load_tech_dataset


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Model Comparison | TechNLP",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# CONSTANTS
# ==========================================

MODELS = ["LSTM", "GRU", "BERT", "TRANSFORMER"]

MODEL_LABELS = {
    "LSTM": "LSTM",
    "GRU": "GRU",
    "BERT": "BERT",
    "TRANSFORMER": "Transformer"
}

REQUIRED_COLUMNS = [
    "model",
    "accuracy",
    "precision",
    "recall",
    "f1_score",
    "clean_accuracy",
    "perturbed_accuracy",
    "inference_time_ms"
]

RATE_COLUMNS = [
    "accuracy",
    "precision",
    "recall",
    "f1_score",
    "clean_accuracy",
    "perturbed_accuracy"
]

NUMERIC_COLUMNS = RATE_COLUMNS + [
    "inference_time_ms"
]


# ==========================================
# CUSTOM CSS
# ==========================================

css = textwrap.dedent("""
<style>

.comparison-header {
    background: linear-gradient(120deg, #142A43, #245B80);
    padding: 32px;
    border-radius: 16px;
    margin-bottom: 25px;
}

.comparison-header h1 {
    color: white;
    font-size: 32px;
}

.comparison-header p {
    color: #DCEAF5;
    font-size: 15px;
}

.section-title {
    color: #142A43;
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

</style>
""")

st.markdown(css, unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

header = textwrap.dedent("""
<div class="comparison-header">
    <h1>🤖 NLP Model Comparison</h1>
    <p>
        Performance and robustness comparison of LSTM,
        GRU, BERT, and Transformer models against
        grammatical errors in technical text.
    </p>
</div>
""").strip()

st.markdown(header, unsafe_allow_html=True)


# ==========================================
# INTRODUCTION
# ==========================================

st.markdown("## Model Performance Analysis")

st.write("""
Halaman ini digunakan untuk mengeksplorasi sampel
dataset dan membandingkan performa empat arsitektur
NLP dalam menghadapi variasi kesalahan tata bahasa
pada teks domain teknologi.
""")

st.info("""
Dataset Hugging Face digunakan sebagai sumber kalimat
penelitian. Hasil prediksi dan evaluasi model akan
ditampilkan setelah tersedia hasil eksperimen yang valid.
""")


# ==========================================
# SECTION 1: DATASET SAMPLES
# ==========================================

st.markdown(
    '<div class="section-title">1. Dataset Test Samples</div>',
    unsafe_allow_html=True
)

st.write("""
Ambil sampel kalimat secara acak dari dataset
Tech Sentences Error Robustness untuk diperiksa
dan dipersiapkan sebagai kandidat data pengujian.
""")

try:

    with st.spinner("Mengambil dataset dari Hugging Face..."):

        dataset_df = load_tech_dataset()

    if dataset_df.empty:

        st.warning("Dataset tidak memiliki data.")

    else:

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Dataset",
                f"{len(dataset_df):,}"
            )

        with col2:
            st.metric(
                "Available Columns",
                len(dataset_df.columns)
            )

        with col3:
            st.metric(
                "Dataset Split",
                "train"
            )

        st.caption(
            "Source: nadizik/tech-sentences-error-robustness"
        )

        st.divider()

        # ======================================
        # SAMPLE CONFIGURATION
        # ======================================

        st.subheader("Generate Dataset Samples")

        sample_max = min(100, len(dataset_df))

        sample_min = min(5, sample_max)

        col1, col2 = st.columns(2)

        with col1:

            sample_size = st.slider(
                "Number of Samples",
                min_value=sample_min,
                max_value=sample_max,
                value=min(20, sample_max),
                step=1
            )

        with col2:

            random_seed = st.number_input(
                "Random Seed",
                min_value=0,
                max_value=999999,
                value=42,
                step=1
            )

        if st.button(
            "🔄 Generate Dataset Samples",
            type="primary",
            use_container_width=True
        ):

            sample_df = dataset_df.sample(
                n=sample_size,
                random_state=int(random_seed)
            ).sort_values("id")

            st.session_state["model_comparison_sample"] = (
                sample_df.reset_index(drop=True)
            )

        # ======================================
        # DISPLAY SAMPLES
        # ======================================

        if "model_comparison_sample" in st.session_state:

            sample_df = st.session_state[
                "model_comparison_sample"
            ]

            st.success(
                f"{len(sample_df)} sampel berhasil diambil "
                "dari dataset Hugging Face."
            )

            st.subheader("Sample Dataset Records")

            display_columns = [
                col for col in [
                    "id",
                    "context",
                    "term"
                ]
                if col in sample_df.columns
            ]

            st.dataframe(
                sample_df[display_columns],
                use_container_width=True,
                hide_index=True
            )

            # ==================================
            # SELECT SENTENCE
            # ==================================

            st.subheader("Inspect Selected Sentence")

            selected_id = st.selectbox(
                "Select Dataset Record",
                options=sample_df["id"].tolist(),
                format_func=lambda x: f"Record ID: {x}"
            )

            selected_row = sample_df[
                sample_df["id"] == selected_id
            ].iloc[0]

            st.markdown("**Selected Technical Sentence**")

            st.info(selected_row["context"])

            with st.expander("View Record Metadata"):

                metadata = selected_row.drop(
                    labels=["context"]
                ).to_frame(
                    name="Value"
                )

                st.dataframe(
                    metadata,
                    use_container_width=True
                )

            # ==================================
            # DOWNLOAD SAMPLES
            # ==================================

            csv_samples = sample_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="⬇️ Download Dataset Samples",
                data=csv_samples,
                file_name="technlp_dataset_samples.csv",
                mime="text/csv",
                use_container_width=True
            )

        else:

            st.info(
                "Klik Generate Dataset Samples untuk "
                "mengambil sampel kalimat penelitian."
            )

except Exception as e:

    st.error(
        "Dataset Hugging Face gagal dimuat. "
        "Silakan periksa koneksi internet atau konfigurasi dataset."
    )

    st.exception(e)


# ==========================================
# DATASET METHODOLOGY NOTE
# ==========================================

st.warning("""
**Catatan penting:** dataset yang digunakan hanya memiliki
split train. Sampel acak pada halaman ini merupakan sampel
untuk inspeksi dan kurasi, bukan test set independen.
Label referensi serta pembagian data evaluasi harus
dipersiapkan secara terpisah sebelum menghitung metrik
akurasi dan robustness.
""")


st.divider()


# ==========================================
# SECTION 2: MODEL OVERVIEW
# ==========================================

st.markdown(
    '<div class="section-title">2. Models Under Evaluation</div>',
    unsafe_allow_html=True
)

descriptions = {
    "LSTM": "Long Short-Term Memory",
    "GRU": "Gated Recurrent Unit",
    "BERT": "Bidirectional Encoder Representations",
    "TRANSFORMER": "Attention-based Architecture"
}

cols = st.columns(4)

for col, model in zip(cols, MODELS):

    with col:

        with st.container(border=True):

            st.subheader(
                MODEL_LABELS[model]
            )

            st.caption(
                descriptions[model]
            )


# ==========================================
# SECTION 3: EVALUATION METRICS
# ==========================================

st.markdown(
    '<div class="section-title">3. Evaluation Metrics</div>',
    unsafe_allow_html=True
)

metric_info = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Precision",
        "Recall",
        "F1-score",
        "Clean Accuracy",
        "Perturbed Accuracy",
        "Robustness Retention",
        "Inference Time"
    ],
    "Description": [
        "Overall prediction accuracy.",
        "Proportion of correct positive predictions.",
        "Ability to identify positive instances.",
        "Harmonic mean of precision and recall.",
        "Accuracy on clean test data.",
        "Accuracy on perturbed test data.",
        "Accuracy retained after text perturbation.",
        "Average model prediction time in milliseconds."
    ]
})

st.dataframe(
    metric_info,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# SECTION 4: UPLOAD MODEL EVALUATION
# ==========================================

st.markdown(
    '<div class="section-title">4. Model Evaluation Results</div>',
    unsafe_allow_html=True
)

st.write("""
Unggah file CSV yang berisi hasil evaluasi model
untuk menampilkan perbandingan performa.
""")

template = pd.DataFrame({
    "model": [
        "LSTM",
        "GRU",
        "BERT",
        "Transformer"
    ],
    "accuracy": [None] * 4,
    "precision": [None] * 4,
    "recall": [None] * 4,
    "f1_score": [None] * 4,
    "clean_accuracy": [None] * 4,
    "perturbed_accuracy": [None] * 4,
    "inference_time_ms": [None] * 4
})

st.download_button(
    label="⬇️ Download Evaluation CSV Template",
    data=template.to_csv(
        index=False
    ).encode("utf-8"),
    file_name="technlp_evaluation_template.csv",
    mime="text/csv"
)

uploaded_file = st.file_uploader(
    "Upload Model Evaluation CSV",
    type=["csv"]
)


# ==========================================
# PROCESS EVALUATION RESULTS
# ==========================================

if uploaded_file is not None:

    try:

        result_df = pd.read_csv(uploaded_file)

        result_df.columns = [
            str(col).strip().lower()
            for col in result_df.columns
        ]

        missing_columns = [
            col for col in REQUIRED_COLUMNS
            if col not in result_df.columns
        ]

        if missing_columns:

            st.error(
                "Kolom CSV belum lengkap: "
                + ", ".join(missing_columns)
            )

            st.stop()

        if result_df.empty:

            st.error("File evaluasi tidak memiliki data.")

            st.stop()

        # Normalize model names

        result_df["model"] = (
            result_df["model"]
            .astype(str)
            .str.strip()
            .str.upper()
        )

        invalid_models = (
            set(result_df["model"].unique()) -
            set(MODELS)
        )

        if invalid_models:

            st.error(
                "Nama model tidak dikenali: "
                + ", ".join(invalid_models)
            )

            st.stop()

        # Convert numeric columns

        for col in NUMERIC_COLUMNS:

            result_df[col] = pd.to_numeric(
                result_df[col],
                errors="coerce"
            )

        if result_df[NUMERIC_COLUMNS].isna().any().any():

            st.error(
                "Terdapat nilai kosong atau nonnumerik "
                "pada kolom hasil evaluasi."
            )

            st.stop()

        # Validate percentages

        invalid_rates = (
            (result_df[RATE_COLUMNS] < 0) |
            (result_df[RATE_COLUMNS] > 100)
        ).any().any()

        if invalid_rates:

            st.error(
                "Nilai metrik persentase harus berada "
                "pada rentang 0 sampai 100."
            )

            st.stop()

        # Validate time

        if (result_df["inference_time_ms"] <= 0).any():

            st.error(
                "Inference time harus lebih besar dari nol."
            )

            st.stop()

        # Validate duplicate models

        if result_df["model"].duplicated().any():

            st.error(
                "Setiap model hanya boleh memiliki satu baris."
            )

            st.stop()

        # Clean accuracy must be positive

        if (result_df["clean_accuracy"] <= 0).any():

            st.error(
                "Clean accuracy harus lebih besar dari nol."
            )

            st.stop()

        # Calculate derived metrics

        result_df["robustness_retention"] = (
            result_df["perturbed_accuracy"] /
            result_df["clean_accuracy"]
        ) * 100

        result_df["accuracy_drop_pp"] = (
            result_df["clean_accuracy"] -
            result_df["perturbed_accuracy"]
        )

        result_df["model_display"] = (
            result_df["model"].map(MODEL_LABELS)
        )

        st.success(
            f"{len(result_df)} model berhasil dibaca."
        )

        missing_models = [
            model for model in MODELS
            if model not in result_df["model"].values
        ]

        if missing_models:

            st.warning(
                "Data belum lengkap. Model yang belum tersedia: "
                + ", ".join(
                    MODEL_LABELS[m] for m in missing_models
                )
            )

        # ======================================
        # PERFORMANCE SUMMARY
        # ======================================

        st.markdown("### Performance Summary")

        best_f1 = result_df.loc[
            result_df["f1_score"].idxmax()
        ]

        best_retention = result_df.loc[
            result_df["robustness_retention"].idxmax()
        ]

        fastest_model = result_df.loc[
            result_df["inference_time_ms"].idxmin()
        ]

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Highest F1-score",
                f"{best_f1['f1_score']:.2f}%",
                best_f1["model_display"]
            )

        with col2:

            st.metric(
                "Highest Robustness Retention",
                f"{best_retention['robustness_retention']:.2f}%",
                best_retention["model_display"]
            )

        with col3:

            st.metric(
                "Fastest Inference",
                f"{fastest_model['inference_time_ms']:.2f} ms",
                fastest_model["model_display"]
            )

        st.divider()

        # ======================================
        # PERFORMANCE CHART
        # ======================================

        st.markdown("### Performance Metrics Comparison")

        performance_long = result_df.melt(
            id_vars=["model_display"],
            value_vars=[
                "accuracy",
                "precision",
                "recall",
                "f1_score"
            ],
            var_name="Metric",
            value_name="Score"
        )

        fig_performance = px.bar(
            performance_long,
            x="model_display",
            y="Score",
            color="Metric",
            barmode="group",
            text_auto=".2f",
            title="Accuracy, Precision, Recall, and F1-score"
        )

        fig_performance.update_layout(
            template="plotly_white",
            xaxis_title="NLP Model",
            yaxis_title="Score (%)"
        )

        st.plotly_chart(
            fig_performance,
            use_container_width=True
        )

        # ======================================
        # CLEAN VS PERTURBED
        # ======================================

        st.markdown("### Clean vs Perturbed Accuracy")

        robustness_long = result_df.melt(
            id_vars=["model_display"],
            value_vars=[
                "clean_accuracy",
                "perturbed_accuracy"
            ],
            var_name="Condition",
            value_name="Accuracy"
        )

        fig_robustness = px.bar(
            robustness_long,
            x="model_display",
            y="Accuracy",
            color="Condition",
            barmode="group",
            text_auto=".2f",
            title="Clean vs Perturbed Accuracy"
        )

        fig_robustness.update_layout(
            template="plotly_white",
            xaxis_title="NLP Model",
            yaxis_title="Accuracy (%)"
        )

        st.plotly_chart(
            fig_robustness,
            use_container_width=True
        )

        # ======================================
        # ROBUSTNESS RETENTION
        # ======================================

        st.markdown("### Robustness Retention")

        fig_retention = px.bar(
            result_df,
            x="model_display",
            y="robustness_retention",
            color="model_display",
            text="robustness_retention",
            title="Accuracy Retention after Perturbation"
        )

        fig_retention.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        fig_retention.update_layout(
            template="plotly_white",
            xaxis_title="NLP Model",
            yaxis_title="Robustness Retention (%)",
            showlegend=False
        )

        st.plotly_chart(
            fig_retention,
            use_container_width=True
        )

        # ======================================
        # INFERENCE TIME
        # ======================================

        st.markdown("### Inference Time Comparison")

        fig_time = px.bar(
            result_df,
            x="model_display",
            y="inference_time_ms",
            color="model_display",
            text="inference_time_ms",
            title="Model Inference Time"
        )

        fig_time.update_layout(
            template="plotly_white",
            xaxis_title="NLP Model",
            yaxis_title="Milliseconds",
            showlegend=False
        )

        st.plotly_chart(
            fig_time,
            use_container_width=True
        )

        # ======================================
        # DETAILED TABLE
        # ======================================

        st.markdown("### Detailed Evaluation Results")

        display_results = result_df.drop(
            columns=["model_display"]
        )

        st.dataframe(
            display_results,
            use_container_width=True,
            hide_index=True
        )

        # ======================================
        # DOWNLOAD RESULTS
        # ======================================

        st.download_button(
            "⬇️ Download Comparison Results",
            data=result_df.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="technlp_model_comparison.csv",
            mime="text/csv"
        )

    except Exception as e:

        st.error(
            "Terjadi kesalahan saat membaca hasil evaluasi."
        )

        st.exception(e)

else:

    st.info("""
    Hasil evaluasi belum diunggah. Grafik perbandingan
    akan muncul setelah CSV hasil eksperimen tersedia.
    """)


# ==========================================
# METHODOLOGY
# ==========================================

st.divider()

st.markdown("## Methodological Notes")

st.write("""
Robustness Retention dihitung dengan membandingkan
akurasi pada data yang mengalami gangguan dengan
akurasi pada data bersih.
""")

st.latex(
    r"""
    R = \frac{Accuracy_{perturbed}}
    {Accuracy_{clean}} \times 100\%
    """
)

st.write("""
Pengukuran ini membutuhkan label referensi,
data pengujian bersih, dan data pengujian yang
mengalami gangguan tata bahasa.

Dataset Hugging Face yang tersedia saat ini belum
menyediakan label tersebut secara langsung.
""")

st.caption(
    "TechNLP Robustness Lab | Model Comparison"
)