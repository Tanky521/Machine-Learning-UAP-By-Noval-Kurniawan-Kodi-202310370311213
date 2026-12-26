import streamlit as st
import pandas as pd
import plotly.express as px

import re
import difflib
import textwrap

from utils.text_analysis import (
    tokenize_text,
    analyze_text,
    calculate_jaccard,
    calculate_sequence_similarity,
    count_changed_tokens,
    generate_word_diff
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Text Playground | TechNLP",
    page_icon="🧪",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

css = textwrap.dedent("""
<style>

.playground-header {
    background: linear-gradient(120deg, #142A43, #245B80);
    padding: 30px;
    border-radius: 15px;
    margin-bottom: 25px;
}

.playground-header h1 {
    color: #FFFFFF;
    font-size: 32px;
}

.playground-header p {
    color: #DCEAF5;
    font-size: 15px;
}

.section-title {
    color: #142A43;
    font-size: 23px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 15px;
}

</style>
""")

st.markdown(css, unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

header = textwrap.dedent("""
<div class="playground-header">
    <h1>🧪 Text Playground</h1>
    <p>
        Interactive text analysis and sentence comparison
        for NLP robustness testing.
    </p>
</div>
""").strip()

st.markdown(header, unsafe_allow_html=True)


# ==========================================
# INTRODUCTION
# ==========================================

st.markdown("## Sentence Comparison")

st.write("""
Masukkan kalimat asli dan kalimat yang telah mengalami
perubahan. Aplikasi akan menganalisis karakteristik teks
dan mengukur perbedaan antara kedua kalimat.
""")

st.info("""
Halaman ini merupakan alat analisis teks dan persiapan
pengujian robustness. Hasil similarity bukan prediksi
grammatical correctness dan bukan skor robustness model.
""")


# ==========================================
# TEXT INPUT
# ==========================================

st.markdown(
    '<div class="section-title">Input Sentences</div>',
    unsafe_allow_html=True
)

with st.form("sentence_comparison_form"):

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Original Sentence")

        original_text = st.text_area(
            "Enter the original sentence",
            height=180,
            placeholder=(
                "Example: The server processes "
                "incoming requests securely."
            ),
            key="original_text"
        )

    with col2:

        st.markdown("### Modified Sentence")

        modified_text = st.text_area(
            "Enter the modified sentence",
            height=180,
            placeholder=(
                "Example: The server process "
                "incoming requests secure."
            ),
            key="modified_text"
        )

    submitted = st.form_submit_button(
        "🔍 Compare Sentences",
        type="primary",
        use_container_width=True
    )


# ==========================================
# COMPARISON PROCESS
# ==========================================

if submitted:

    if not original_text.strip() or not modified_text.strip():

        st.warning(
            "Silakan isi kedua kolom kalimat terlebih dahulu."
        )

    else:

        tokens_original = tokenize_text(original_text)
        tokens_modified = tokenize_text(modified_text)

        stats_original = analyze_text(original_text)
        stats_modified = analyze_text(modified_text)

        jaccard = calculate_jaccard(
            tokens_original,
            tokens_modified
        )

        sequence_similarity = calculate_sequence_similarity(
            tokens_original,
            tokens_modified
        )

        matcher = difflib.SequenceMatcher(
            None,
            tokens_original,
            tokens_modified,
            autojunk=False
        )

        changed_tokens = count_changed_tokens(
            tokens_original,
            tokens_modified
        )

        for tag, i1, i2, j1, j2 in matcher.get_opcodes():

            if tag != "equal":

                changed_tokens += max(
                    i2 - i1,
                    j2 - j1
                )


        # ==========================================
        # COMPARISON RESULTS
        # ==========================================

        st.divider()

        st.markdown(
            '<div class="section-title">Comparison Results</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Word Overlap (Jaccard)",
                f"{jaccard * 100:.2f}%"
            )

        with col2:

            st.metric(
                "Token Sequence Similarity",
                f"{sequence_similarity * 100:.2f}%"
            )

        with col3:

            st.metric(
                "Changed Token Estimate",
                changed_tokens
            )


        # ==========================================
        # TEXT STATISTICS
        # ==========================================

        st.markdown(
            '<div class="section-title">Text Statistics</div>',
            unsafe_allow_html=True
        )

        comparison_df = pd.DataFrame(
            [
                {
                    "Metric": key,
                    "Original Sentence": value,
                    "Modified Sentence": stats_modified[key]
                }
                for key, value in stats_original.items()
            ]
        )

        st.dataframe(
            comparison_df,
            use_container_width=True,
            hide_index=True
        )


        # ==========================================
        # VISUALIZATION
        # ==========================================

        st.markdown(
            '<div class="section-title">Visual Comparison</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            word_df = pd.DataFrame({
                "Sentence": [
                    "Original",
                    "Modified"
                ],
                "Word Count": [
                    stats_original["Words"],
                    stats_modified["Words"]
                ]
            })

            fig_words = px.bar(
                word_df,
                x="Sentence",
                y="Word Count",
                color="Sentence",
                text="Word Count",
                title="Word Count Comparison",
                color_discrete_sequence=[
                    "#245B80",
                    "#E59B42"
                ]
            )

            fig_words.update_layout(
                template="plotly_white",
                showlegend=False
            )

            st.plotly_chart(
                fig_words,
                use_container_width=True
            )

        with col2:

            char_df = pd.DataFrame({
                "Sentence": [
                    "Original",
                    "Modified"
                ],
                "Character Count": [
                    stats_original["Characters"],
                    stats_modified["Characters"]
                ]
            })

            fig_chars = px.bar(
                char_df,
                x="Sentence",
                y="Character Count",
                color="Sentence",
                text="Character Count",
                title="Character Count Comparison",
                color_discrete_sequence=[
                    "#245B80",
                    "#E59B42"
                ]
            )

            fig_chars.update_layout(
                template="plotly_white",
                showlegend=False
            )

            st.plotly_chart(
                fig_chars,
                use_container_width=True
            )


        # ==========================================
        # WORD DIFFERENCES
        # ==========================================

        st.markdown(
            '<div class="section-title">Word Differences</div>',
            unsafe_allow_html=True
        )

        diff_result = generate_word_diff(
            tokens_original,
            tokens_modified
        )

        st.code(
            diff_result,
            language="text"
        )


        # ==========================================
        # INTERPRETATION
        # ==========================================

        st.markdown(
            '<div class="section-title">Analysis Summary</div>',
            unsafe_allow_html=True
        )

        if original_text == modified_text:

            st.success(
                "Kedua kalimat identik secara tekstual."
            )

        else:

            st.write(
                f"""
                - Jumlah kata pada kalimat asli:
                  **{stats_original['Words']} kata**.
                - Jumlah kata pada kalimat modifikasi:
                  **{stats_modified['Words']} kata**.
                - Estimasi token yang berubah:
                  **{changed_tokens}**.
                - Word overlap:
                  **{jaccard * 100:.2f}%**.
                """
            )

        st.caption(
            """
            Interpretasi: nilai similarity mengukur kemiripan
            leksikal, bukan kebenaran tata bahasa. Validasi
            kesalahan tata bahasa memerlukan pemeriksaan
            linguistik atau anotasi yang sesuai.
            """
        )


        # ==========================================
        # EXPORT RESULTS
        # ==========================================

        st.divider()

        export_df = pd.DataFrame([{
            "original_sentence": original_text,
            "modified_sentence": modified_text,
            "original_word_count": stats_original["Words"],
            "modified_word_count": stats_modified["Words"],
            "original_character_count": stats_original["Characters"],
            "modified_character_count": stats_modified["Characters"],
            "jaccard_similarity": jaccard,
            "sequence_similarity": sequence_similarity,
            "changed_token_estimate": changed_tokens
        }])

        csv_data = export_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Comparison Results",
            data=csv_data,
            file_name="text_comparison_results.csv",
            mime="text/csv"
        )


# ==========================================
# EXAMPLE
# ==========================================

with st.expander("View Example Sentences"):

    st.markdown("**Original Sentence**")

    st.write(
        "The server processes incoming requests securely."
    )

    st.markdown("**Modified Sentence**")

    st.write(
        "The server process incoming requests secure."
    )

    st.caption(
        "Contoh ilustratif untuk mencoba fitur perbandingan."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "TechNLP Robustness Lab | Text Playground"
)