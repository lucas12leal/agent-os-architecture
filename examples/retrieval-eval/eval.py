#!/usr/bin/env python3
"""Toy retrieval eval: compare keyword, trigram and hybrid search on real-style questions.

Written for this repo. No dependencies. The trigram scorer stands in for an embedding
model (in my setup, a local one). Swap `trigram_scores` for your own model and keep the rest.

Usage: python3 eval.py
"""
import json
import math
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
RRF_K = 60            # reciprocal rank fusion constant
KEYWORD_WEIGHT = 0.3  # BM25 rank counts 0.3 against the trigram (embedding) rank
ENTITY_BONUS = 1.0    # extra rank credit for the page whose title is named in the question
WEAK_STATUS = re.compile(r"superseded|archived|revised", re.I)


def load_pages():
    pages = {}
    for f in sorted((HERE / "pages").glob("*.md")):
        text = f.read_text(encoding="utf-8")
        status = re.search(r"^status:\s*(.+)$", text, re.M)
        title = re.search(r"^title:\s*(.+)$", text, re.M)
        pages[f.stem] = {"text": text.lower(), "title": (title.group(1) if title else f.stem).lower(),
                         "status": status.group(1) if status else ""}
    return pages


def tokens(s):
    return re.findall(r"[a-z0-9]+", s.lower())


def bm25_scores(question, pages, k1=1.5, b=0.75):
    docs = {p: tokens(v["text"]) for p, v in pages.items()}
    avg = sum(len(d) for d in docs.values()) / len(docs)
    df = Counter(t for d in docs.values() for t in set(d))
    n = len(docs)
    out = {}
    for p, d in docs.items():
        tf = Counter(d)
        score = 0.0
        for t in tokens(question):
            if t in tf:
                idf = math.log(1 + (n - df[t] + 0.5) / (df[t] + 0.5))
                score += idf * tf[t] * (k1 + 1) / (tf[t] + k1 * (1 - b + b * len(d) / avg))
        out[p] = score
    return out


def trigrams(s):
    s = " " + re.sub(r"\s+", " ", s.lower()) + " "
    return Counter(s[i:i + 3] for i in range(len(s) - 2))


def trigram_scores(question, pages):
    """Stand-in for embeddings: cosine of character trigram counts. Not semantic."""
    q = trigrams(question)
    out = {}
    for p, v in pages.items():
        d = trigrams(v["text"])
        dot = sum(q[g] * d[g] for g in q)
        out[p] = dot / (math.sqrt(sum(x * x for x in q.values())) * math.sqrt(sum(x * x for x in d.values())) or 1)
    return out


def ranking(scores):
    return [p for p, s in sorted(scores.items(), key=lambda x: -x[1]) if s > 0]


def hybrid(question, pages, prefer_current=True):
    credit = Counter()
    for rank_list, weight in ((ranking(trigram_scores(question, pages)), 1.0),
                              (ranking(bm25_scores(question, pages)), KEYWORD_WEIGHT)):
        for pos, p in enumerate(rank_list):
            credit[p] += weight / (RRF_K + pos)  # fusion by position, not by raw score scale
    q = question.lower()
    for p, v in pages.items():
        if v["title"] and re.search(r"(?<!\w)" + re.escape(v["title"]) + r"(?!\w)", q):
            credit[p] += ENTITY_BONUS / RRF_K  # whole name only
        if prefer_current and WEAK_STATUS.search(v["status"]):
            credit[p] *= 0.85  # an old decision should lose to the current one, unless the question asks for history
    return ranking(credit)


MODES = {
    "keywords": lambda q, pages, item: ranking(bm25_scores(q, pages)),
    "trigrams": lambda q, pages, item: ranking(trigram_scores(q, pages)),
    "hybrid": lambda q, pages, item: hybrid(q, pages, item.get("prefer_current", True)),
}


def main():
    pages = load_pages()
    questions = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))
    print(f"{len(questions)} questions, {len(pages)} pages\n")
    for name, search in MODES.items():
        top1 = top3 = 0
        misses = []
        for item in questions:
            found = search(item["question"], pages, item)
            top1 += found[:1] == [item["expected"]]
            top3 += item["expected"] in found[:3]
            if found[:1] != [item["expected"]]:
                misses.append(item["question"])
        print(f"{name:9s} top1 {top1}/{len(questions)}  top3 {top3}/{len(questions)}")
        for m in misses:
            print(f"          miss: {m}")
    print("\nAdd real questions from your own history to questions.json: a set you write yourself tends to favor the method you expect to win.")


if __name__ == "__main__":
    main()
