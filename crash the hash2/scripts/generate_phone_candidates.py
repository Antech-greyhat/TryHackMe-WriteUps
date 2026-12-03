#!/usr/bin/env python3

import argparse
from itertools import product


def generate_wordlist(country_code, area_code, output, include_plus=True):
    count = 0
    prefix = f"{country_code}{area_code}"

    if include_plus:
        prefix = "+" + prefix

    with open(output, "w", buffering=1024 * 1024) as wordlist:
        for first_digit in "23456789":
            for remaining in product("0123456789", repeat=6):
                subscriber = first_digit + "".join(remaining)
                wordlist.write(f"{prefix}{subscriber}\n")
                count += 1

    print("\n[+] Generation completed")
    print(f"[+] Prefix: {prefix}")
    print(f"[+] Candidates: {count:,}")
    print(f"[+] Output: {output}")


def main():
    parser = argparse.ArgumentParser(
        description="Phone number wordlist generator"
    )

    parser.add_argument("--country", default="1")
    parser.add_argument("--area", default="721")
    parser.add_argument("-o", "--output", default="task6_wordlist.txt")
    parser.add_argument(
        "--no-plus",
        action="store_true",
        help="Exclude the international + symbol"
    )

    args = parser.parse_args()

    generate_wordlist(
        args.country,
        args.area,
        args.output,
        include_plus=not args.no_plus
    )


if __name__ == "__main__":
    main()
