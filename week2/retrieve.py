"""Evaluate the Week 1 notes and search them from the command line."""
import argparse
import json
from pathlib import Path

import faiss
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

HERE = Path(__file__).resolve().parent
MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def datasets():
    rows = json.loads((HERE.parent / "chunks.json").read_text(encoding="utf8"))
    full = {str(row["id"]): row["text"] for row in rows}
    headings = {
        "1": ["Lists Building", "Selecting and changing", "Summarising a class", "Sorting without"],
        "2": ["Strings Working", "Cleaning user input", "Comparing labels", "Replacing and formatting"],
    }
    parts = {}
    for key, titles in headings.items():
        text = full[key]
        offsets = [text.index(t) for t in titles + ["Practice Predict"]]
        for letter, start, end in zip("abcd", offsets, offsets[1:]):
            parts[key + letter] = text[start:end].strip()
    return full, parts


def rank(docs, queries, model):
    ids = np.array(list(docs))
    texts = list(docs.values())
    k = min(3, len(ids))
    tf = TfidfVectorizer(stop_words="english")
    matrix = tf.fit_transform(texts)
    scores = (tf.transform(queries) @ matrix.T).toarray()
    keyword = ids[np.argsort(-scores, axis=1, kind="stable")[:, :k]]

    # Unit vectors make inner products equal cosine similarities.
    vectors = model.encode(texts + queries, normalize_embeddings=True).astype("float32")
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors[:len(ids)])
    _, neighbors = index.search(vectors[len(ids):], k)
    return {"MiniLM + FAISS": ids[neighbors], "TF-IDF": keyword}


def evaluate(model):
    tests = json.loads((HERE / "questions.json").read_text(encoding="utf8"))
    labels, queries = zip(*tests)
    summary = ["# Retrieval results", "", "Set | Method | Hit@1 | Hit@3", "---|---|---:|---:"]
    details = []
    for name, docs in zip(["Original", "Sections"], datasets()):
        gold = [label[:-1] if name == "Original" else label for label in labels]
        assert set(gold) <= docs.keys()
        results = rank(docs, list(queries), model)
        for method, rows in results.items():
            rates = []
            for k in (1, 3):
                hits = sum(target in row[:k] for target, row in zip(gold, rows))
                rates.append(f"{hits}/{len(gold)} ({hits/len(gold):.1%})")
            summary.append(" | ".join([name, method, *rates]))
        details += ["", "## " + name, "", "Question | Expected | MiniLM + FAISS | TF-IDF", "---|---|---|---"]
        for i, question in enumerate(queries):
            details.append(" | ".join([question, gold[i], *[", ".join(r[i]) for r in results.values()]]))
    summary += ["", "The original set has only two chunks, so Hit@3 always includes both. "
                "The eight sections provide a stricter test. IDs below are ordered best first."]
    (HERE / "hit_rate.md").write_text("\n".join(summary + details) + "\n", encoding="utf8")
    print("\n".join(summary))


def main():
    from sentence_transformers import SentenceTransformer
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--query")
    args = parser.parse_args()
    model = SentenceTransformer(args.model, device="cpu")
    model.max_seq_length = 512
    if args.query is None:
        evaluate(model)
    elif args.query.strip():
        docs = datasets()[1]
        for method, rows in rank(docs, [args.query], model).items():
            print(method)
            for key in rows[0]:
                print(key, docs[key])
    else:
        parser.error("Enter a nonempty question.")


if __name__ == "__main__":
    main()
