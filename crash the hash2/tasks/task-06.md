# Task 06 — Preserve the phone number's international prefix

[Room index](../README.md)

## Clue

Crystal Ball wanted a memorable password. The Password Advisor suggested a phone number, and Crystal said she was from Sint Maarten. I used country code `1` and area code `721`.

![Password Advisor thread identifying a phone number and Sint Maarten](../screenshots/task-06/advice.png)

## Hash

| Input | Digest | Format |
| --- | --- | --- |
| `task6.txt` | `377081d69d23759c5946a95d1b757adc` | John `Raw-MD5` |

## Keep the international prefix

The [Python generator](../scripts/generate_phone_candidates.py) enumerates seven-digit subscriber numbers beginning with 2 through 9. It keeps zeros in the six-digit tail and writes eight million candidates with the default `+1721` prefix. I reused `numbers.txt` for the corrected list.

```bash
python3 "$ROOM_DIR/scripts/generate_phone_candidates.py" -o numbers.txt
head -n 3 numbers.txt
john --format=Raw-MD5 --wordlist=numbers.txt --rules=none task6.txt
```

The first three lines of the generated list are

```text
+17212000000
+17212000001
+17212000002
```

## Verify the match

John recovered `+17215440375`. Hash the full string, including its leading `+`.

```bash
printf '%s' '+17215440375' | md5sum
```

![Python generates eight million candidates with the plus prefix and John records one match](../screenshots/task-06/solution.png)

## What failed

John's session log records three runs without a match.

| Attempt | Wordlist | Candidate shape | Candidates tested | Result |
| --- | --- | --- | --- | --- |
| Subscriber number only | `numbers.txt` (first version) | `XXXXXXX` | 10,000,000 | No match |
| Area code and subscriber number | `sm_numbers.txt` | `721XXXXXXX` | 8,000,000 | No match |
| Country code and area code without punctuation | `international.txt` | `1721XXXXXXX` | 8,000,000 | No match |

```bash
john --format=Raw-MD5 --wordlist=numbers.txt --rules=none task6.txt
john --format=Raw-MD5 --wordlist=sm_numbers.txt --rules=none task6.txt
john --format=Raw-MD5 --wordlist=international.txt --rules=none task6.txt
```

The successful run regenerated `numbers.txt` with the plus sign. If the digits-only international file is already available, the following produces the same candidate strings. The screenshot shows the Python-generated `numbers.txt` run.

```bash
sed 's/^/+/' international.txt > plus_international.txt
```

## References

- [Python itertools.product](https://docs.python.org/3/library/itertools.html#itertools.product)
- [ITU E.164 international numbering plan](https://www.itu.int/rec/T-REC-E.164/en)
