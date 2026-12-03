# Task 06 — Preserve the phone number's international prefix

[Room index](../README.md)

## Challenge Context and Advice

Crystal Ball wanted a memorable password. The Password Advisor suggested a phone number, and Crystal said she was from Sint Maarten. I used `1` and `721` for the country and area codes and investigated how the phone number would be written.

![Password Advisor thread identifying a phone number and Sint Maarten](../screenshots/task-06/advice.png)

## Hash Identification

| Input | Digest | Format |
| --- | --- | --- |
| `task6.txt` | `377081d69d23759c5946a95d1b757adc` | John `Raw-MD5` |

John loaded one raw MD5 digest. An independent check confirmed that the exact formatted string, including the plus sign, produces the digest.

## Methodology and Execution

I used the [original Python generator](../scripts/generate_phone_candidates.py) to enumerate seven-digit subscriber numbers beginning with 2 through 9. For each first digit, `itertools.product` supplies all six-digit tails, retaining zeros. At the default prefix `+1721`, the script emits eight million lines, or `8 × 10⁶` candidates.

The terminal capture shows that I saved the prefixed output to `numbers.txt`. This reused the name of the first, seven-digit list. The commands below use the successful run's filename.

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

## Results and Verification

The final run reported `+17215440375`, `1g`, and `Session completed`. The saved John result and this independent MD5 check agree with the screenshot.

```bash
printf '%s' '+17215440375' | md5sum
```

![Python generates eight million candidates with the plus prefix and John records one match](../screenshots/task-06/solution.png)

## Failed Attempts and Troubleshooting

My first three lists covered different representations. The John session log records the files and candidate counts and confirms that each run ended without a recovery.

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

The old and new versions of `numbers.txt` have the same name but contain different strings. The input sample and the generation transcript establish which version was successful.

## Lessons Learned

The same digits spell different password strings when the input includes a literal prefix. Checking the first generated lines makes it possible to verify the format before running the comparison.

## References

- [Python itertools.product](https://docs.python.org/3/library/itertools.html#itertools.product)
- [ITU E.164 international numbering plan](https://www.itu.int/rec/T-REC-E.164/en)
