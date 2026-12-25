# numbers.py
"""Validate IPv4 addresses in strict dotted-decimal notation."""

import re


def main() -> None:
    print(validate(input("IPv4 Address: ")))


def validate(ip: str) -> bool:
    """Return True if ip is a valid IPv4 address without leading zeros."""
    pattern = r"(0|[1-9][0-9]{0,2})(\.(0|[1-9][0-9]{0,2})){3}"
    if not re.fullmatch(pattern, ip):
        return False

    for octet in ip.split("."):
        if int(octet) > 255:
            return False

    return True


if __name__ == "__main__":
    main()
