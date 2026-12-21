"""One anonymized question, two restaurants. Ranks were reviewed manually."""


def classify(rank, cited):
    if rank is not None:
        return f"recommended #{rank}"
    if cited is None:
        return "absent from answer; citations unscored"
    return "source only" if cited else "absent"


def main():
    # None for citation status means we do not infer it from answer rank.
    rows = [
        ("Doubao", "A", 1, None),
        ("Doubao", "B", None, True),
        ("DeepSeek", "A", None, None),
        ("DeepSeek", "B", 1, None),
        ("Qwen", "A", 4, None),
        ("Qwen", "B", 1, None),
    ]
    assert classify(None, True) == "source only"
    assert classify(None, False) == "absent"
    assert classify(1, True) == "recommended #1"
    assert classify(None, None).endswith("unscored")
    for platform, restaurant, rank, cited in rows:
        print(f"{platform:10} {restaurant}  {classify(rank, cited)}")


if __name__ == "__main__":
    main()
