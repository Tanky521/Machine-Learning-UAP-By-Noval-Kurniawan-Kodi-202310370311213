import streamlit as st
import pandas as pd
from datasets import load_dataset


# ==========================================
# DATASET CONFIGURATION
# ==========================================

DATASET_ID = "nadizik/tech-sentences-error-robustness"


# ==========================================
# LOAD DATASET
# ==========================================

@st.cache_data(show_spinner=False)
def load_tech_dataset():

    dataset = load_dataset(
        DATASET_ID,
        split="train"
    )

    df = dataset.to_pandas()

    # Validasi kolom dataset
    required_columns = [
        "id",
        "term",
        "context",
        "mapping",
        "description"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Kolom dataset tidak ditemukan: {missing_columns}"
        )

    return df