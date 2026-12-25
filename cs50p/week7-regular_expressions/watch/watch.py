# watch.py
"""Extract and shorten an embedded YouTube URL from HTML."""

import re


def main() -> None:
    print(parse(input("HTML: ")))


def parse(s: str) -> str | None:
    """Return a short youtu.be URL if s contains a supported YouTube iframe URL."""
    match = re.search(
        r'<iframe\b[^>]*\bsrc="https?://(?:www\.)?youtube\.com/embed/([A-Za-z0-9_-]+)"',
        s,
    )

    if match is None:
        return None

    return f"https://youtu.be/{match.group(1)}"


if __name__ == "__main__":
    main()
