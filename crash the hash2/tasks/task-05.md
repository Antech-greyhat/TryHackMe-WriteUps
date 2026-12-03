# Task 05 — Reverse a line of lyrics

[Room index](../README.md)

## Clue

Jack Pott mentioned Adele and said his password was already long. The Password Advisor suggested reversing the characters.

![Password Advisor thread pointing to Adele's lyrics and reversing character order](../screenshots/task-05/advice.png)

## Hash

| Input | Digest | Format |
| --- | --- | --- |
| `task5.txt` | `d5e085772469d544a447bc8250890949` | Hashcat `-m 0` (raw MD5) |

## Reverse the lyric with Hashcat

1. I put the phrase `No river is too wide or too deep for me to swim to you` on one line in `test-lyrics.txt`.
2. I used the one-line rule file [reverse.rule](../rules/reverse.rule). Its lowercase `r` reverses each candidate character by character. `--stdout` shows the transformed candidate before any hashing.
3. I ran the straight dictionary attack. `-m 0` selects MD5, and `-r` tells Hashcat to transform each line with the rules in the named file.

```bash
hashcat --stdout test-lyrics.txt -r "$ROOM_DIR/rules/reverse.rule"
hashcat -m 0 task5.txt test-lyrics.txt -r "$ROOM_DIR/rules/reverse.rule"
```

## Verify the match

Hashcat tested one entry with one rule and returned this plaintext.

```text
uoy ot miws ot em rof peed oot ro ediw oot si revir oN
```

The spaces and letter case are part of the digest input.

```bash
printf '%s' 'uoy ot miws ot em rof peed oot ro ediw oot si revir oN' | md5sum
```

![Hashcat reports one lyric and one reversal rule, then prints the digest and recovered line](../screenshots/task-05/solution.png)

## References

- [Hashcat rule-based attack](https://hashcat.net/wiki/doku.php?id=rule_based_attack)
- [Hashcat example hashes and mode numbers](https://hashcat.net/wiki/doku.php?id=example_hashes)
