from modules.bert_model import BioBertClassifier


def main():
    classifier = BioBertClassifier()

    examples = [
        "Drinking concentrated bleach cures COVID-19.",
        "Randomized clinical trials show that vaccines reduce the risk of hospitalization.",
        "Ayurvedic kadha may help with general immunity but is not a replacement for vaccination.",
    ]

    for text in examples:
        label, scores = classifier.predict(text)
        print("\nTEXT:", text)
        print("PREDICTED LABEL:", label)
        print("SCORES:", scores)


if __name__ == "__main__":
    main()
