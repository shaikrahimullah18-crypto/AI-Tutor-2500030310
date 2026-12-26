def tokenize_text(text: str):
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    tokens = text.split()

    return {
        "text": text,
        "tokens": tokens,
        "token_count": len(tokens)
    }