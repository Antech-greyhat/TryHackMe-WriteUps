# Candidate generators

Run these examples from the room directory with Python 3. Choose a fresh output filename. Each script replaces the contents of its output file.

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

[generate_repeated_candidates.py](generate_repeated_candidates.py) strips whitespace and skips blank lines. It writes each word repeated two through five times, keeps the first instance of each candidate, and prints the count and output path.

| Argument | Default | Meaning |
| --- | --- | --- |
| `-i`, `--input` | `sponsors.txt` | One source word per line |
| `-o`, `--output` | `task8_wordlist.txt` | Generated candidates |

```bash
python3 scripts/generate_repeated_candidates.py -i sponsors.txt -o task8_wordlist.txt
```

[Task 08 investigation](../tasks/task-08.md)
