import re
import difflib
from typing import Dict, List


# ==========================================
# TEXT TOKENIZATION
# ==========================================

def tokenize_text(text: str) -> List[str]:
    """
    Mengubah kalimat menjadi kumpulan token.
    """

    if not isinstance(text, str):
        raise TypeError("Input harus berupa string.")

    return re.findall(
        r"\b[\w'-]+\b",
        text.lower()
    )


# ==========================================
# TEXT STATISTICS
# ==========================================

def analyze_text(text: str) -> Dict[str, float]:
    """
    Menghitung karakteristik dasar teks.
    """

    tokens = tokenize_text(text)

    return {
        "Characters": len(text),
        "Words": len(tokens),
        "Unique Words": len(set(tokens)),
        "Average Word Length": (
            sum(len(word) for word in tokens) / len(tokens)
            if tokens else 0
        )
    }


# ==========================================
# JACCARD SIMILARITY
# ==========================================

def calculate_jaccard(
    tokens1: List[str],
    tokens2: List[str]
) -> float:
    """
    Menghitung kemiripan berdasarkan irisan
    dan gabungan token unik.
    """

    set1 = set(tokens1)
    set2 = set(tokens2)

    union = set1.union(set2)

    if not union:
        return 1.0

    return len(set1.intersection(set2)) / len(union)


# ==========================================
# SEQUENCE SIMILARITY
# ==========================================

def calculate_sequence_similarity(
    tokens1: List[str],
    tokens2: List[str]
) -> float:
    """
    Menghitung kemiripan urutan token.
    """

    return difflib.SequenceMatcher(
        None,
        tokens1,
        tokens2,
        autojunk=False
    ).ratio()


# ==========================================
# TOKEN DIFFERENCE
# ==========================================

def count_changed_tokens(
    tokens1: List[str],
    tokens2: List[str]
) -> int:
    """
    Mengestimasi jumlah token yang berubah,
    termasuk token yang ditambahkan atau dihapus.
    """

    matcher = difflib.SequenceMatcher(
        None,
        tokens1,
        tokens2,
        autojunk=False
    )

    changed_tokens = 0

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        if tag != "equal":

            changed_tokens += max(
                i2 - i1,
                j2 - j1
            )

    return changed_tokens


# ==========================================
# WORD DIFFERENCE
# ==========================================

def generate_word_diff(
    tokens1: List[str],
    tokens2: List[str]
) -> str:
    """
    Menampilkan perubahan token antara
    kalimat asli dan kalimat modifikasi.
    """

    matcher = difflib.SequenceMatcher(
        None,
        tokens1,
        tokens2,
        autojunk=False
    )

    changes = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        if tag == "equal":
            continue

        if tag in ("delete", "replace"):

            changes.append(
                "- " + " ".join(tokens1[i1:i2])
            )

        if tag in ("insert", "replace"):

            changes.append(
                "+ " + " ".join(tokens2[j1:j2])
            )

    if not changes:
        return "No lexical differences found."

    return "\n".join(changes)