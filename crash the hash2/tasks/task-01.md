# Task 01 — Border mutation of a first name

[Room index](../README.md)

## Challenge Context and Advice

John Neige said he normally used his son's name. The Password Advisor suggested adding digits and symbols at the beginning, end, or both. I started with men's first names and used that advice to choose a mutation.

![Password Advisor post about a son's name and adding digits and symbols at its borders](../screenshots/task-01/advice.png)

## Hash Identification

| Input | Digest | Format |
| --- | --- | --- |
| `task1.txt` | `b16f211a8ad7f97778e5006c7cecdf31` | John `Raw-MD5` |

The 32 hexadecimal characters represent 128 bits. John loaded the input as raw MD5, and recomputing MD5 over the recovered candidate reproduced the digest.

## Methodology and Execution

1. I exported a 1,000-entry men's first-name list from Mentalist as `wordlist.txt`. It included lowercase `zachariah`.
2. I selected the five-character version of `THM01`. The [reconstructed configuration](../rules/task-01-thm01.conf) follows the original log's suffix expansions. John's log recorded 5,153,632 rule expansions and the matching transformation `cAz"1234*"`. Here `c` capitalizes the word and `Az"1234*"` appends the literal suffix.
3. I tested the transformed candidates against one digest. The example uses a local working copy of the wordlist.

```bash
john --config="$ROOM_DIR/rules/task-01-thm01.conf" task1.txt \
  --format=Raw-MD5 --wordlist=wordlist.txt --rules=THM01
```

## Results and Verification

John reported `Zachariah1234*`, `1g`, and `Session completed`. The saved John result and an independent MD5 calculation matched the terminal. Single quotes protect the literal asterisk when verifying in the shell.

```bash
printf '%s' 'Zachariah1234*' | md5sum
```

![John loads one raw MD5 digest and records one match from the men's name list](../screenshots/task-01/solution.png)

## Failed Attempts and Troubleshooting

I first tried rule `N01` with the same name list and raw MD5 format.

```bash
john task1.txt --format=raw-MD5 --wordlist=wordlist.txt --rule=N01
```

John’s log says `No "N01" mode rules found` and records termination during setup. This error occurred before candidate testing. The later run supplied a configured `THM01` section.

## Lessons Learned

I kept the name source and mutation separate. That made it possible to explain which part of the challenge suggested the base word and which part suggested the suffix.

## References

- [John the Ripper wordlist rule syntax](https://www.openwall.com/john/doc/RULES.shtml)
- [Mentalist](https://github.com/sc0tfree/mentalist)
