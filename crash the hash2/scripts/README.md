# Candidate generators

Both scripts use the Python 3 standard library. The files preserve the original sources named `task6.py` and `task8.py`. Run the examples from the room directory. Choose an unused output filename because each generator opens its output in write mode.

## Task 06 — Phone-number candidates

[generate_phone_candidates.py](generate_phone_candidates.py) writes one string per line. It concatenates an optional `+`, the country code, the area code, and a seven-digit subscriber number beginning with 2 through 9. It prints the prefix, count, and output path when complete. The default prefix yields 8,000,000 lines, or 104 MB including line endings on Linux.

| Argument | Default | Meaning |
| --- | --- | --- |
| `--country` | `1` | Country calling code |
| `--area` | `721` | Area code |
| `--no-plus` | Off | Omit the initial plus sign |
| `-o`, `--output` | `task6_wordlist.txt` | Output filename |

```bash
python3 scripts/generate_phone_candidates.py --country 1 --area 721 -o numbers.txt
```

[Task 06 investigation](../tasks/task-06.md)

## Task 08 — Repeated-word candidates

[generate_repeated_candidates.py](generate_repeated_candidates.py) reads a text file one line at a time, strips surrounding whitespace, and skips blank lines. It writes each word repeated two through five times. The first occurrence of a candidate is retained if different inputs produce the same candidate. Case and candidate order are preserved. The script prints the candidate count and output path.

| Argument | Default | Meaning |
| --- | --- | --- |
| `-i`, `--input` | `sponsors.txt` | One source word per line |
| `-o`, `--output` | `task8_wordlist.txt` | Generated candidates |

```bash
python3 scripts/generate_repeated_candidates.py -i sponsors.txt -o task8_wordlist.txt
```

[Task 08 investigation](../tasks/task-08.md)
