"""Offline demo of line-aligned centered-window RAG chunk budgeting.

Mirrors the context-budgeting strategy used to compress 4,096-char parent chunks
down to deterministic per-rank quotas while keeping matched spans intact.
"""


def centered_window(parent_text: str, matched_span: str, max_chars: int) -> str:
    """Extract a line-aligned window centered on matched_span within max_chars."""
    if len(parent_text) <= max_chars:
        return parent_text
    idx = parent_text.find(matched_span)
    if idx == -1:
        return parent_text[:max_chars].rstrip()

    center = idx + len(matched_span) // 2
    half = max_chars // 2
    start = max(0, center - half)
    end = min(len(parent_text), start + max_chars)
    start = max(0, end - max_chars)

    # Align window edges to line boundaries when possible without losing matched_span.
    if start > 0:
        nl = parent_text.find("\n", start, idx + 1)
        if nl != -1:
            start = nl + 1
    if end < len(parent_text):
        nl = parent_text.rfind("\n", idx + len(matched_span), end)
        if nl != -1:
            end = nl
    return parent_text[start:end].strip()


def apply_rag_budget(
    chunks: list[tuple[str, str, float]],
    quotas: tuple[int, ...] = (2200, 1500, 1100, 900, 800),
    total_budget: int = 6500,
    min_score: float = 0.30,
) -> list[str]:
    """Filter by rerank score and enforce per-chunk + total character budgets."""
    kept: list[str] = []
    used = 0
    for parent, matched, score in sorted(chunks, key=lambda x: x[2], reverse=True):
        if score < min_score or len(kept) >= len(quotas):
            continue
        remaining = total_budget - used
        if remaining <= 0:
            break
        cap = min(quotas[len(kept)], remaining)
        snippet = centered_window(parent, matched, cap)
        kept.append(snippet)
        used += len(snippet)
    return kept


def main() -> None:
    filler = "\n".join(f"Line {i:03d}: background syllabus paragraph for padding." for i in range(60))
    needle = "KEY_RULE: Modal verbs push the infinitive to the end of the clause."
    long_doc = f"{filler[:1800]}\n{needle}\n{filler[1800:]}"

    samples = [
        (long_doc, needle, 0.84),
        ("Short relevant note on SQLite covering index.", "covering index", 0.62),
        ("Low-relevance noise chunk that should be filtered.", "noise", 0.21),
    ]
    selected = apply_rag_budget(samples, quotas=(400, 200), total_budget=550, min_score=0.30)

    assert len(selected) == 2, f"Expected 2 chunks above threshold, got {len(selected)}"
    assert needle in selected[0], "Matched span must remain intact inside centered window"
    assert len(selected[0]) <= 400
    assert sum(len(s) for s in selected) <= 550
    print(f"Kept {len(selected)} chunks; total chars={sum(len(s) for s in selected)} / 550")
    print(f"Top-1 snippet length={len(selected[0])} (needle preserved={needle in selected[0]})")


if __name__ == "__main__":
    main()
