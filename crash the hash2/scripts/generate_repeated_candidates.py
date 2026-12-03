
#!/usr/bin/env python3

import argparse


def generate(input_file, output_file):
    seen = set()
    count = 0

    with open(input_file, "r", errors="ignore") as source:
        with open(output_file, "w") as output:

            for line in source:
                word = line.strip()

                if not word:
                    continue

                for repetitions in range(2, 6):
                    candidate = word * repetitions

                    if candidate not in seen:
                        output.write(candidate + "\n")
                        seen.add(candidate)
                        count += 1

    print(f"[+] Generated {count:,} candidates")
    print(f"[+] Saved to {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input", default="sponsors.txt")
    parser.add_argument("-o", "--output", default="task8_wordlist.txt")

    args = parser.parse_args()

    generate(args.input, args.output)
