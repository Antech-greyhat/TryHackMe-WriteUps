# Task 02 — Three-character border mutation

[Room index](../README.md)

## Clue

Levy Tate said he used his daughter's name. The Password Advisor suggested the same prefix or suffix mutations as in Task 01.

![Levy's Password Advisor post suggesting border mutation on a daughter's name](../screenshots/task-02/advice.png)

## Hash

| Input | Digest | Format |
| --- | --- | --- |
| `task2.txt` | `7463fcb720de92803d179e7f83070f97` | John `Raw-MD5` |

## Test the shorter rule

I used `women.txt`, a 1,000-line list containing `angelita`. The [original Task 02 rule](../rules/task-02-thm01.conf) capitalizes each name with `c` and adds three characters from the digits and symbols declared in each bracket set. Its append line uses `$` and its prepend line uses `^`. The successful append expansion was `c$3$5$!`.

```bash
john --config="$ROOM_DIR/rules/task-02-thm01.conf" task2.txt \
  --format=Raw-MD5 --wordlist=women.txt --rules=THM01
```

## Verify the match

John recorded one match, `Angelita35!`.

```bash
printf '%s' 'Angelita35!' | md5sum
```

![John records one raw MD5 match with the revised THM01 rule](../screenshots/task-02/solution.png)

## What failed

I first kept Task 01's five-character rule. John tested 5,153,632,000 candidates from the same wordlist without a match. The three-character rule reached `Angelita35!`.

## References

- [John the Ripper wordlist rule syntax](https://www.openwall.com/john/doc/RULES.shtml)
