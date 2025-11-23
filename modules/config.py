BIOBERT_MODEL_NAME = "dmis-lab/biobert-base-cased-v1.1"

LABEL_MAP = {
    0: "misinformation",
    1: "verified",
    2: "uncertain",
}

# Reverse mapping for later training
ID_MAP = {v: k for k, v in LABEL_MAP.items()}
