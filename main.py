import json
import re
import sys
from collections import Counter
from typing import Any


def analyze_text(text: str) -> dict[str, Any]:
    """Return word, character, and most-frequent-word counts."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    words = re.findall(r"\b\w+\b", text.casefold())
    frequencies = Counter(words)

    return {
        "word_count": len(words),
        "character_count": len(text),
        "most_frequent_word": frequencies.most_common(1)[0][0] if words else None,
    }


def analyze_input(value: object) -> dict[str, Any]:
    """Convert invalid input errors into a JSON-serializable result."""
    try:
        return analyze_text(value)
    except TypeError as error:
        return {"error": str(error)}


def main() -> None:
    print("Please enter your paragraph:", flush=True)
    text = input("Enter a paragraph: ")
    print(json.dumps(analyze_input(text), ensure_ascii=False))


if __name__ == "__main__":
    main()

