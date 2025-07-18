from rapidfuzz import fuzz


def best_fuzzy_match(target: str, texts: list[str]) -> str | None:
    
    if isinstance(texts, str):
        texts = [texts]

    percentage = 0 #%
    text_selected = ""

    for text in texts:
        
        ratio = fuzz.token_sort_ratio(text.lower(), target.lower())
        
        if ratio >= percentage:
            percentage = ratio
            text_selected = text

    return text_selected if percentage >= 50 else None
