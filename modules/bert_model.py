import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModelForSequenceClassification

from modules.preprocessing import preprocess_text
from modules.config import BIOBERT_MODEL_NAME, LABEL_MAP


class BioBertClassifier:
    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(BIOBERT_MODEL_NAME)
        self.model = AutoModelForSequenceClassification.from_pretrained(
            BIOBERT_MODEL_NAME,
            num_labels=len(LABEL_MAP),
        ).to(self.device)
        self.model.eval()

    def predict(self, text: str):
        """
        Predict label + probability scores for a single text.
        Returns:
            predicted_label: str
            scores: dict[label -> prob]
        """
        cleaned = preprocess_text(text)

        encoded = self.tokenizer(
            cleaned,
            return_tensors="pt",
            padding=True,
            truncation=True,
            max_length=256,
        ).to(self.device)

        with torch.no_grad():
            logits = self.model(**encoded).logits

        probs = F.softmax(logits, dim=-1).squeeze(0)  # shape: (num_labels,)
        pred_idx = torch.argmax(probs).item()
        pred_label = LABEL_MAP.get(pred_idx, "unknown")

        scores = {
            LABEL_MAP[i]: float(probs[i].item())
            for i in range(len(LABEL_MAP))
        }

        return pred_label, scores
