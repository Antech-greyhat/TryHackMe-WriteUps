# Task 01 — Border mutation of a first name

[Room index](../README.md)

## Clue

John Neige used his son's name. The Password Advisor suggested adding digits and symbols at either end.

![Password Advisor post about a son's name and adding digits and symbols at its borders](../screenshots/task-01/advice.png)

## Hash

| Input | Digest | Format |
| --- | --- | --- |
| `task1.txt` | `b16f211a8ad7f97778e5006c7cecdf31` | John `Raw-MD5` |

## Build and test the name list

1. I exported a 1,000-entry men's first-name list from Mentalist as `wordlist.txt`. It included lowercase `zachariah`.
2. I selected the five-character version of `THM01`. The [reconstructed configuration](../rules/task-01-thm01.conf) follows the original log's suffix expansions. John's log recorded 5,153,632 rule expansions and the matching transformation `cAz"1234*"`. Here `c` capitalizes the word and `Az"1234*"` appends the literal suffix.

```bash
john --config="$ROOM_DIR/rules/task-01-thm01.conf" task1.txt \
  --format=Raw-MD5 --wordlist=wordlist.txt --rules=THM01
```

## Verify the match

John reported one match, `Zachariah1234*`. Quote the asterisk so the verification command passes it literally to MD5.

```bash
printf '%s' 'Zachariah1234*' | md5sum
```

![John loads one raw MD5 digest and records one match from the men's name list](../screenshots/task-01/solution.png)

## What failed

I first tried rule `N01` with the same name list and raw MD5 format.

```bash
john task1.txt --format=raw-MD5 --wordlist=wordlist.txt --rule=N01
```

John’s log says `No "N01" mode rules found` and records termination during setup. John stopped before testing any candidates.

## References

- [John the Ripper wordlist rule syntax](https://www.openwall.com/john/doc/RULES.shtml)
- [Mentalist](https://github.com/sc0tfree/mentalist)
