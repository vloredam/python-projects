import re


def read_signature():
    """Reads the reference linguistic signature."""

    print("Welcome to the Author Style Analyzer.\n")

    wal = float(input("Enter average word length: "))
    ttr = float(input("Enter Type-Token ratio: "))
    hlr = float(input("Enter Hapax Legomena ratio: "))
    sal = float(input("Enter average sentence length: "))
    sac = float(input("Enter sentence complexity: "))
    pal = float(input("Enter average phrase length: "))

    return [wal, ttr, hlr, sal, sac, pal]


def read_texts():
    texts = []
    i = 1

    text = input(f"Enter text {i} (press ENTER to stop): ")

    while text:
        texts.append(text)
        i += 1
        text = input(f"Enter text {i} (press ENTER to stop): ")

    return texts


def split_sentences(text):
    sentences = re.split(r'[.!?]+', text)
    return [s for s in sentences if s.strip()]


def split_phrases(sentence):
    return [p for p in re.split(r'[,:;]+', sentence) if p.strip()]


def split_words(phrase):
    return phrase.split()


def count_unique_words(words):
    freq = {}

    for w in words:
        w = w.lower()
        freq[w] = freq.get(w, 0) + 1

    return sum(1 for v in freq.values() if v == 1)


def count_different_words(words):
    return len(set(w.lower() for w in words))


def compare_signature(sig_a, sig_b):
    return sum(abs(sig_a[i] - sig_b[i]) for i in range(6)) / 6


def calculate_signature(text):
    sentences = split_sentences(text)

    phrases = []
    words = []

    if not sentences:
        return [0] * 6

    total_sentence_chars = 0
    total_phrase_chars = 0
    total_word_chars = 0

    for s in sentences:
        total_sentence_chars += len(s)
        phrases.extend(split_phrases(s))

    if not phrases:
        return [0] * 6

    for p in phrases:
        total_phrase_chars += len(p)
        words.extend(split_words(p))

    if not words:
        return [0] * 6

    for w in words:
        total_word_chars += len(w)

    return [
        total_word_chars / len(words),
        count_different_words(words) / len(words),
        count_unique_words(words) / len(words),
        total_sentence_chars / len(sentences),
        len(phrases) / len(sentences),
        total_phrase_chars / len(phrases)
    ]


def evaluate_texts(texts, reference_signature):
    distances = []

    for text in texts:
        signature = calculate_signature(text)
        distances.append(compare_signature(signature, reference_signature))

    if not distances:
        return 0

    min_index = 0
    min_value = distances[0]

    for i in range(1, len(distances)):
        if distances[i] < min_value:
            min_value = distances[i]
            min_index = i

    return min_index + 1


def main():
    signature = read_signature()
    texts = read_texts()

    result = evaluate_texts(texts, signature)

    print(f"Text {result} is the closest match to the reference writing profile.")

main()